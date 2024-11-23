from django.contrib.auth.models import AbstractBaseUser

# Create your models here.
from typing import Any

from django.contrib.auth.models import AbstractBaseUser, BaseUserManager
from django.core.validators import MinValueValidator
from django.db.models import Model, CharField, PositiveSmallIntegerField, ImageField, ManyToManyField, DateField, \
    ForeignKey, BooleanField, CASCADE
from phonenumber_field.modelfields import PhoneNumberField


# Create your models here.

class CustomUserManager(BaseUserManager):
    def create_user(self, phone_number: str | None, password: str | None = None, **extra_fields: Any):
        if not phone_number:
            raise ValueError("The Phone Number field must be set")

        user: AbstractBaseUser = self.model(phone_number=phone_number, **extra_fields)

        user.set_password(raw_password=password)

        user.save(using=self._db)
        return user


class CustomUser(AbstractBaseUser):
    class Meta:
        verbose_name: str = "User"
        verbose_name_plural: str = "Users"
        ordering: tuple[str] = "created_at",

    username = CharField(max_length=32, unique=True, verbose_name="Username")
    first_name = CharField(max_length=30, null=True, verbose_name="First Name")
    last_name = CharField(max_length=30, null=True, verbose_name="Last Name")
    # phone_number = PhoneNumberField(region="UZ", verbose_name="Phone Number")
    password = CharField(max_length=128, null=True, verbose_name="Password")
    # tg_username = CharField(max_length=32, null=True, verbose_name="Telegram Username")
    # address = CharField(max_length=255, null=True, verbose_name="Address")
    # avatar = ImageField(upload_to="avatars/", null=True, verbose_name="Avatar")
    # saved_houses = ManyToManyField(to="House", blank=True, verbose_name="Saved Houses")
    is_active = BooleanField(default=True, verbose_name="Is Active")
    # is_complete = BooleanField(default=False, verbose_name="Is Completed")
    created_at = DateField(auto_now_add=True, verbose_name="Created At")
    updated_at = DateField(auto_now=True, verbose_name="Updated At")

    objects: CustomUserManager = CustomUserManager()

    USERNAME_FIELD: str = "username"
    REQUIRED_FIELDS: tuple[str, str] = "first_name", "last_name"

    @property
    def full_name(self) -> str:
        return f"{self.first_name} {self.last_name}"

    def __str__(self) -> str:
        return str(self.username)


