from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from db.database import ROOT, rows
from events_app.models import Event
from registrations_app.models import Registration
from users.models import User


class Command(BaseCommand):
    help = "Переносит базу ПР7 в пустую базу ORM"

    @transaction.atomic
    def handle(self, **options):
        if not (ROOT / "data/events.sqlite").exists():
            raise CommandError("Сначала python -m db.import_json")
        if Event.objects.exists() or Registration.objects.exists():
            raise CommandError("Каталог уже заполнен")
        people = {}
        for p in rows("SELECT * FROM employees"):
            people[p["id"]] = User.objects.create_user(
                username=f"legacy_{p['id']}", display_name=p["name"], is_active=False
            )
        for e in rows("SELECT * FROM events"):
            Event.objects.create(slug=f"event-{e['id']}", **dict(e))
        for r in rows("SELECT * FROM registrations"):
            Registration.objects.create(
                pk=r["id"],
                event_id=r["event_id"],
                owner=people[r["employee_id"]],
                status="cancelled" if r["is_cancelled"] else "active",
            )
        self.stdout.write(
            f"{len(people)} сотрудников, {Event.objects.count()} мероприятий, "
            f"{Registration.objects.count()} регистраций"
        )
