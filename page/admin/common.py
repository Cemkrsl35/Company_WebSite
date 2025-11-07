from page.models import seo_translations

# Minimal exports to satisfy other admin modules (e.g. career/admin.py)
seo_fields = tuple(seo_translations.keys()) + ("meta_keywords",)
banner_fields = ("banner_name", "banner_title", "banner_description", "banner_image")


