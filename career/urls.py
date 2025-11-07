from django.urls import path
from django.utils.translation import gettext_lazy as _

from career import views

urlpatterns = [
    path(_("kariyer/"), views.CareersPage.as_view(), name="careers"),
]
