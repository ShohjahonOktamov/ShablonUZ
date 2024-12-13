from django.db.models import (
    Model,
    CharField, TextField, BooleanField, ImageField, PositiveSmallIntegerField, DateTimeField,
    ForeignKey, DO_NOTHING, CASCADE
)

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

    type = ForeignKey(to=TemplateType, to_field="name", verbose_name="Template Type", on_delete=DO_NOTHING)
    owner = ForeignKey(to=CustomUser, verbose_name="Template Owner", on_delete=CASCADE)
    name = CharField(max_length=64, verbose_name="Template Name")
    description = TextField(verbose_name="Template Description")
    price = PositiveSmallIntegerField(verbose_name="Template Price")
    preview = ImageField(upload_to="templates/", max_length=255, verbose_name="Template Preview Image")
    created_at = DateTimeField(auto_now_add=True, verbose_name="Template Creation Time")
    updated_at = DateTimeField(auto_now=True, verbose_name="Template Last Update Time")

    def __str__(self) -> str:
        return str(self.name)
