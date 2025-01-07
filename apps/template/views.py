from typing import TYPE_CHECKING, Type

from drf_spectacular.utils import extend_schema_view, extend_schema
from rest_framework.generics import UpdateAPIView, CreateAPIView, ListAPIView, RetrieveAPIView, DestroyAPIView
from rest_framework.permissions import IsAuthenticated

from .models import Template
from .permissions import IsOwner
from .serializers import UpdateTemplateSerializer, CreateTemplateSerializer, ListTemplatesSerializer, \
    ListMyTemplatesSerializer, \
    GetTemplateSerializer, \
    DeleteTemplateSerializer

if TYPE_CHECKING:
    from django.db.models import QuerySet


# Create your views here.


# @extend_schema(tags=["Templates Management API"], operation_id="2_upload_template_image")
# class UploadTemplateImageView(CreateAPIView):
#     serializer_class: Type[UploadTemplateImageSerializer] = UploadTemplateImageSerializer
#
#     def post(self, request: "Request", *args, **kwargs) -> Response:
#         serializer: UploadTemplateImageSerializer = self.get_serializer(data=request.data, *args, **kwargs)
#         serializer.is_valid(raise_exception=True)
#
#         image: Image =

@extend_schema_view(patch=
                    extend_schema(tags=["Templates Management API"], summary="Update Template",
                                  operation_id="1_update_template"))
class UpdateTemplateView(UpdateAPIView):
    queryset: "QuerySet[Template]" = Template.objects.filter(type__is_active=True, status="approved")
    serializer_class: Type[UpdateTemplateSerializer] = UpdateTemplateSerializer
    permission_classes: tuple[Type[IsAuthenticated]] = IsAuthenticated, IsOwner

    @property
    def allowed_methods(self) -> list[str]:
        return ["OPTIONS", "PATCH"]


@extend_schema_view(
    post=extend_schema(tags=["Templates Management API"], summary="Create Template", operation_id="3_create_template"))
class CreateTemplateView(CreateAPIView):
    serializer_class: Type[CreateTemplateSerializer] = CreateTemplateSerializer
    permission_classes: tuple[Type[IsAuthenticated]] = IsAuthenticated,


@extend_schema_view(
    get=extend_schema(tags=["Templates Management API"], summary="List all Templates", operation_id="4_list_templates"))
class ListTemplatesView(ListAPIView):
    queryset: "QuerySet[Template]" = Template.objects.filter(type__is_active=True, status="approved",
                                                             owner__is_active=True, owner__is_verified=True)
    serializer_class: Type[ListTemplatesSerializer] = ListTemplatesSerializer


@extend_schema_view(
    get=extend_schema(tags=["Templates Management API"], summary="Get Template by pk", operation_id="5_get_template"))
class GetTemplateView(RetrieveAPIView):
    queryset: "QuerySet[Template]" = Template.objects.filter(type__is_active=True, status="approved",
                                                             owner__is_active=True, owner__is_verified=True)
    serializer_class: Type[GetTemplateSerializer] = GetTemplateSerializer


@extend_schema_view(get=extend_schema(tags=["Templates Management API"], summary="List current User's Templates",
                                      operation_id="6_list_my_templates"))
class ListMyTemplatesView(ListAPIView):
    serializer_class: Type[ListMyTemplatesSerializer] = ListMyTemplatesSerializer
    permission_classes: tuple[Type[IsAuthenticated]] = IsAuthenticated,

    def get_queryset(self) -> "QuerySet[Template]":
        return Template.objects.filter(owner=self.request.user)


@extend_schema_view(delete=extend_schema(tags=["Templates Management API"], summary="Delete Template",
                                         operation_id="7_delete_template"))
class DeleteTemplateView(DestroyAPIView):
    queryset: "QuerySet[Template]" = Template.objects.filter(type__is_active=True)
    serializer_class: Type[DeleteTemplateSerializer] = DeleteTemplateSerializer
    permission_classes: tuple[Type[IsAuthenticated]] = IsAuthenticated, IsOwner
