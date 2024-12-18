from typing import TYPE_CHECKING

from rest_framework.permissions import BasePermission

if TYPE_CHECKING:
    from rest_framework.request import Request
    from rest_framework.views import View
    from django.db.models import Model


class IsOwner(BasePermission):
    def has_object_permission(self, request: "Request", view: "View", obj: "Model") -> bool:
        return obj.owner == request.user
