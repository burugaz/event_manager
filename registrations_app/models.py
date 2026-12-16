from django.conf import settings
from django.db import models
from django.urls import reverse


class RegistrationQuerySet(models.QuerySet):
    def active(self):
        return self.filter(status="active")

    def cancelled(self):
        return self.filter(status="cancelled")

    def completed(self):
        return self.filter(status="completed")

    def for_date(self, day):
        return self.filter(event__date=day)

    def for_user(self, user):
        return self.filter(owner=user)

    def related(self):
        return self.select_related("owner", "event")


class Registration(models.Model):
    comment = models.CharField("Комментарий", max_length=240, blank=True)

    class Status(models.TextChoices):
        ACTIVE = "active", "Активна"
        CANCELLED = "cancelled", "Отменена"
        COMPLETED = "completed", "Завершена"

    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="registrations",
        verbose_name="Сотрудник",
    )
    event = models.ForeignKey(
        "events_app.Event",
        on_delete=models.PROTECT,
        related_name="registrations",
        verbose_name="Мероприятие",
    )
    status = models.CharField(
        "Статус", max_length=12, choices=Status.choices, default=Status.ACTIVE
    )
    objects = RegistrationQuerySet.as_manager()

    class Meta:
        permissions = [
            ("cancel_any_registration", "Может отменять любые регистрации"),
        ]
        ordering = ("event__date", "pk")
        constraints = [
            models.UniqueConstraint(
                fields=("event", "owner"),
                condition=~models.Q(status="cancelled"),
                name="one_place",
            )
        ]

    @property
    def employee_name(self):
        return str(self.owner)

    def __str__(self):
        return f"{self.owner} — {self.event}"

    def get_absolute_url(self):
        return reverse("registrations:detail", args=[self.pk])
