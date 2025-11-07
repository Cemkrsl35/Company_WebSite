from django import template

from page.models import CatalogsPageSeo, Catalog

register = template.Library()


@register.simple_tag
def get_catalogs_seo_obj():
    return CatalogsPageSeo.objects.first()


@register.simple_tag
def get_catalogs(limit=None):
    query = Catalog.objects.filter(is_active=True)
    if limit:
        return query[:limit]
    return query
