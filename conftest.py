from datetime import timedelta

import pytest
from django.utils.timezone import localdate

from events_app.models import Event
from registrations_app.models import Registration


@pytest.fixture
def owner(db, django_user_model):
    return django_user_model.objects.create_user(
        "anna", email="anna@example.org", password="Quasar-4712"
    )


@pytest.fixture
def other(db, django_user_model):
    return django_user_model.objects.create_user("boris")


@pytest.fixture
def member(client, owner):
    client.force_login(owner)
    return client


@pytest.fixture
def event(db):
    return Event.objects.create(
        title="Django", date=localdate() + timedelta(days=2), capacity=1, slug="django"
    )


@pytest.fixture
def item(owner, event):
    return Registration.objects.create(owner=owner, event=event)


@pytest.fixture
def other_item(other, event):
    another = Event.objects.create(title="SQL", date=event.date + timedelta(days=1), capacity=2)
    return Registration.objects.create(owner=other, event=another, comment="Личная заметка")
