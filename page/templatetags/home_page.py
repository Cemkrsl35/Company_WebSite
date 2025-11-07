from django import template
from page.models import HomePageSeo, HomeSlider

register = template.Library()


@register.simple_tag
def get_home_obj():
    return HomePageSeo.objects.first()


@register.simple_tag
def get_home_slider():
    return HomeSlider.objects.filter(is_active=True).order_by("order")
