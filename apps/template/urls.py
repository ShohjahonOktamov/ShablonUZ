from django.urls import path

from .views import ListTemplateView

urlpatterns = [
    path("list/", ListTemplateView.as_view())
]
