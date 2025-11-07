from django.db import models
from django.urls import reverse
from django.utils.translation import gettext_lazy as _
from django.utils.translation import gettext as _tr
from parler.models import TranslatableModel, TranslatedFields
from parler.utils.context import switch_language

from page.models import seo_translations, SEOStarterModel
from utils.models import TimestampStarterModel, BannerStarterModel


class ProductCategoryPageSeo(TranslatableModel, SEOStarterModel, BannerStarterModel):
    translations = TranslatedFields(
        **BannerStarterModel.translations,
        **seo_translations,
    )

    class Meta:
        verbose_name = _("Ürün Kategorileri Sayfası")
        verbose_name_plural = _("Ürün Kategorileri Sayfası")

    def __str__(self):
        return _tr("Ürün Kategorileri Sayfası")


class ProductListPageSeo(TranslatableModel, SEOStarterModel, BannerStarterModel):
    translations = TranslatedFields(
        **BannerStarterModel.translations,
        **seo_translations,
    )

    class Meta:
        verbose_name = _("Ürün Listesi Sayfası")
        verbose_name_plural = _("Ürün Listesi Sayfası")

    def __str__(self):
        return _tr("Ürün Listesi Sayfası")


class ProductCategory(
    TranslatableModel, SEOStarterModel, TimestampStarterModel, BannerStarterModel
):
    translations = TranslatedFields(
        label=models.CharField(_("Etiket"), max_length=100, default="WT AGRO"),
        title=models.CharField(_("Başlık"), max_length=100),
        slug=models.SlugField(_("URL Uzantısı"), max_length=100),
        **BannerStarterModel.translations,
        **seo_translations,
    )
    in_navbar = models.BooleanField(
        default=False, verbose_name=_("Navigasyon içerisinde mi?")
    )
    in_home = models.BooleanField(
        default=False, verbose_name=_("Anasayfa içerisinde mi?")
    )
    button_color = models.CharField(_("Buton rengi"), max_length=100, default="#66B54F")

    order = models.IntegerField(default=0, verbose_name=_("Sıralama"))
    image = models.ImageField(
        verbose_name=_("Kategori Görseli"),
        upload_to="products/categories",
        blank=True,
        null=True,
    )
    is_active = models.BooleanField(default=True, verbose_name=_("Aktif mi?"))

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = _("Ürün Kategorisi")
        verbose_name_plural = _("Ürün Kategorileri")
        ordering = ("order",)

    def get_absolute_url(self):
        with switch_language(self):
            return reverse(f"product_category_detail", args=(self.slug,))


class ProductItem(TranslatableModel, TimestampStarterModel):
    translations = TranslatedFields(
        title=models.CharField(_("Başlık"), max_length=200),
        slug=models.SlugField(_("Slug"), max_length=200),
    )
    category = models.ForeignKey(
        ProductCategory,
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        verbose_name=_("Kategori"),
        related_name="product_items",
    )
    image = models.ImageField(
        _("Ürün Görseli"), upload_to="products/items", blank=True, null=True
    )
    order = models.IntegerField(default=1, verbose_name=_("Sıralama"))
    is_active = models.BooleanField(default=True, verbose_name=_("Aktif mi?"))

    class Meta:
        verbose_name = _("Ürün")
        verbose_name_plural = _("Ürünler")
        ordering = ("order",)

    def __str__(self):
        return self.title


def get_productitem_queryset():
    query = ProductItem.objects.filter(is_active=True)
    query = query.filter(category__isnull=False, category__is_active=True)
    return query.distinct()
