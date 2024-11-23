from typing import TYPE_CHECKING, Type

from rest_framework.generics import ListAPIView

from .models import Template
from .serializers import TemplateSerializer

if TYPE_CHECKING:
    from django.db.models import QuerySet


# Create your views here.


class ListTemplateView(ListAPIView):
    queryset: "QuerySet[Template]" = Template.objects.filter(type__is_active=True)
    serializer_class: Type[TemplateSerializer] = TemplateSerializer
