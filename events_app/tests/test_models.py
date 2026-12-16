from events_app.models import Event
from registrations_app.models import Registration


def test_places(item):
    assert str(item) == f"{item.owner} — {item.event}"
    assert item.event.registrations.get() == item
    assert Registration.objects.active().for_user(item.owner).get() == item
    assert not Event.objects.available(item.event.date).exists()
    item.status = "cancelled"
    item.save()
    assert Event.objects.available(item.event.date).get().free == 1


def test_slug(client, event):
    assert event.get_absolute_url() == "/events/by/django/"
    assert client.get(event.get_absolute_url()).context["event"] == event


def test_public_stats(client, item):
    response = client.get("/events/stats/")
    assert response.context["events"][0].taken == 1
    assert item.owner.username not in client.get(f"/events/{item.event_id}/").content.decode()


def test_invalid_date(client, event):
    response = client.get("/events/?date=2026-02-31")
    assert response.status_code == 400


def test_event_fields(item):
    obj = Event.objects.get(pk=item.event_id)
    assert obj.capacity == 1 and obj.title == "Django"
    assert str(obj) == f"Django · {obj.date:%d.%m.%Y}"
    assert item.event == obj
