from django.contrib.auth.mixins import LoginRequiredMixin
from django.db import transaction
from django.shortcuts import redirect
from django.views.generic import CreateView, DetailView, ListView, UpdateView, View
from django.views.generic.detail import SingleObjectMixin

from homepage.mixins import DataMixin

from .forms import FilterForm, RegistrationForm
from .models import Registration


class RegistrationList(LoginRequiredMixin, DataMixin, ListView):
    title = "Регистрации"
    context_object_name = "registrations"
    template_name = "registrations_app/registration_list.html"

    def get_queryset(self):
        self.filters = FilterForm(self.request.GET)
        return self.filters.apply(
            Registration.objects.related().for_user(self.request.user)
        )

    def get_context_data(self, **kwargs):
        return super().get_context_data(filter_form=self.filters, **kwargs)


class RegistrationDetail(LoginRequiredMixin, DataMixin, DetailView):
    title = "Карточка регистрации"
    pk_url_kwarg = "registration_id"

    def get_queryset(self):
        return Registration.objects.related().for_user(self.request.user)


class ActiveOwnerMixin(LoginRequiredMixin):
    pk_url_kwarg = "registration_id"

    def get_queryset(self):
        return Registration.objects.active().for_user(self.request.user)


class RegistrationEditor(ActiveOwnerMixin, DataMixin):
    form_class = RegistrationForm
    template_name = "form.html"

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        if self.object is None:
            kwargs["instance"] = Registration(owner=self.request.user)
        return kwargs

    @transaction.atomic
    def post(self, *args, **kwargs):
        return super().post(*args, **kwargs)


class RegistrationCreate(RegistrationEditor, CreateView):
    title = "Новая регистрация"


class RegistrationUpdate(RegistrationEditor, UpdateView):
    title = "Редактирование регистрации"


class Cancel(ActiveOwnerMixin, SingleObjectMixin, View):
    @transaction.atomic
    def post(self, request, **kwargs):
        item = self.get_object()
        item.status = Registration.Status.CANCELLED
        item.save(update_fields=["status"])
        return redirect(item)
