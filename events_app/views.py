from datetime import date

from django.conf import settings
from django.shortcuts import render

from events import (
    calculate_fill_percent,
    find_event_by_id,
    sort_events_by_date,
)
from registrations import count_registrations_for_event, get_event_status_text
from storage import load_events, load_registrations

EVENTS_FILE = str(settings.BASE_DIR / "data" / "events.json")
REGISTRATIONS_FILE = str(settings.BASE_DIR / "data" / "registrations.json")


def event_list(request):
    events_map = load_events(EVENTS_FILE)
    events_list = sort_events_by_date(list(events_map.values()))

    context = {
        "events": events_list,
    }

    return render(
        request,
        "events_app/event_list.html",
        context,
    )


def event_detail(request, event_id):
    events_map = load_events(EVENTS_FILE)
    event = find_event_by_id(list(events_map.values()), event_id)

    context = {
        "event": event,
    }

    if event is not None:
        registrations_list = load_registrations(
            REGISTRATIONS_FILE,
            events_map,
        )
        registered_count = count_registrations_for_event(
            registrations_list,
            event.id,
        )
        context.update(
            {
                "registered_count": registered_count,
                "free_seats": max(event.capacity - registered_count, 0),
                "fill_percent": calculate_fill_percent(
                    event,
                    registered_count,
                ),
                "status_text": get_event_status_text(
                    event,
                    registrations_list,
                    date.today(),
                ),
                "event_registrations": [
                    reg
                    for reg in registrations_list
                    if reg.event.id == event.id and not reg.is_cancelled
                ],
            }
        )

    return render(
        request,
        "events_app/event_detail.html",
        context,
        status=404 if event is None else 200,
    )
