from django.db.models import (
    Model,
    CharField, TextField, BooleanField, PositiveSmallIntegerField, DateTimeField,
    ForeignKey, OneToOneField, DO_NOTHING, CASCADE
)

from image.models import Image
from user.models import CustomUser


# Create your models here.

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
    price = PositiveSmallIntegerField(verbose_name="Price")
    image = OneToOneField(to=Image, on_delete=CASCADE, related_name="template", verbose_name="Image",
                          null=True)
    status = CharField(max_length=8, choices=STATUS_CHOICES, default="pending")
    created_at = DateTimeField(auto_now_add=True, verbose_name="Creation Time")
    updated_at = DateTimeField(auto_now=True, verbose_name="Last Update Time")

    def __str__(self) -> str:
        return str(self.name)
