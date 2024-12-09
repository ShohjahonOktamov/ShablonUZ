import datetime
import random
import string
from secrets import token_urlsafe

from django.conf import settings
from django.contrib.auth.hashers import make_password, check_password
from redis import Redis
from rest_framework.serializers import ValidationError
from rest_framework_simplejwt.tokens import RefreshToken

from .enums import TokenType
from .exceptions import OTPException
from .models import CustomUser


class TokenService:
    @classmethod
    def get_redis_client(cls) -> Redis:
        return Redis.from_url(url=settings.REDIS_URL)

    @classmethod
    def get_valid_tokens(cls, user_id: int, token_type: TokenType) -> set[str] | None:
        redis_client: Redis = cls.get_redis_client()
        token_key: str = f"user:{user_id}:{token_type}"
        valid_tokens: set[str] | None = redis_client.smembers(name=token_key)
        return valid_tokens

    @classmethod
    def add_token_to_redis(
            cls,
            user_id: int,
            token: str,
            token_type: TokenType,
            expire_time: datetime.timedelta,
    ) -> None:
        redis_client: Redis = cls.get_redis_client()

        token_key: str = f"user:{user_id}:{token_type}"

        valid_tokens: set[str] | None = cls.get_valid_tokens(user_id=user_id, token_type=token_type)
        if valid_tokens is not None:
            cls.delete_tokens(user_id=user_id, token_type=token_type)

        redis_client.sadd(token_key, token)
        redis_client.expire(name=token_key, time=expire_time)

    @classmethod
    def delete_tokens(cls, user_id: int, token_type: TokenType) -> None:
        redis_client: Redis = cls.get_redis_client()
        token_key: str = f"user:{user_id}:{token_type}"
        valid_tokens: set[str] | None = redis_client.smembers(name=token_key)
        if valid_tokens is not None:
            redis_client.delete(token_key)


class UserService():
    @classmethod
    def authenticate(cls, phone_number: str, password: str,
                     quiet: bool = False) -> ValidationError | CustomUser | None:
        try:
            user: CustomUser = CustomUser.objects.get(phone_number=phone_number)
        except CustomUser.DoesNotExist:
            if quiet:
                return
            else:
                raise ValidationError(detail="Invalid user credentials.", code="invalid_user_credentials")

        if not check_password(password=password, encoded=user.password):
            if quiet:
                return
            else:
                raise ValidationError(detail="Invalid user credentials.", code="invalid_user_credentials")

        return user

    @classmethod
    def create_tokens(cls, user: CustomUser, access: str | bytes | None = None, refresh: str | bytes | None = None) -> \
            dict[str, str]:
        if None in (access, refresh):
            refresh: RefreshToken = RefreshToken.for_user(user)
            access: str = str(getattr(refresh, "access_token"))
            refresh: str = str(refresh)

        TokenService.add_token_to_redis(
            user_id=user.id,
            token=access,
            token_type=TokenType.ACCESS,
            expire_time=settings.SIMPLE_JWT.get("ACCESS_TOKEN_LIFETIME"),
        )

        TokenService.add_token_to_redis(
            user_id=user.id,
            token=refresh,
            token_type=TokenType.REFRESH,
            expire_time=settings.SIMPLE_JWT.get("REFRESH_TOKEN_LIFETIME"),
        )

        return {"access": access, "refresh": refresh}


class OTPService:
    @classmethod
    def get_redis_client(cls) -> Redis:
        return Redis.from_url(url=settings.REDIS_URL)

    @classmethod
    def generate_otp(cls, phone_number: str, expire_in: int = 120, check_if_exists: bool = True) \
            -> tuple[str, str] | None:
        redis_conn: Redis = cls.get_redis_client()

        if check_if_exists and redis_conn.exists(f"{phone_number}:otp_secret"):
            ttl: int = redis_conn.ttl(name=f"{phone_number}:otp_secret")
            raise OTPException(f"You have a valid OTP code. Please try again in {ttl} seconds.")

        otp_code: str = "".join(random.choices(population=string.digits, k=6))
        secret_token: str = token_urlsafe()
        redis_conn.set(name=f"{phone_number}:otp_secret", value=secret_token, ex=expire_in)
        otp_hash: str | bytes = make_password(password=f"{secret_token}:{otp_code}")
        key: str = f"{phone_number}:otp"
        redis_conn.set(name=key, value=otp_hash, ex=expire_in)
        return otp_code, secret_token

    @classmethod
    def check_otp(cls, phone_number: str, otp_code: str, otp_secret: str) -> None:
        redis_conn: Redis = cls.get_redis_client()

        stored_hash: bytes = redis_conn.get(name=f"{phone_number}:otp")

        if not check_password(password=f"{otp_secret}:{otp_code}", encoded=stored_hash.decode()):
            raise OTPException(detail="Incorrect otp_code.")
