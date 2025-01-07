from typing import Type

from drf_spectacular.openapi import OpenApiExample
from drf_spectacular.utils import extend_schema_serializer
from phonenumber_field.serializerfields import PhoneNumberField
from rest_framework.serializers import Serializer, ModelSerializer, CharField, ValidationError

from .models import CustomUser


class SignUpSerializer(ModelSerializer):
    class Meta:
        model: Type[CustomUser] = CustomUser
        fields: tuple[str] = "first_name", "phone_number", "password"
        extra_kwargs: dict[str, dict[str, bool]] = {
            "password": {"write_only": True}
        }

    def create(self, validated_data: dict[str, str]):
        password: str = validated_data.pop("password")
        user: CustomUser = self.Meta.model(**validated_data)
        user.set_password(password)
        user.save()
        return user


@extend_schema_serializer(
    examples=[
        OpenApiExample(
            name="Example",
            value={
                "phone_number": "+998991234567",
                "otp_code": "123456"
            }, request_only=True
        )
    ]
)
class VerifyCodeRequestSerializer(Serializer):
    phone_number = PhoneNumberField(region="UZ", max_length=13, required=True)
    otp_code = CharField(max_length=6, required=True)

    def validate(self, data: dict[str, str]) -> dict[str, str] | None:
        otp_secret: str | None = self.context.get("otp_secret")  # get the otp_secret

        if otp_secret is None:
            raise ValidationError(
                detail={
                    "otp_secret":
                        ["This field is required."]
                },
                code="otp_secret_not_provided")

        if otp_secret == "" or otp_secret.isspace():
            raise ValidationError(
                detail={
                    "otp_secret":
                        ["This field may not be blank."]
                },
                code="empty_otp_secret")

        otp_code: str | None = data.get("otp_code")  # get the otp_code

        # if the otp_code is not provided
        if otp_code is None:
            raise ValidationError(
                detail={
                    "otp_code":
                        ["This field is required."]
                },
                code="otp_code_not_provided")

        # if the otp_code field is empty
        if otp_code == "" or otp_code.isspace():
            raise ValidationError(
                detail={
                    "otp_code":
                        ["This field may not be blank."]
                },
                code="empty_otp_code")

        # if the length of the otp_code is not equal to 6 or if it does not fully consist of digits
        if len(otp_code) != 6 or not otp_code.isdigit():
            raise ValidationError(
                detail={
                    "otp_code":
                        ["Enter a valid otp code."]
                },
                code="invalid_otp_code_format"
            )

        return data | {"otp_secret": otp_secret}


class LoginSerializer(Serializer):
    phone_number = PhoneNumberField(region="UZ", required=True)
    password = CharField(write_only=True, required=True)


class UsersMeSerializer(ModelSerializer):
    class Meta:
        model: Type[CustomUser] = CustomUser
        fields: tuple[
            str] = "id", "first_name", "last_name", "phone_number", "payme", "created_at", "updated_at"


class GetUserSerializer(ModelSerializer):
    class Meta:
        model: Type[CustomUser] = CustomUser
        fields: tuple[
            str] = "id", "first_name", "last_name", "phone_number", "payme", "created_at", "updated_at"
