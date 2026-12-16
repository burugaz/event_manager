from datetime import timedelta

import pytest

from events_app.models import Event
from registrations_app.models import Registration


@pytest.fixture
def samples(owner, event):
    rows = {}
    for offset, status in enumerate(Registration.Status.values):
        day = event.date + timedelta(days=offset)
        meeting = Event.objects.create(title=status, date=day, capacity=2)
        rows[status] = Registration.objects.create(owner=owner, event=meeting, status=status)
    return rows


@pytest.mark.parametrize("status", ["active", "cancelled", "completed"])
def test_status(samples, status):
    select = getattr(Registration.objects, status)
    assert list(select()) == [samples[status]]


def test_date(samples):
    target = samples["completed"]
    assert list(Registration.objects.for_date(target.event.date)) == [target]
