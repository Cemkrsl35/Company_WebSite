from django.db import models
from django.utils.translation import gettext as _tr
from django.utils.translation import gettext_lazy as _
from parler.models import TranslatableModel, TranslatedFields

from page.models import seo_translations, SEOStarterModel
from utils.models import AboutBannerStarterModel


class CareersPageSeo(TranslatableModel, SEOStarterModel, AboutBannerStarterModel):
    translations = TranslatedFields(
        **AboutBannerStarterModel.translations, **seo_translations
    )
    page_image = models.ImageField(
        _("Sayfa Görseli"),
        upload_to="careers",
        blank=True,
        null=True,
    )

    class Meta:
        verbose_name = _("Kariyer Sayfası")
        verbose_name_plural = _("Kariyer Sayfası")

    def __str__(self):
        return _tr("Kariyer Sayfası")


class CareerApplication(models.Model):
    first_name = models.CharField(max_length=200, verbose_name=_("Adı"))
    last_name = models.CharField(max_length=200, verbose_name=_("Soyadı"))
    email = models.EmailField(verbose_name=_("Email"))
    phone = models.CharField(max_length=15, verbose_name=_("Telefon Numarası"))
    position = models.CharField(max_length=200, verbose_name=_("Pozisyon"))
    message = models.TextField(verbose_name=_("Mesaj"))
    resume = models.FileField(upload_to="careers/resumes/", verbose_name=_("CV"))
    created_date = models.DateTimeField(
        auto_now_add=True,
        verbose_name=_("Oluşturulma Tarihi"),
    )
    modified_date = models.DateTimeField(
        auto_now=True,
        verbose_name=_("Güncellenme Tarihi"),
    )
    is_read = models.BooleanField(default=False, verbose_name=_("Okundu"))

    class Meta:
        verbose_name = _("Kariyer Başvurusu")
        verbose_name_plural = _("Kariyer Başvuruları")

    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"

    def __str__(self):
        return self.full_name
