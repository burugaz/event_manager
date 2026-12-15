import pytest
from django.urls import reverse

from events_app.models import Event
from registrations_app.models import Registration


@pytest.mark.parametrize(
    "path",
    [
        "/registrations/",
        "/registrations/new/",
        "/registrations/1/",
        "/registrations/1/edit/",
        "/accounts/profile/",
    ],
)
def test_guest(client, path):
    assert client.get(path).url == reverse("login") + "?next=" + path


def test_detail(member, item):
    response = member.get(item.get_absolute_url())
    assert response.context["registration"] == item
    assert item.event.title in response.content.decode()
    assert member.get("/registrations/999/").status_code == 404


def test_pagination(member, item):
    for i in range(3):
        event = Event.objects.create(title=str(i), date=item.event.date, capacity=2)
        Registration.objects.create(event=event, owner=item.owner)
    response = member.get("/registrations/?status=active&page=2")
    assert len(response.context["registrations"]) == 1
    assert "status=active" in response.content.decode()


def test_edit_comment(member, item):
    url = reverse("registrations:edit", args=[item.pk])
    assert member.post(url, {"event": item.event_id, "comment": "Тема"}).status_code == 302
    item.refresh_from_db()
    assert item.comment == "Тема"
