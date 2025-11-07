from django.utils.translation import gettext_lazy as _
from parler.models import TranslatableModel, TranslatedFields
from ckeditor_uploader.fields import RichTextUploadingField

from page.models import seo_translations, SEOStarterModel
from utils.models import BannerStarterModel


class GDPRPageSeo(TranslatableModel, SEOStarterModel, BannerStarterModel):
    translations = TranslatedFields(
        content=RichTextUploadingField(_("İçerik"), blank=True, null=True),
        **BannerStarterModel.translations,
        **seo_translations
    )

    class Meta:
        verbose_name = _("KVKK Sayfası")
        verbose_name_plural = _("KVKK Sayfası")
