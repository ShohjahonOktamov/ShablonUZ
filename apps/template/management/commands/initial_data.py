from typing import TYPE_CHECKING

import yaml
from decouple import config
from django.conf import settings
from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand
from django.core.management.color import color_style

from ...models import TemplateType

if TYPE_CHECKING:
    from django.core.management.color import Style

User = get_user_model()


class Command(BaseCommand):
    help: str = "Create initial data, including template types and superuser"

    def handle(self, *args, **options) -> None:
        self.style: "Style" = color_style(force_color=True)
        self.create_superuser()
        self.create_template_types()

    def create_superuser(self) -> None:
        superuser_username: str = config(option="DJANGO_SUPERUSER_USERNAME", cast=str)
        superuser_password: str = config(option="DJANGO_SUPERUSER_PASSWORD", cast=str)
        if not User.objects.filter(username=superuser_username).exists():
            User.objects.create_superuser(username=superuser_username,
                                          password=superuser_password)
            self.stdout.write(msg=self.style.SUCCESS(f"Superuser {superuser_username} created successfully")
                              )

    def create_template_types(self) -> None:
        with open(settings.BASE_DIR / "fixtures/template_types.yaml", 'r', encoding="utf-8") as file:
            template_types_data: dict[str, list[str]] | None = yaml.safe_load(stream=file)
            if template_types_data is not None:
                for template_type in template_types_data["template_types"]:
                    template_type_name: str = template_type["name"]
                    template_type, created = TemplateType.objects.get_or_create(name=template_type_name)
                    if created:
                        self.stdout.write(msg=self.style.SUCCESS(
                            f"{template_type_name} Template Type created successfully.")
                        )
