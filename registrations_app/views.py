from django.conf import settings
from django.shortcuts import render

from registrations import find_registration_by_id
from storage import load_events, load_registrations

EVENTS_FILE = str(settings.BASE_DIR / "data" / "events.json")
REGISTRATIONS_FILE = str(settings.BASE_DIR / "data" / "registrations.json")


def registration_list(request):
    events_map = load_events(EVENTS_FILE)
    registrations_list = load_registrations(
        REGISTRATIONS_FILE,
        events_map,
    )
    registrations_list = sorted(
        registrations_list,
        key=lambda reg: reg.event.date,
    )

    context = {
        "registrations": registrations_list,
    }

    return render(
        request,
        "registrations_app/registration_list.html",
        context,
    )


def registration_detail(request, registration_id):
    events_map = load_events(EVENTS_FILE)
    registrations_list = load_registrations(
        REGISTRATIONS_FILE,
        events_map,
    )
    registration = find_registration_by_id(
        registrations_list,
        registration_id,
    )

    context = {
        "registration": registration,
    }

    return render(
        request,
        "registrations_app/registration_detail.html",
        context,
        status=404 if registration is None else 200,
    )
