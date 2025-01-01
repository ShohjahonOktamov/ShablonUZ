from django.contrib import admin
from django.utils.html import format_html

from .models import Template


# Register your models here.

class TemplateAdmin(admin.ModelAdmin):
    list_display: tuple[str] = "id", "name", "type", "price", "status"
    list_display_links: tuple[str] = "id", "name"
    list_filter: tuple[str] = "type", "status"

    fields = "id", "name", "type", "price", "description", "image", "image_preview", "status"
    readonly_fields: tuple[str] = "id", "image_preview"

    @staticmethod
    def image_preview(obj: Template) -> str:
        if obj.image is None:
            return "No Image"

        return format_html('<img src="{}" width="150" height="150" />', obj.image.url)

    image_preview.short_description = "Image Preview"


admin.site.register(Template, TemplateAdmin)
