from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import CreateView, UpdateView

from .forms import ProfileForm, SignupForm


class Signup(CreateView):
    form_class = SignupForm
    template_name = "form.html"
    success_url = reverse_lazy("registered")
    extra_context = {"title": "Регистрация пользователя", "action": "Создать аккаунт"}


class Profile(LoginRequiredMixin, UpdateView):
    form_class = ProfileForm
    template_name = "profile.html"
    success_url = reverse_lazy("profile", query={"saved": 1})

    def get_object(self, queryset=None):
        return self.request.user
