from django.utils.translation import gettext_lazy as _
from dynamic_preferences.preferences import Section
from dynamic_preferences.registries import global_preferences_registry
from dynamic_preferences.types import StringPreference

SECTION_NAME = "page"
page = Section(SECTION_NAME)

saved_preferences = global_preferences_registry.manager()


@global_preferences_registry.register
class PhoneNumber(StringPreference):
    section = page
    name = "phone_number"
    default = "+123 456 7890"
    verbose_name = _("Telefon Numarası")


@global_preferences_registry.register
class EmailAddress(StringPreference):
    section = page
    name = "email_address"
    default = ""
    verbose_name = _("Email Adresi")


@global_preferences_registry.register
class Address(StringPreference):
    section = page
    name = "address"
    default = ""
    verbose_name = _("Adres")


@global_preferences_registry.register
class FacebookLink(StringPreference):
    section = page
    name = "facebook_link"
    default = ""
    verbose_name = _("Facebook Linki")


@global_preferences_registry.register
class InstagramLink(StringPreference):
    section = page
    name = "instagram_link"
    default = ""
    verbose_name = _("İnstagram Linki")


@global_preferences_registry.register
class WhatsappLink(StringPreference):
    section = page
    name = "whatsapp_link"
    default = ""
    verbose_name = _("Whatsapp Link")


@global_preferences_registry.register
class LinkedinLink(StringPreference):
    section = page
    name = "linkedin_link"
    default = ""
    verbose_name = _("Linkedin Link")
