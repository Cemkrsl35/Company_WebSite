from django.db import models
from django.utils.translation import gettext as _tr
from django.utils.translation import gettext_lazy as _
from parler.models import TranslatableModel, TranslatedFields

from page.models import seo_translations, SEOStarterModel


class HomePageSeo(TranslatableModel, SEOStarterModel):
    translations = TranslatedFields(**seo_translations)

    def __str__(self):
        return _tr("Anasayfa SEO")

    class Meta:
        verbose_name = _("Anasayfa SEO")
        verbose_name_plural = _("Anasayfa SEO")


class HomeSlider(TranslatableModel):
    translations = TranslatedFields(
        top_title=models.CharField(
            _("Üst Başlık"),
            blank=True,
            null=True,
            max_length=100,
        ),
        title=models.CharField(_("Başlık"), blank=True, null=True, max_length=100),
        description=models.TextField(_("Açıklama"), null=True, blank=True),
    )
    image = models.ImageField(_("Resim"), upload_to="home/slides")
    order = models.IntegerField(_("Sıra"), default=0)
    link = models.URLField(_("Detay Linki"), max_length=100, blank=True, null=True)
    is_active = models.BooleanField(_("Aktif Mi?"), default=True)

    def __str__(self):
        return _("Anasayfa Slider %s") % self.id

    class Meta:
        verbose_name = _("Anasayfa Slider")
        verbose_name_plural = _("Anasayfa Sliders")
        ordering = ("order",)
