from datetime import timedelta

from registrations_app.forms import RegistrationForm
from registrations_app.models import Registration


def form(user, event, instance=None):
    return RegistrationForm({"event": event.pk}, instance=instance or Registration(owner=user))


def test_past(owner, event):
    event.date -= timedelta(days=3)
    event.save()
    assert "event" in form(owner, event).errors


def test_full_and_cancel(item, other):
    assert not form(other, item.event).is_valid()
    item.status = "cancelled"
    item.save()
    assert form(other, item.event).is_valid()


def test_edit(item):
    assert form(item.owner, item.event, item).is_valid()


def test_duplicate(item):
    assert "уже записаны" in str(form(item.owner, item.event).errors)


def test_empty(owner):
    assert "event" in RegistrationForm({}, instance=Registration(owner=owner)).errors
