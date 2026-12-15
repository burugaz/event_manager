from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator
from .models import Registration


def registration_list(request):
    data = Registration.objects.related()
    if request.GET.get("status"):
        data = data.filter(status=request.GET["status"])
    if request.GET.get("q"):
        data = data.filter(event__title__icontains=request.GET["q"])
    if request.GET.get("sort") == "desc":
        data = data.order_by("-event__date", "pk")
    page = Paginator(data, 3).get_page(request.GET.get("page"))
    return render(
        request,
        "registrations_app/registration_list.html",
        dict(registrations=page, page_obj=page),
    )


def registration_detail(request, registration_id):
    item = get_object_or_404(Registration.objects.related(), pk=registration_id)
    return render(
        request, "registrations_app/registration_detail.html", dict(registration=item)
    )
