from django.contrib.sitemaps import Sitemap
from django.shortcuts import reverse

from utils.sitemaps import ModelSitemap


class PageStaticViewSitemap(Sitemap):
    i18n = True
    changefreq = "daily"
    priority = 1.0

    def items(self):
        return [
            "home",
        ]

    def location(self, item):
        return reverse(item)
