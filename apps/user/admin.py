from django.contrib import admin

from .models import CustomUser


# Register your models here.


class CustomUserAdmin(admin.ModelAdmin):
    readonly_fields: tuple[str] = "id",
    list_display: tuple[str] = "id", "phone_number", "full_name", "is_active", "is_verified"
    list_display_links: tuple[str] = "id", "phone_number", "full_name"
    list_filter: tuple[str] = "is_active", "is_verified"


admin.site.register(CustomUser, CustomUserAdmin)
