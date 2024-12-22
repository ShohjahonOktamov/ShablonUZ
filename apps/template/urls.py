from django.urls import path

from .views import UpdateTemplateView, CreateTemplateView, ListTemplatesView, GetTemplateView, DeleteTemplateView, \
    ListMyTemplatesView

urlpatterns = [
    path("update/<int:pk>/", UpdateTemplateView.as_view()),
    path("create/", CreateTemplateView.as_view()),
    path('', ListTemplatesView.as_view()),
    path("<int:pk>/", GetTemplateView.as_view()),
    path("delete/<int:pk>/", DeleteTemplateView.as_view()),
    path("my/", ListMyTemplatesView.as_view())
]
