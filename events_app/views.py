from django.shortcuts import render
from db.database import rows
from datetime import date


def event_list(request):
    day = request.GET.get("date")
    events = (
        rows("SELECT * FROM occupancy WHERE date=? AND free>0 ORDER BY title", day)
        if day
        else rows("SELECT * FROM occupancy ORDER BY date")
    )
    return render(request, "events_app/event_list.html", {"events": events})


def stats(request):
    return render(
        request,
        "stats.html",
        {"events": rows("SELECT * FROM occupancy ORDER BY taken DESC")},
    )


def event_detail(request, event_id):
    found = rows("SELECT * FROM occupancy WHERE id=?", event_id)
    if not found:
        return render(request, "404.html", status=404)
    e = found[0]
    people = rows(
        "SELECT name AS employee_name FROM employees JOIN registrations ON employees.id=employee_id WHERE event_id=? AND is_cancelled=0",
        event_id,
    )
    return render(
        request,
        "events_app/event_detail.html",
        dict(
            event=e,
            registered_count=e["taken"],
            free_seats=e["free"],
            fill_percent=round(100 * e["taken"] / e["capacity"], 1),
            status_text="Открыта"
            if e["free"] and e["date"] >= date.today()
            else "Закрыта",
            event_registrations=people,
        ),
    )
