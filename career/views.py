from django.views.generic import CreateView
from django.contrib.messages.views import SuccessMessageMixin
from django.urls import reverse_lazy
from django.contrib import messages
from django.utils.translation import gettext_lazy as _
from career import models, forms


# Create your views here.


class CareersPage(SuccessMessageMixin, CreateView):
    template_name = "page/careers.html"
    model = models.CareerApplication
    form_class = forms.CareerForm
    success_url = reverse_lazy("careers")
    success_message = _(
        "Başvurunuz başarıyla gönderildi! En kısa sürede size dönüş yapacağız."
    )

    def form_valid(self, form):
        form.save()
        return super().form_valid(form)

    def form_invalid(self, form):
        messages.error(
            self.request,
            _(
                "Başvurunuz gönderilirken hata oluştu! Lütfen bilgilerinizi kontrol edin."
            ),
        )
        return super().form_invalid(form)
