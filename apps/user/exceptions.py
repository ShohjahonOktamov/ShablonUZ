class OTPException(Exception):
    status_code: int = 400
    default_detail: str = "OTP verification failed."
    default_code: str = "otp_failed"

