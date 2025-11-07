from django.views.generic import TemplateView, ListView
from django.http import Http404
from django.views.generic.edit import FormMixin
from django.utils.translation import gettext_lazy as _
from django.shortcuts import redirect
from django.contrib import messages
from parler.views import TranslatableSlugMixin
from utils.recaptcha import validate_recaptcha, RecaptchaValidationError

from page import filters

from utils.views import (
    PaginatedListViewMixin,
    TranslatableDetailViewMixin,
    DetailListView,
    FilteredListViewMixin,
    CategoriedListView,
)
from page import models
from page.models.static_products import StaticProduct, CategoryChoices


class HomePage(TemplateView):
    template_name = "page/home.html"


class AboutPage(TemplateView):
    template_name = "page/about.html"


class AboutHistoryPage(TemplateView):
    template_name = "page/about_history.html"


class FAQPage(TemplateView):
    template_name = "page/faq.html"


class ProductCategoryListView(PaginatedListViewMixin, ListView):
    paginate_by = 200
    template_name = "page/products/product-categories.html"
    context_object_name = "categories"
    model = models.ProductCategory
    queryset = models.ProductCategory.objects.filter(is_active=True)


class ProductCategoryDetailView(TranslatableDetailViewMixin, DetailListView):
    paginate_by = 200
    template_name = "page/products/product-list.html"
    context_object_name = "product_items"
    view_url_name = "product_category_detail"
    model = models.ProductCategory

    def get_detail_queryset(self):
        return models.ProductCategory.objects.filter(is_active=True)

    def get_queryset(self):
        return self.object.product_items.filter(is_active=True)


class ProductListView(PaginatedListViewMixin, FilteredListViewMixin, ListView):
    paginate_by = 200
    template_name = "page/products/product-list.html"
    context_object_name = "product_items"
    model = models.ProductItem
    queryset = models.ProductItem.objects.filter(is_active=True)
    filter_class = filters.ProductItemFilter




class CatalogsListView(PaginatedListViewMixin, ListView):
    paginate_by = 200
    template_name = "page/catalogs.html"
    context_object_name = "catalogs"
    model = models.Catalog
    queryset = models.Catalog.objects.filter(is_active=True)




 


class ContactPage(TemplateView):
    template_name = "page/contact.html"


class KVKKPage(TemplateView):
    template_name = "page/kvkk.html"


class CookieSettingsPage(TemplateView):
    template_name = "page/cookie-settings.html"


class StaticProductListByCategoryView(PaginatedListViewMixin, ListView):
    template_name = "page/products/product-list.html"
    context_object_name = "product_items"
    model = StaticProduct
    paginate_by = 12

    def get_queryset(self):
        category_slug = self.kwargs.get("category_slug")
        if category_slug not in CategoryChoices.values:
            raise Http404("Kategori bulunamadı")
        return StaticProduct.objects.filter(is_active=True, category_slug=category_slug).order_by("-created_at")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        category_slug = self.kwargs.get("category_slug")
        context["category_slug"] = category_slug
        context["category_label"] = CategoryChoices(category_slug).label
        context["objects_count"] = context["paginator"].count if context.get("paginator") else 0
        context["page_obj"] = context.get("page_obj")  # template expects page_obj
        return context
