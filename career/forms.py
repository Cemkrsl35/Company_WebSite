from django import forms
from career.models import CareerApplication
from django.utils.translation import gettext_lazy as _


class CareerForm(forms.ModelForm):
    class Meta:
        model = CareerApplication
        fields = (
            "first_name",
            "last_name",
            "email",
            "phone",
            "position",
            "message",
            "resume",
        )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field in self.fields.keys():
            self.fields[field].widget.attrs.update({"class": "form-control"})
