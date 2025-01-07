from typing import Type

from rest_framework.serializers import ModelSerializer

from .models import Template


class UpdateTemplateSerializer(ModelSerializer):
    class Meta:
        model: Type[Template] = Template
        fields: tuple[
            str] = "id", "name", "description", "price", "image", "owner", "type", "link", "status", "service", "created_at", "updated_at"
        read_only_fields: tuple[str] = "id", "owner", "status", "created_at", "updated_at"


class CreateTemplateSerializer(ModelSerializer):
    class Meta:
        model: Type[Template] = Template
        fields: tuple[
            str] = "id", "name", "description", "price", "image", "owner", "type", "link", "status", "service", "created_at"
        read_only_fields: tuple[str] = "id", "owner", "status", "created_at"

    def create(self, validated_data: dict[str, str | int]) -> dict[str, str | int]:
        validated_data["owner"]: str = self.context.get("request").user

        return super().create(validated_data=validated_data)


class ListTemplatesSerializer(ModelSerializer):
    class Meta:
        model: Type[Template] = Template
        fields: tuple[
            str] = "id", "name", "description", "price", "image", "owner", "type", "link", "service", "created_at"


class ListMyTemplatesSerializer(ModelSerializer):
    class Meta:
        model: Type[Template] = Template
        fields: tuple[
            str] = "id", "name", "description", "price", "image", "owner", "type", "link", "status", "service", "created_at"


class GetTemplateSerializer(ModelSerializer):
    class Meta:
        model: Type[Template] = Template
        fields: tuple[
            str] = "id", "name", "description", "price", "image", "owner", "type", "link", "status", "service", "created_at"


class DeleteTemplateSerializer(ModelSerializer):
    class Meta:
        model: Type[Template] = Template

# class UploadTemplateImageSerializer(Serializer):
#     image = ImageField(max_length=255)
