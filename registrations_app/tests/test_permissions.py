from django.contrib.auth.models import Group
from django.core.management import call_command
from django.urls import reverse


def test_manager_role(member, owner, other_item):
    call_command("setup_groups")
    group = Group.objects.get(name="Организаторы")
    manage = reverse("registrations:manage")
    cancel = reverse("registrations:manage_cancel", args=[other_item.pk])
    assert member.get(manage).status_code == 403
    assert member.post(cancel).status_code == 403
    owner.groups.add(group)
    page = member.get(manage)
    assert page.status_code == 200 and page.context["is_manager"]
    assert other_item.comment not in page.content.decode()
    assert member.get(other_item.get_absolute_url()).status_code == 404
    assert member.get(cancel).status_code == 405
    owner.groups.remove(group)
    assert member.post(cancel).status_code == 403
    other_item.refresh_from_db()
    assert other_item.status == "active"
    owner.groups.add(group)
    assert member.post(cancel).status_code == 302
    other_item.refresh_from_db()
    assert other_item.status == "cancelled"
    assert member.post(cancel).status_code == 404


def test_individual_permission(member, owner):
    url = reverse("registrations:manage")
    for action, code in [("grant", 200), ("revoke", 403)]:
        call_command("manager_permission", owner.username, action)
        assert member.get(url).status_code == code
        assert member.get("/").context["is_manager"] == (code == 200)
