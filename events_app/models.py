from django.db import models
from django.db.models import Count, Q, F
from django.core.validators import MinValueValidator


class EventQuerySet(models.QuerySet):
    def occupancy(self):
        return self.annotate(
            taken=Count("registrations", filter=~Q(registrations__status="cancelled"))
        ).annotate(free=F("capacity") - F("taken"))

    def available(self, day):
        return self.occupancy().filter(date=day, free__gt=0)


class Event(models.Model):
    title = models.CharField("Название", max_length=180)
    date = models.DateField("Дата")
    capacity = models.PositiveIntegerField(
        "Вместимость", validators=[MinValueValidator(1)]
    )
    objects = EventQuerySet.as_manager()

    class Meta:
        ordering = ("date", "pk")
        constraints = [
            models.CheckConstraint(
                condition=Q(capacity__gt=0), name="positive_capacity"
            )
        ]

    def __str__(self):
        return f"{self.title} · {self.date:%d.%m.%Y}"
