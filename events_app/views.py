from django.shortcuts import render, get_object_or_404
from django.utils.timezone import localdate
from django.utils.dateparse import parse_date
from .models import Event


def event_list(request):
    today = localdate()
    try:
        day = parse_date(request.GET.get("date", ""))
    except ValueError:
        day = None
    events = Event.objects.available(day) if day else Event.objects.all()
    return render(
        request, "events_app/event_list.html", {"events": events, "today": today}
    )


def stats(request):
    return render(
        request,
        "stats.html",
        {"events": Event.objects.occupancy().order_by("-taken", "pk")},
    )


def event_detail(request, event_id=None, slug=None):
    e = get_object_or_404(
        Event.objects.occupancy(), **({"slug": slug} if slug else {"pk": event_id})
    )
    return render(
        request,
        "events_app/event_detail.html",
        dict(
            event=e,
            registered_count=e.taken,
            free_seats=e.free,
            fill_percent=round(100 * e.taken / e.capacity, 1),
            status_text="Открыта" if e.free and e.date >= localdate() else "Закрыта",
            event_registrations=e.registrations.active().related(),
        ),
    )
