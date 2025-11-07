from django.contrib import admin

from page.models.static_products import StaticProduct


@admin.register(StaticProduct)
class StaticProductAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "category_slug", "price", "is_active", "created_at")
    list_filter = ("category_slug", "is_active")
    search_fields = ("title", "description")
    list_editable = ("is_active",)
    ordering = ("-created_at",)
    fieldsets = (
        (None, {"fields": ("title", "description", "image")}),
        ("Ürün Bilgileri", {"fields": ("price", "category_slug", "is_active")}),
    )
