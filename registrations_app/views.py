from django.contrib.auth.decorators import login_required
from django.shortcuts import render, get_object_or_404, redirect
from django.core.paginator import Paginator
from django.db import transaction
from django.views.decorators.http import require_POST
from .models import Registration
from .forms import FilterForm, RegistrationForm


def registration_list(request):
    form = FilterForm(request.GET)
    page = Paginator(form.apply(Registration.objects.related()), 3).get_page(
        request.GET.get("page")
    )
    return render(
        request,
        "registrations_app/registration_list.html",
        dict(registrations=page, page_obj=page, filter_form=form),
    )


def registration_detail(request, registration_id):
    item = get_object_or_404(Registration.objects.related(), pk=registration_id)
    return render(
        request, "registrations_app/registration_detail.html", dict(registration=item)
    )


@login_required
@transaction.atomic
def edit(request, registration_id=None):
    item = (
        get_object_or_404(
            Registration.objects.active(), pk=registration_id, owner=request.user
        )
        if registration_id
        else Registration(owner=request.user)
    )
    form = RegistrationForm(
        request.POST if request.method == "POST" else None, instance=item
    )
    if request.method == "POST" and form.is_valid():
        return redirect(form.save())
    return render(
        request,
        "form.html",
        dict(
            form=form,
            title="Редактирование регистрации"
            if registration_id
            else "Новая регистрация",
        ),
    )


@login_required
@require_POST
def cancel(request, registration_id):
    item = get_object_or_404(
        Registration.objects.active(), pk=registration_id, owner=request.user
    )
    item.status = Registration.Status.CANCELLED
    item.save(update_fields=["status"])
    return redirect(item)
