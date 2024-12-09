import random
import string
from secrets import token_urlsafe

from django.conf import settings
from django.contrib.auth.hashers import make_password, check_password
from django.utils.translation import gettext_lazy as _
from redis import Redis

from .exceptions import OTPException

redis_conn: Redis = Redis.from_url(settings.REDIS_URL)



def send_sms(phone_number: str, otp_code: str) -> None:
    print(f"""
----------------------------|
Phone Number: {phone_number}| <-----
OTP Code: {otp_code}        | <-----
----------------------------|
""")

