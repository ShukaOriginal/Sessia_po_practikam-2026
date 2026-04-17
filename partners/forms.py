from django import forms

from partners.models import Partner


class PartnerForm(forms.ModelForm):
    class Meta:
        model = Partner
        fields = (
            "partner_name",
            "partner_type",
            "rating",
            "legal_address",
            "director",
            "telephone_number",
            "email",
            "inn",
        )
        widgets = {
            "partner_name": forms.TextInput(attrs={"placeholder": "Например, ООО Мастер"}),
            "partner_type": forms.Select(
                choices=(
                    ("", "Выберите тип партнёра"),
                    ("Розничный магазин", "Розничный магазин"),
                    ("Оптовый партнёр", "Оптовый партнёр"),
                    ("Интернет-магазин", "Интернет-магазин"),
                    ("Корпоративный клиент", "Корпоративный клиент"),
                )
            ),
            "rating": forms.NumberInput(attrs={"min": 0}),
            "legal_address": forms.TextInput(attrs={"placeholder": "Юридический адрес"}),
            "director": forms.TextInput(attrs={"placeholder": "ФИО директора"}),
            "telephone_number": forms.TextInput(attrs={"placeholder": "+7 (999) 000-00-00"}),
            "email": forms.EmailInput(attrs={"placeholder": "company@example.ru"}),
            "inn": forms.NumberInput(attrs={"min": 0}),
        }

    def clean_rating(self):
        rating = self.cleaned_data["rating"]
        if rating < 0:
            raise forms.ValidationError("Рейтинг не может быть отрицательным.")
        return rating
