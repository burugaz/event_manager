import pytest
from django.urls import reverse

from registrations_app.models import Registration


@pytest.mark.parametrize(
    "action,method",
    [("detail", "get"), ("edit", "get"), ("edit", "post"), ("cancel", "post")],
)
def test_foreign(client, other, item, action, method):
    client.force_login(other)
    url = reverse("registrations:" + action, args=[item.pk])
    before = (item.owner_id, item.event_id, item.comment)
    response = getattr(client, method)(url, {"event": item.event_id, "comment": "Подмена"})
    assert response.status_code == 404
    item.refresh_from_db()
    assert item.status == "active"
    assert (item.owner_id, item.event_id, item.comment) == before


def test_private_list(client, other, item):
    client.force_login(other)
    response = client.get(reverse("registrations:list"))
    assert not response.context["registrations"]
    assert item.owner.username not in response.content.decode()


def test_owner_on_server(member, other, event, owner):
    response = member.post(
        reverse("registrations:create"),
        {"event": event.pk, "owner": other.pk, "status": "cancelled"},
    )
    assert response.status_code == 302
    assert Registration.objects.active().get().owner == owner


def test_cancel(member, item):
    url = reverse("registrations:cancel", args=[item.pk])
    assert member.get(url).status_code == 405
    item.refresh_from_db()
    assert item.status == "active"
    assert member.post(url).status_code == 302
    item.refresh_from_db()
    assert item.status == "cancelled"
    assert member.get(reverse("registrations:edit", args=[item.pk])).status_code == 404


@pytest.mark.parametrize("status", ["cancelled", "completed"])
def test_cancel_inactive(member, item, status):
    item.status = status
    item.save()
    response = member.post(reverse("registrations:cancel", args=[item.pk]))
    assert response.status_code == 404
    item.refresh_from_db()
    assert item.status == status


def test_personal_list(member, item, other_item):
    response = member.get(reverse("registrations:list"))
    assert response.status_code == 200
    assert list(response.context["registrations"]) == [item]
    assert response.context["active_count"] == 1
    assert member.get(item.get_absolute_url()).status_code == 200
    assert member.get(other_item.get_absolute_url()).status_code == 404


def test_second_account(client, other, other_item, item):
    client.force_login(other)
    response = client.get(reverse("registrations:list"))
    assert list(response.context["registrations"]) == [other_item]
