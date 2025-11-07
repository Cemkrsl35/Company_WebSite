import django_filters
from page.models import ProductItem
from django.db.models import Q


class ProductItemFilter(django_filters.FilterSet):
    search = django_filters.CharFilter(method="search_filter")

    class Meta:
        model = ProductItem
        fields = ["search"]

    def search_filter(self, queryset, name, value):
        for word in value.split(" "):
            queryset = queryset.filter(
                Q(translations__title__icontains=word)
            ).distinct()
        return queryset
