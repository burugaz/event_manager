from django.contrib.auth import get_user_model
from django.contrib.auth.models import Permission
from django.core.management.base import BaseCommand, CommandError

from registrations_app.permissions import MANAGE_REGISTRATIONS


class Command(BaseCommand):
    help = "Проверка, выдача или отзыв личного разрешения на отмену регистраций"

    def add_arguments(self, parser):
        parser.add_argument("username")
        parser.add_argument("action", choices=["grant", "revoke", "check"])

    def handle(self, username, action, **options):
        users = get_user_model().objects
        try:
            user = users.get(username=username)
        except users.model.DoesNotExist as exc:
            raise CommandError("Пользователь не найден") from exc
        app, code = MANAGE_REGISTRATIONS.split(".")
        permission = Permission.objects.get(
            content_type__app_label=app,
            content_type__model="registration",
            codename=code,
        )
        if action == "grant":
            user.user_permissions.add(permission)
        elif action == "revoke":
            user.user_permissions.remove(permission)
        personal = user.user_permissions.filter(pk=permission.pk).exists()
        allowed = user.has_perm(MANAGE_REGISTRATIONS)
        self.stdout.write(f"{username} · личное право: {personal} · доступ: {allowed}")
