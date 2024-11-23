from typing import Type

from rest_framework.serializers import ModelSerializer

from .models import Template


class TemplateSerializer(ModelSerializer):
    class Meta:
        model: Type[Template] = Template
        fields: tuple[str] = "name", "description", "price", "preview", "owner", "type", "created_at"
