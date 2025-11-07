from django.conf import settings
from django.contrib import messages
from django.core.mail import EmailMultiAlternatives
from django.shortcuts import redirect
from django.template.loader import get_template
from django.urls import reverse
from django.utils.translation import gettext_lazy as _, get_language
from django.views import View
from django.views.generic import ListView
from django.views.generic.detail import SingleObjectMixin
from parler.utils.context import switch_language
from parler.views import TranslatableSlugMixin, ViewUrlMixin

from utils.recaptcha import validate_recaptcha, RecaptchaValidationError


class DetailListView(SingleObjectMixin, ListView):
    detail_object_name = "object"

    def get_detail_queryset(self):
        return self.model.objects.all()

    def get(self, request, *args, **kwargs):
        self.object = self.get_object(queryset=self.get_detail_queryset())
        return super().get(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        queries_without_page = self.request.GET.copy()
        if queries_without_page.get("page"):
            del queries_without_page["page"]
        context["queries"] = queries_without_page
        context[self.detail_object_name] = self.object
        context["objects_count"] = self.get_queryset().count()

        return context


class PaginatedListViewMixin:
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        queries_without_page = self.request.GET.copy()
        if queries_without_page.get("page"):
            del queries_without_page["page"]
        context["queries"] = queries_without_page
        return context


class TranslatableDetailViewMixin(TranslatableSlugMixin, ViewUrlMixin):
    view_url_name = ""
    object = None

    def get_view_url(self):
        with switch_language(self.object, get_language()):
            return reverse(f"{self.view_url_name}", kwargs={"slug": self.object.slug})


class CategoriedListView(ListView):
    paginate_by = 9
    category = None
    category_model = None

    def get_queryset(self):
        queryset = super().get_queryset()
        slug = self.request.GET.get("category")
        if not slug:
            return queryset
        try:
            self.category = self.category_model.objects.active_translations(
                slug=slug
            ).get()
            return queryset.filter(category=self.category)
        except self.category_model.DoesNotExist:
            return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        queries_without_page = self.request.GET.copy()
        if queries_without_page.get("page"):
            del queries_without_page["page"]
        context["queries"] = queries_without_page
        context["category"] = self.category
        return context


class FilteredListViewMixin:
    filter_class = None

    def get_filter_params(self):
        return self.request.GET

    def get_queryset(self):
        queryset = super().get_queryset()
        if self.filter_class:
            params = self.get_filter_params()
            filter_model = self.filter_class(params, queryset=queryset)
            return filter_model.qs
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        params = self.get_filter_params()
        context["filter_form"] = self.filter_class(
            params, queryset=self.model.objects.all()
        ).form
        return context


class HandleEmailFormView(View):
    sender = settings.DEFAULT_FROM_EMAIL
    receivers = settings.CONTACT_FORM_RECEIVER
    email_template_name = None
    subject = ""
    form_identifier = ""

    def get_email_context(self, request):
        raise NotImplementedError()

    def get_email_template(self):
        if not self.email_template_name:
            raise NotImplementedError("Template name is not configured!")
        return get_template(self.email_template_name)

    def send_email(self, request):
        context = self.get_email_context(request)
        subject = self.subject.format(**context)
        template = self.get_email_template()
        content = template.render(context)

        msg = EmailMultiAlternatives(subject, content, self.sender, self.receivers)
        msg.attach_alternative(content, "text/html")
        msg.send()

    def post(self, request):
        try:
            validate_recaptcha(request.POST)
            self.send_email(request)
        except RecaptchaValidationError as e:
            messages.error(request, str(e))
        except Exception as e:
            print(e)
            messages.error(request, _("Mesajınız gönderilirken hata oluştu!"))
        else:
            messages.success(
                request,
                _(
                    "Mesajınız başarıyla gönderildi! Size en kısa sürede geri dönüş yapacağız"
                ),
            )
        return redirect(
            "{}#{}".format(request.META["HTTP_REFERER"], self.form_identifier)
        )
