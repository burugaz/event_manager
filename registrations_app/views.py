from django.shortcuts import render
from db.database import rows

QUERY = """SELECT r.*, p.name AS employee_name,e.title,e.date
 FROM registrations r JOIN employees p ON r.employee_id=p.id
 JOIN events e ON r.event_id=e.id"""


def registrations(key=None):
    records = (
        rows(QUERY + " ORDER BY e.date")
        if key is None
        else rows(QUERY + " WHERE r.id=?", key)
    )
    return [
        dict(r, event=dict(id=r["event_id"], title=r["title"], date=r["date"]))
        for r in records
    ]


def registration_list(request):
    return render(
        request,
        "registrations_app/registration_list.html",
        dict(registrations=registrations()),
    )


def registration_detail(request, registration_id):
    data = registrations(registration_id)
    return render(
        request,
        "registrations_app/registration_detail.html",
        dict(registration=data[0] if data else None),
        status=200 if data else 404,
    )
