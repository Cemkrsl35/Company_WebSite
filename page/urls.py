from django.urls import path
from django.utils.translation import gettext_lazy as _

from page import views

urlpatterns = [
    path("", views.HomePage.as_view(), name="home"),
    path(_("hakkimizda/"), views.AboutPage.as_view(), name="about"),
    path(_("tarihce/"), views.AboutHistoryPage.as_view(), name="about_history"),
    path(_("sss/"), views.FAQPage.as_view(), name="faq"),
    path(
        _("urun-kategorileri/"),
        views.ProductCategoryListView.as_view(),
        name="product_categories",
    ),
    path(
        _("urun-kategorileri/"),
        views.ProductCategoryListView.as_view(),
        name="product_categories",
    ),
    path(
        _("urun-kategorileri/<slug:slug>/"),
        views.ProductCategoryDetailView.as_view(),
        name="product_category_detail",
    ),
    path(_("urunler/"), views.ProductListView.as_view(), name="products"),

    path(_("kataloglar/"), views.CatalogsListView.as_view(), name="catalogs"),

    path(_("iletisim/"), views.ContactPage.as_view(), name="contact"),
    path(_("kvkk/"), views.KVKKPage.as_view(), name="kvkk"),
    path(_("cerez-ayarlari/"), views.CookieSettingsPage.as_view(), name="cookie_settings"),
    path("products/<slug:category_slug>/", views.StaticProductListByCategoryView.as_view(), name="product_list_by_category"),
]
