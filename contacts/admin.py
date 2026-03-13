from django.contrib import admin
from .models import Contact_model


@admin.register(Contact_model)
class Contact_modelAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "phone", "user", "created_at")
    search_fields = ("name", "email", "phone", "user__username")
    list_filter = ("created_at", "user")
    ordering = ("-created_at",)