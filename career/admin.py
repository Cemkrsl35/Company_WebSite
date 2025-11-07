from django.contrib import admin
from django.utils.translation import gettext_lazy as _
from parler.admin import TranslatableAdmin

from career import models
from page.admin import seo_fields
from utils.admin import OneEntityModel


@admin.register(models.CareersPageSeo)
class CareersPageSeoAdmin(TranslatableAdmin, OneEntityModel):
    fieldsets = (
        (_("Sayfa Bilgileri"), {"fields": ("page_image",)}),
        (_("Banner Bilgileri"), {"fields": ("banner_name", "banner_title")}),
        (_("Seo Bilgileri"), {"fields": seo_fields}),
    )
    filter_vertical = ("meta_keywords",)


@admin.register(models.CareerApplication)
class CareerApplicationAdmin(admin.ModelAdmin):
    list_display = (
        "full_name",
        "email",
        "phone",
        "position",
        "created_date",
        "is_read",
    )
    ordering = ("-created_date",)
    readonly_fields = ("created_date", "modified_date")
    fields = (
        "first_name",
        "last_name",
        "email",
        "phone",
        "position",
        "message",
        "resume",
        "created_date",
        "is_read",
    )
    list_display_links = ("full_name",)
    list_editable = ("is_read",)
    list_filter = ("is_read",)
    search_fields = ("first_name", "last_name", "email", "phone", "position")
