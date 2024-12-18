from typing import Type

from rest_framework.serializers import ModelSerializer

from .models import Image


class UploadImageSerializer(ModelSerializer):
    class Meta:
        model: Type[Image] = Image
        fields: tuple[str] = "id", "image", "url"
        read_only_fields: tuple[str] = "id", "url",

        extra_kwargs: dict[str, dict[str, bool]] = {
            "image": {"write_only": True}
        }


class ListImagesSerializer(ModelSerializer):
    class Meta:
        model: Type[Image] = Image
        fields: tuple[str] = "id", "url", "uploaded_at"


class GetImageSerializer(ModelSerializer):
    class Meta:
        model: Type[Image] = Image
        fields: tuple[str] = "id", "url", "uploaded_at"


class DeleteImageSerializer(ModelSerializer):
    class Meta:
        model: Type[Image] = Image
