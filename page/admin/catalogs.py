from django.contrib import admin
from django.utils.translation import gettext_lazy as _
from parler.admin import TranslatableAdmin

from page import models
from page.admin.common import seo_fields, banner_fields
from utils.admin import OneEntityModel


@admin.register(models.CatalogsPageSeo)
class CatalogsPageSeoAdmin(TranslatableAdmin, OneEntityModel):
    fieldsets = (
        (_("Banner Bilgileri"), {"fields": banner_fields}),
        (_("Seo Bilgileri"), {"fields": seo_fields}),
    )
    filter_vertical = ("meta_keywords",)


@admin.register(models.Catalog)
class CatalogAdmin(admin.ModelAdmin):
    fields = ("name", "image", "pdf_file", "order", "is_active")
    list_display = ("id", "name", "order", "is_active")
    list_editable = ("order", "is_active")
    search_fields = ("name",)
    ordering = ("order", "id")

