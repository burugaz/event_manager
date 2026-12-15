from django.contrib.auth.models import Group, Permission
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = "Создать группу редакторов каталога"

    def handle(self, **options):
        group, _ = Group.objects.get_or_create(name="Организаторы")
        perms = Permission.objects.filter(
            content_type__app_label="events_app",
            codename__in=["view_event", "add_event", "change_event"],
        )
        group.permissions.add(*perms)
        self.stdout.write(f"{group}: {group.permissions.count()}")
