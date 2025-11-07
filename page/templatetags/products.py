from django import template

from page.models import (
    ProductCategoryPageSeo,
    ProductCategory,
    get_productitem_queryset,
    ProductListPageSeo,
)

register = template.Library()


@register.simple_tag
def get_product_categories_seo_obj():
    return ProductCategoryPageSeo.objects.first()


@register.simple_tag
def get_products_seo_obj():
    return ProductListPageSeo.objects.first()


@register.simple_tag
def get_product_categories(limit=None, in_navbar=False, in_home=False):
    query = ProductCategory.objects.filter(is_active=True)
    if in_navbar:
        query = query.filter(in_navbar=True)
    if in_home:
        query = query.filter(in_home=True)
    if limit:
        return query[:limit]
    return query


@register.simple_tag
def get_products(category=None, exclude=None, limit=None):
    query = get_productitem_queryset()
    if category:
        query = query.filter(category=category)
    if exclude:
        query = query.exclude(id=exclude)
    if limit:
        return query[:limit]
    return query
