from math import isnan

from django.core.exceptions import ValidationError
from django.core.validators import MinValueValidator
from django.db.models import (
    Model,
    CharField, TextField, BooleanField, FloatField, DateTimeField,
    ForeignKey, OneToOneField, DO_NOTHING, CASCADE
)
from image.models import Image
from user.models import CustomUser


# Create your models here.

def validate_template_price_not_nan(value: int | float):
    if isnan(value):
        raise ValidationError(message="Template Price cannot be NaN.")


class TemplateType(Model):
    class Meta:
        verbose_name: str = "Template Type"
        verbose_name_plural: str = "Template Types"
        ordering: tuple[str] = "created_at",

    name = CharField(unique=True, max_length=32, verbose_name="Template Type Name")
    is_active = BooleanField(default=True)
    created_at = DateTimeField(auto_now_add=True, verbose_name="Template Type Creation Time")

    def __str__(self) -> str:
        return str(self.name)


class Template(Model):
    class Meta:
        verbose_name: str = "Template"
        verbose_name_plural: str = "Templates"
        ordering: tuple[str] = "created_at",

    STATUS_CHOICES: list[tuple[str]] = [
        ("pending", "Pending"),
        ("approved", "Approved"),
        ("rejected", "Rejected")
    ]

    type = ForeignKey(to=TemplateType, to_field="name", verbose_name="Template Type", on_delete=DO_NOTHING)
    owner = ForeignKey(to=CustomUser, verbose_name="Owner", on_delete=CASCADE)
    name = CharField(max_length=64, verbose_name="Name")
    description = TextField(verbose_name="Description")
    price = FloatField(verbose_name="Price",
                       validators=[validate_template_price_not_nan, MinValueValidator(limit_value=0.0)])
    image = OneToOneField(to=Image, on_delete=CASCADE, related_name="template", verbose_name="Image",
                          null=True)
    link = CharField(max_length=512, verbose_name="Link", null=True)
    status = CharField(max_length=8, choices=STATUS_CHOICES, default="pending", verbose_name="Status")
    service = BooleanField(default=False, verbose_name="Is Service")
    created_at = DateTimeField(auto_now_add=True, verbose_name="Creation Time")
    updated_at = DateTimeField(auto_now=True, verbose_name="Last Update Time")

    def __str__(self) -> str:
        return str(self.name)
