from django.db.models import Model, ImageField, DateTimeField


# Create your models here.

class Image(Model):
    image = ImageField(upload_to="templates", max_length=255, verbose_name="Image")
    uploaded_at = DateTimeField(auto_now_add=True, verbose_name="Image Upload Time")

    def __str__(self) -> str:
        return str(self.id)

    @property
    def url(self) -> str:
        return str(self.image.url)
