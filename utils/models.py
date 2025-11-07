from ckeditor.fields import RichTextField
from django.db import models
from django.utils.translation import gettext_lazy as _


class TimestampStarterModel(models.Model):
    created_date = models.DateTimeField(auto_now_add=True)
    modified_date = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class AboutBannerStarterModel(models.Model):
    translations = dict(
        banner_title=models.CharField(
            max_length=200, blank=True, null=True, verbose_name=_("Banner Başlığı")
        ),
        banner_name=models.CharField(
            max_length=200, verbose_name=_("Banner Adı"), blank=True, null=True
        ),
    )

    class Meta:
        abstract = True


class BannerStarterModel(models.Model):
    translations = dict(
        banner_title=models.CharField(
            max_length=200,
            blank=True,
            null=True,
            verbose_name=_("Banner Başlığı"),
        ),
        banner_name=models.CharField(
            max_length=200,
            verbose_name=_("Banner Adı"),
            default="FINE FOOD",
        ),
        banner_description=RichTextField(
            verbose_name=_("Banner Açıklaması"),
            blank=True,
            null=True,
        ),
    )
    banner_image = models.ImageField(
        _("Banner Görseli"), upload_to="banners", blank=True, null=True
    )

    class Meta:
        abstract = True
