from django.db import models
from django.utils.translation import gettext_lazy as _


class CategoryChoices(models.TextChoices):
    TULUMBALAR_VE_KLAPELER = "tulumbalar-ve-klapeler", _("Tulumbalar ve Klapeler")
    YAGMURLAMA_BORULARI_VE_KANGAL_BORULAR = "yagmurlama-borulari-ve-kangal-borular", _("Yağmurlama Boruları ve Kangal Borular")
    DAMLAMA_BORULARI_VE_BAHCE_HORTUMLARI = "damlama-borulari-ve-bahce-hortumlari", _("Damlama Boruları ve Bahçe Hortumları")
    YAGMURLAMA_SULAMA_EK_PARCALAR = "yagmurlama-sulama-ek-parcalar", _("Yağmurlama Sulama Ek Parçalar")
    SPRINKLER = "sprinkler", _("Sprinkler")
    DAMLAMA_SULAMA_EK_PARCALAR = "damlama-sulama-ek-parcalar", _("Damlama Sulama Ek Parçalar")
    BAGLANTI_EK_PARCALAR = "baglanti-ek-parcalar", _("Bağlantı Ek Parçalar")
    VANALAR = "vanalar", _("Vanalar")
    GUBRELEME_VE_FILTRELEME = "gubreleme-ve-filtreleme", _("Gübreleme ve Filtreleme")
    KAPLIN_BAGLANTI_PARCALARI = "kaplin-baglanti-parcalari", _("Kaplin Bağlantı Parçaları")
    PEYZAJ_SULAMA_SISTEMLERI_VE_EK_PARCALARI = "peyzaj-sulama-sistemleri-ve-ek-parcalari", _("Peyzaj Sulama Sistemleri ve Ek Parçaları")
    HORTUM_YAYMA_VE_SARMA_EKIPMANLARI = "hortum-yayma-ve-sarma-ekipmanlari", _("Hortum Yayma ve Sarma Ekipmanları")


class StaticProduct(models.Model):
    title = models.CharField(_("Ürün Adı"), max_length=200)
    description = models.TextField(_("Açıklama"), blank=True)
    image = models.ImageField(_("Görsel"), upload_to="products/static", blank=True, null=True)
    price = models.DecimalField(_("Fiyat"), max_digits=10, decimal_places=2, blank=True, null=True)
    category_slug = models.CharField(_("Kategori"), max_length=80, choices=CategoryChoices.choices, db_index=True)
    is_active = models.BooleanField(_("Aktif mi?"), default=True)

    created_at = models.DateTimeField(_("Oluşturma"), auto_now_add=True)
    updated_at = models.DateTimeField(_("Güncelleme"), auto_now=True)

    class Meta:
        verbose_name = _("Ürün")
        verbose_name_plural = _("Ürünler")
        ordering = ("-created_at",)

    def __str__(self) -> str:
        return self.title

    @property
    def category(self):
        class _CategoryProxy:
            def __init__(self, slug: str, label: str):
                self.slug = slug
                self.title = label

            def get_absolute_url(self):
                from django.urls import reverse

                return reverse("product_list_by_category", kwargs={"category_slug": self.slug})

        try:
            label = CategoryChoices(self.category_slug).label
        except Exception:
            label = self.category_slug
        return _CategoryProxy(self.category_slug, label)


