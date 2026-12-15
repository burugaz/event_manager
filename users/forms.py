from django import forms
from django.contrib.auth.forms import UserCreationForm

from .models import User


class EmployeeFields(forms.ModelForm):
    display_name = forms.CharField(label="Имя для отображения", max_length=120)
    email = forms.EmailField(label="Электронная почта")

    def clean_email(self):
        value = self.cleaned_data["email"].lower()
        if (
            User.objects.exclude(pk=self.instance.pk)
            .filter(email__iexact=value)
            .exists()
        ):
            raise forms.ValidationError("Этот адрес уже используется.")
        return value


class SignupForm(EmployeeFields, UserCreationForm):
    class Meta:
        model = User
        fields = ("username", "display_name", "email")


class ProfileForm(EmployeeFields):
    class Meta:
        model = User
        fields = ("display_name", "email")
