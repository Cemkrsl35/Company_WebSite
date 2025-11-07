from django.db import models
from django.utils.translation import gettext_lazy as _
from django.utils.translation import gettext as _tr

from ckeditor.fields import RichTextField
from parler.models import TranslatableModel, TranslatedFields

from page.models import seo_translations, SEOStarterModel
from utils.models import AboutBannerStarterModel


class AboutPageSeo(TranslatableModel, SEOStarterModel, AboutBannerStarterModel):
    translations = TranslatedFields(
        **AboutBannerStarterModel.translations,
        **seo_translations,
        content=RichTextField(verbose_name=_("Sayfa İçeriği"), blank=True, null=True),
    )
    page_image = models.ImageField(
        _("Sayfa Görseli"), upload_to="about", blank=True, null=True
    )

    class Meta:
        verbose_name = _("Hakkımızda Sayfası")
        verbose_name_plural = _("Hakkımızda Sayfası")

    def __str__(self):
        return _tr("Hakkımızda Sayfası")


class AboutHistoryPageSeo(TranslatableModel, SEOStarterModel, AboutBannerStarterModel):
    translations = TranslatedFields(
        **AboutBannerStarterModel.translations,
        **seo_translations,
    )
    page_image = models.ImageField(
        _("Sayfa Görseli"), upload_to="about/history", blank=True, null=True
    )

    class Meta:
        verbose_name = _("Tarihçe Sayfası")
        verbose_name_plural = _("Tarihçe Sayfası")

    def __str__(self):
        return _tr("Tarihçe Sayfası")


class FAQPageSeo(SEOStarterModel, AboutBannerStarterModel, TranslatableModel):
    translations = TranslatedFields(
        **AboutBannerStarterModel.translations,
        **seo_translations,
    )
    page_image = models.ImageField(
        _("Sayfa Görseli"), upload_to="about/faq", blank=True, null=True
    )

    class Meta:
        verbose_name = _("SSS Sayfası")
        verbose_name_plural = _("SSS Sayfası")

    def __str__(self):
        return _tr("SSS Sayfası")


class FAQ(TranslatableModel):
    translations = TranslatedFields(
        question=models.CharField(max_length=250, verbose_name=_("Soru")),
        answer=RichTextField(verbose_name=_("Cevap")),
    )

    class Meta:
        verbose_name = _("Sıkça Sorulan Soru")
        verbose_name_plural = _("Sıkça Sorulan Sorular")

    def __str__(self):
        return self.question
