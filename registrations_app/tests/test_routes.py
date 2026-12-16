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
    assert response.status_code == 200
    assert response.context["registration"] == item
    assert item.event.title in response.content.decode()
    assert member.get("/registrations/999/").status_code == 404


def test_pagination(member, item):
    for i in range(3):
        event = Event.objects.create(title=str(i), date=item.event.date, capacity=2)
        Registration.objects.create(event=event, owner=item.owner)
    response = member.get("/registrations/?status=active&page=2")
    assert len(response.context["registrations"]) == 1
    assert response.context["active_count"] == 4
    assert "status=active" in response.content.decode()


def test_edit_comment(member, item):
    url = reverse("registrations:edit", args=[item.pk])
    assert member.post(url, {"event": item.event_id, "comment": "Тема"}).status_code == 302
    item.refresh_from_db()
    assert item.comment == "Тема"


@pytest.mark.parametrize(
    "name,path", [("detail", "/registrations/7/"), ("edit", "/registrations/7/edit/")]
)
def test_url(name, path):
    assert reverse("registrations:list") == "/registrations/"
    assert reverse("registrations:" + name, args=[7]) == path


def test_transfer(member, item, other_item):
    total = Registration.objects.count()
    owner_id = item.owner_id
    url = reverse("registrations:edit", args=[item.pk])
    response = member.post(url, {"event": other_item.event_id, "owner": other_item.owner_id})
    assert response.status_code == 302
    item.refresh_from_db()
    assert item.event == other_item.event and item.owner_id == owner_id
    assert Registration.objects.count() == total


def test_duplicate_on_create(member, item):
    create = reverse("registrations:create")
    item.event.capacity = 2
    item.event.save()
    response = member.post(create, {"event": item.event_id})
    assert "уже записаны" in str(response.context["form"].errors)
    assert Registration.objects.count() == 1


def test_filter_and_sort(member, item, other_item):
    new = Registration.objects.create(owner=item.owner, event=other_item.event)
    url = reverse("registrations:list")
    result = member.get(url, {"sort": "-event__date"})
    assert list(result.context["registrations"]) == [new, item]
    day = new.event.date.isoformat()
    result = member.get(url, {"date": day, "event": new.event_id})
    assert list(result.context["registrations"]) == [new]
    assert result.context["active_count"] == 1
    assert member.get(url, {"page": 99}).status_code == 404
