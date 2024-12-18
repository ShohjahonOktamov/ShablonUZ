from django.urls import path

from .views import UploadImageView, ListImagesView, GetImageView, DeleteImageView

urlpatterns = [
    path("upload/", UploadImageView.as_view()),
    path("", ListImagesView.as_view()),
    path("<int:pk>/", GetImageView.as_view()),
    path("delete/<int:pk>/", DeleteImageView.as_view())
]
