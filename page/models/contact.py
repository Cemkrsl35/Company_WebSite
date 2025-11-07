from django.db import models
from django.utils.translation import gettext as _tr
from django.utils.translation import gettext_lazy as _
from parler.models import TranslatableModel, TranslatedFields

from page.models import seo_translations, SEOStarterModel
from utils.models import AboutBannerStarterModel


class ContactPageSeo(TranslatableModel, SEOStarterModel, AboutBannerStarterModel):
    translations = TranslatedFields(
        **AboutBannerStarterModel.translations, **seo_translations
    )
    page_image = models.ImageField(
        _("Sayfa Görseli"),
        upload_to="contact",
        blank=True,
        null=True,
    )

    class Meta:
        verbose_name = _("İletişim Sayfası")
        verbose_name_plural = _("İletişim Sayfası")

    def __str__(self):
        return _tr("İletişim Sayfası")
