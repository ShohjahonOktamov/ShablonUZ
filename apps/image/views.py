from typing import Type, TYPE_CHECKING

from drf_spectacular.utils import extend_schema_view, extend_schema
from rest_framework.generics import CreateAPIView, ListAPIView, RetrieveAPIView, DestroyAPIView

from .models import Image
from .serializers import UploadImageSerializer, ListImagesSerializer, GetImageSerializer, DeleteImageSerializer

if TYPE_CHECKING:
    from django.db.models import QuerySet


# Create your views here.

@extend_schema_view(post=
                    extend_schema(tags=["Images Management API"], summary="Upload Image",
                                  operation_id="1_create_image"))
class UploadImageView(CreateAPIView):
    serializer_class: Type[UploadImageSerializer] = UploadImageSerializer
    # permission_classes: tuple[Type[IsAuthenticated]] = IsAuthenticated,


@extend_schema_view(
    get=extend_schema(tags=["Images Management API"], summary="List all Images", operation_id="2_list_images"))
class ListImagesView(ListAPIView):
    queryset: "QuerySet[Image]" = Image.objects.all()
    serializer_class: Type[ListImagesSerializer] = ListImagesSerializer


@extend_schema_view(
    get=extend_schema(tags=["Images Management API"], summary="Get Image by pk", operation_id="3_get_image"))
class GetImageView(RetrieveAPIView):
    queryset: "QuerySet[Image]" = Image.objects.all()
    serializer_class: Type[GetImageSerializer] = GetImageSerializer


@extend_schema_view(delete=extend_schema(tags=["Images Management API"], summary="Delete Image",
                                         operation_id="4_delete_image"))
class DeleteImageView(DestroyAPIView):
    queryset: "QuerySet[Image]" = Image.objects.all()
    serializer_class: Type[DeleteImageSerializer] = DeleteImageSerializer
