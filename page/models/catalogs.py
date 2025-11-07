from django.db import models
from django.utils.translation import gettext_lazy as _
from django.utils.translation import gettext as _tr
from parler.models import TranslatableModel, TranslatedFields


from page.models import seo_translations, SEOStarterModel
from utils.models import TimestampStarterModel, BannerStarterModel


class CatalogsPageSeo(TranslatableModel, SEOStarterModel, BannerStarterModel):
    translations = TranslatedFields(
        **BannerStarterModel.translations,
        **seo_translations,
    )

    class Meta:
        verbose_name = _("Kataloglar Sayfası")
        verbose_name_plural = _("Kataloglar Sayfası")

    def __str__(self):
        return _tr("Kataloglar Sayfası")


class Catalog(TimestampStarterModel):
    name = models.CharField(_("Katalog Adı"), max_length=200)
    image = models.ImageField(_("Katalog Görseli"), upload_to="catalogs/img/")
    pdf_file = models.FileField(_("Katalog PDF Dosyası"), upload_to="catalogs/pdfs/")
    order = models.IntegerField(default=1, verbose_name=_("Sıralama"))
    is_active = models.BooleanField(default=True, verbose_name=_("Aktif mi?"))

    class Meta:
        verbose_name = _("Katalog")
        verbose_name_plural = _("Kataloglar")
        ordering = ("order",)

    def __str__(self):
        return self.name
