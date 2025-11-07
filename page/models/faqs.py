from django.db import models
from ckeditor.fields import RichTextField
from django.utils.translation import ugettext_lazy as _
from django.utils.translation import ugettext as _tr
from parler.models import TranslatableModel, TranslatedFields
from page.models import seo_translations, SEOStarterModel
from utils.models import BannerStarterModel


faqs_fields = dict(
    faq_title=models.CharField(_("FAQ Title"), max_length=250, blank=True, null=True),
    faq_description=models.TextField(_("FAQ Description"), blank=True, null=True),
)


class FAQPageSeo(SEOStarterModel, BannerStarterModel, TranslatableModel):
    translations = TranslatedFields(
        **BannerStarterModel.translations,
        **seo_translations,
        **faqs_fields,
    )

    class Meta:
        verbose_name = _("FAQ Page SEO")
        verbose_name_plural = _("FAQ Page SEO")

    def __str__(self):
        return _tr("FAQ Page SEO")


class FAQ(TranslatableModel):
    translations = TranslatedFields(
        question=models.CharField(max_length=250, verbose_name=_("Question")),
        answer=RichTextField(verbose_name=_("Answer")),
    )
    about = models.ForeignKey(
        "page.AboutPageSeo",
        on_delete=models.CASCADE,
        blank=True,
        null=True,
        verbose_name=_("About Page"),
    )
    why_us = models.ForeignKey(
        "page.WhyUsPageSeo",
        on_delete=models.CASCADE,
        blank=True,
        null=True,
        verbose_name=_("Why Us Page"),
    )
    faq_page = models.ForeignKey(
        FAQPageSeo,
        on_delete=models.CASCADE,
        blank=True,
        null=True,
        verbose_name=_("FAQ Page"),
    )
    consultation = models.ForeignKey(
        "page.ConsultationPageSeo",
        on_delete=models.CASCADE,
        blank=True,
        null=True,
        verbose_name=_("Consultation Page"),
    )
    property_list = models.ForeignKey(
        "page.PropertyListPageSeo",
        on_delete=models.CASCADE,
        blank=True,
        null=True,
        verbose_name=_("Property List Page"),
    )
    buy_page = models.ForeignKey(
        "page.BuyPageSeo",
        on_delete=models.CASCADE,
        blank=True,
        null=True,
        verbose_name=_("Buy Page"),
    )
    rent_page = models.ForeignKey(
        "page.RentPageSeo",
        on_delete=models.CASCADE,
        blank=True,
        null=True,
        verbose_name=_("Rent Page"),
    )
    design_list = models.ForeignKey(
        "page.DesignListPageSeo",
        on_delete=models.CASCADE,
        blank=True,
        null=True,
        verbose_name=_("Design List Page"),
    )

    class Meta:
        verbose_name = _("Frequently Asked Question")
        verbose_name_plural = _("Frequently Asked Questions")

    def __str__(self):
        return self.question
