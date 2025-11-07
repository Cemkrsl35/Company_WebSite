from django import template

from page.models import AboutPageSeo, AboutHistoryPageSeo, FAQPageSeo, FAQ

register = template.Library()


@register.simple_tag
def get_about_seo_obj():
    return AboutPageSeo.objects.first()


@register.simple_tag
def get_about_history_seo_obj():
    return AboutHistoryPageSeo.objects.first()


@register.simple_tag
def get_faq_seo_obj():
    return FAQPageSeo.objects.first()


@register.simple_tag
def get_faqs():
    return FAQ.objects.all()
