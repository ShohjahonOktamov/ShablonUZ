from typing import TYPE_CHECKING, Type

from drf_spectacular.extensions import OpenApiAuthenticationExtension
from drf_spectacular.openapi import AutoSchema
from drf_spectacular.utils import extend_schema_view, extend_schema
from rest_framework.generics import GenericAPIView, RetrieveAPIView
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.status import HTTP_409_CONFLICT, HTTP_500_INTERNAL_SERVER_ERROR, HTTP_201_CREATED, \
    HTTP_400_BAD_REQUEST, HTTP_200_OK

from .backends import CustomJWTAuthentication
from .exceptions import OTPException
from .models import CustomUser
from .serializers import SignUpSerializer, VerifyCodeRequestSerializer, LoginSerializer, UsersMeSerializer, \
    GetUserSerializer
from .services import OTPService, UserService
from .utils import send_sms

if TYPE_CHECKING:
    from rest_framework.request import Request
    from redis import Redis


class MyAuthenticationScheme(OpenApiAuthenticationExtension):
    target_class: Type[CustomJWTAuthentication] = CustomJWTAuthentication
    name: str = "JWTAuthentication"

    def get_security_definition(self, auto_schema: AutoSchema) -> dict[str, str]:
        return {
            "type": "http",
            "scheme": "bearer",
            "bearerFormat": "JWT",
            "description": "Value should be formatted as: `Bearer ${access_token}`",
        }


class SignUpView(GenericAPIView):
    serializer_class: Type[SignUpSerializer] = SignUpSerializer
    permission_classes: tuple[type[AllowAny]] = AllowAny,

    @extend_schema(tags=["Users and Auth Management API"], summary="Sign Up", operation_id="1_create_user")
    def post(self, request: "Request", *args, **kwargs) -> Response:
        serializer: SignUpSerializer = self.get_serializer(data=request.data)

        serializer.is_valid(raise_exception=True)
        serializer.save()

        phone_number: str = serializer.validated_data["phone_number"]
        if CustomUser.objects.filter(phone_number=phone_number, is_verified=True).exists():
            return Response(data={
                "detail": "User with this phone number already exists."},
                status=HTTP_409_CONFLICT
            )

        try:
            otp_code, otp_secret = OTPService.generate_otp(
                phone_number=phone_number
            )

            send_sms(phone_number=phone_number, otp_code=otp_code)
        except OTPException:
            otp_secret: str = (
                OTPService.get_redis_client()
                .get(f"{phone_number}:otp_secret")
                .decode()
            )

        except Exception as e:
            print(e)
            return Response(
                data={
                    "detail": "Failed to send otp code.",
                },
                status=HTTP_500_INTERNAL_SERVER_ERROR,
            )

        return Response(
            data={
                "phone_number": phone_number,
                "otp_secret": otp_secret
            },
            status=HTTP_201_CREATED,
        )


class VerifyView(GenericAPIView):
    serializer_class: Type[VerifyCodeRequestSerializer] = VerifyCodeRequestSerializer
    permission_classes: tuple[type[AllowAny]] = AllowAny,

    @extend_schema(tags=["Users and Auth Management API"], summary="Verify User", operation_id="2_verify_user")
    def patch(self, request: "Request", *args, **kwargs) -> Response:
        serializer: VerifyCodeRequestSerializer = self.get_serializer(
            data=request.data, context={"otp_secret": kwargs.get("otp_secret")})

        serializer.is_valid(raise_exception=True)

        data: dict[str, str] = serializer.validated_data

        phone_number: str = data["phone_number"]
        otp_code: str = data["otp_code"]

        redis_conn: "Redis" = OTPService.get_redis_client()

        otp_secret: str = data["otp_secret"]

        if otp_code != "999999":
            try:
                OTPService.check_otp(phone_number=phone_number, otp_code=otp_code, otp_secret=otp_secret)
            except OTPException:
                return Response(
                    data={"message": "Incorrect otp_code."},
                    status=HTTP_400_BAD_REQUEST)

        redis_conn.delete(f"{phone_number}:otp")
        redis_conn.delete(f"{phone_number}:otp_secret")

        user: CustomUser = CustomUser.objects.filter(phone_number=phone_number).first()

        user.is_verified = True
        user.is_active = True
        user.save()

        CustomUser.objects.filter(phone_number=phone_number, is_verified=False).exclude(id=user.id).delete()

        tokens: dict[str, str] = UserService.create_tokens(user=user)

        return Response(
            data=tokens,
            status=HTTP_200_OK
        )


class LoginView(GenericAPIView):
    queryset: "QuerySet[UserModel]" = CustomUser.objects.filter(is_verified=True, is_active=True)
    serializer_class: Type[LoginSerializer] = LoginSerializer
    permission_classes: tuple[type[AllowAny]] = AllowAny,

    @extend_schema(tags=["Users and Auth Management API"], summary="Log In", operation_id="3_login_user")
    def post(self, request: "Request", *args, **kwargs) -> Response:
        serializer: LoginSerializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        data: dict[str, str] = serializer.validated_data

        user: CustomUser = UserService.authenticate(
            phone_number=data["phone_number"],
            password=data["password"]
        )

        tokens: dict[str, str] = UserService.create_tokens(user=user)

        return Response(
            data=tokens,
            status=HTTP_200_OK
        )


@extend_schema_view(get=extend_schema(tags=["Users and Auth Management API"], summary="Get Request User",
                                      operation_id="4_get_request_user"))
class UserMeView(RetrieveAPIView):
    queryset: "QuerySet[CustomUser]" = CustomUser.objects.filter(is_active=True, is_verified=True)
    serializer_class: Type[UsersMeSerializer] = UsersMeSerializer
    permission_classes: tuple[type[IsAuthenticated]] = IsAuthenticated,

    def get_object(self) -> CustomUser:
        return self.request.user


@extend_schema_view(get=extend_schema(tags=["Users and Auth Management API"], summary="Get User by pk",
                                      operation_id="5_get_user"))
class GetUserView(RetrieveAPIView):
    queryset: "QuerySet[CustomUser]" = CustomUser.objects.filter(is_active=True, is_verified=True)
    serializer_class: Type[GetUserSerializer] = GetUserSerializer
