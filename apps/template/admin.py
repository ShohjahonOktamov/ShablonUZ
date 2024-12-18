from django.contrib import admin

from .models import Template


# Register your models here.

class TemplateAdmin(admin.ModelAdmin):
    list_display: tuple[str] = "id", "name", "type", "status"
    list_display_links: tuple[str] = "id", "name"
    list_filter: tuple[str] = "type", "status"


admin.site.register(Template, TemplateAdmin)
