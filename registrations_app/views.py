from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.db import transaction
from django.shortcuts import redirect
from django.views.generic import CreateView, DetailView, ListView, UpdateView, View
from django.views.generic.detail import SingleObjectMixin

from homepage.mixins import DataMixin

from .forms import FilterForm, RegistrationForm
from .models import Registration
from .permissions import MANAGE_REGISTRATIONS


class RegistrationList(LoginRequiredMixin, DataMixin, ListView):
    title_page = "Регистрации"
    allow_empty = True
    extra_context = {"list_heading": "Регистрации"}
    context_object_name = "registrations"
    template_name = "registrations_app/registration_list.html"

    def get_queryset(self):
        self.filters = FilterForm(self.request.GET)
        return self.filters.apply(Registration.objects.related().for_user(self.request.user))

    def get_context_data(self, **kwargs):
        return super().get_context_data(
            filter_form=self.filters,
            active_count=self.object_list.active().count(),
            **kwargs,
        )


class RegistrationDetail(LoginRequiredMixin, DataMixin, DetailView):
    title_page = "Карточка регистрации"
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
            kwargs["participant"] = self.request.user
        return kwargs

    @transaction.atomic
    def post(self, *args, **kwargs):
        return super().post(*args, **kwargs)


class RegistrationCreate(RegistrationEditor, CreateView):
    title_page = "Новая регистрация"
    model = Registration

    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)


class RegistrationUpdate(RegistrationEditor, UpdateView):
    title_page = "Редактирование регистрации"


class Cancel(ActiveOwnerMixin, SingleObjectMixin, View):
    @transaction.atomic
    def post(self, request, **kwargs):
        item = self.get_object()
        item.status = Registration.Status.CANCELLED
        item.save(update_fields=["status"])
        return redirect(item)


class ManagerAccess(LoginRequiredMixin, PermissionRequiredMixin):
    permission_required = MANAGE_REGISTRATIONS

    def get_queryset(self):
        return Registration.objects.active().select_related("event")


class ManagerList(ManagerAccess, DataMixin, ListView):
    title_page = "Управление регистрациями"
    template_name = "registrations_app/manage.html"
    context_object_name = "registrations"
    paginate_by = 10


class ManagerCancel(ManagerAccess, SingleObjectMixin, View):
    @transaction.atomic
    def post(self, request, **kwargs):
        item = self.get_object()
        item.status = Registration.Status.CANCELLED
        item.save(update_fields=["status"])
        return redirect("registrations:manage")
