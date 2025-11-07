from django import template

from career.models import CareersPageSeo

register = template.Library()


@register.simple_tag
def get_careers_seo_obj():
    return CareersPageSeo.objects.first()
