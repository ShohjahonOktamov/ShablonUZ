# Create your models here.
from typing import Any

from django.contrib.auth.models import AbstractBaseUser, BaseUserManager
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.db.models import CharField, DateField, \
    BooleanField
from phonenumber_field.modelfields import PhoneNumberField


# Create your models here.

class CustomUserManager(BaseUserManager):
    def create_user(self, phone_number: str | None, password: str | None = None, **extra_fields: Any):
        if not phone_number:
            raise ValueError("The Phone Number field must be set")

        user: AbstractBaseUser = self.model(phone_number=phone_number, **extra_fields)

        if password:
            user.set_password(raw_password=password)
        else:
            raise ValueError("The Password must be provided")

        user.save(using=self._db)
        return user


class CustomUser(AbstractBaseUser):
    class Meta:
        verbose_name: str = "User"
        verbose_name_plural: str = "Users"
        ordering: tuple[str] = "created_at",

    # username = CharField(max_length=32, unique=True, verbose_name="Username")
    first_name = CharField(max_length=30, null=True, verbose_name="First Name")
    last_name = CharField(max_length=30, null=True, verbose_name="Last Name")
    phone_number = PhoneNumberField(region="UZ", verbose_name="Phone Number")
    # password = CharField(max_length=128, validators=[validate_password], verbose_name="Password")
    is_active = BooleanField(default=False, verbose_name="Is Active")
    is_verified = BooleanField(default=False, verbose_name="Is Verified")
    # is_complete = BooleanField(default=False, verbose_name="Is Completed")
    created_at = DateField(auto_now_add=True, verbose_name="Created At")
    updated_at = DateField(auto_now=True, verbose_name="Updated At")

    objects: CustomUserManager = CustomUserManager()

    USERNAME_FIELD: str = "phone_number"
    REQUIRED_FIELDS: tuple[str, str] = "first_name"

    def clean(self) -> None:
        if CustomUser.objects.filter(phone_number=self.phone_number, is_verified=True).exclude(pk=self.pk).exists():
            raise ValidationError(message="User with such phone number already exists.")

    def save(self, *args, **kwargs) -> None:
        self.clean()
        if self.password:
            validate_password(password=self.password)
        super().save(*args, **kwargs)

    @property
    def full_name(self) -> str:
        return f"{self.first_name}" + (f" {self.last_name}" if self.last_name else "")

    def __str__(self) -> str:
        return str(self.phone_number)
