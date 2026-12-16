from django import forms
from django.utils.timezone import localdate

from events_app.models import Event

from .models import Registration


class FilterForm(forms.Form):
    event = forms.ModelChoiceField(
        label="Мероприятие",
        queryset=Event.objects.all(),
        required=False,
        empty_label="Все мероприятия",
    )
    date = forms.DateField(
        label="Дата", widget=forms.DateInput(attrs={"type": "date"}), required=False
    )
    status = forms.ChoiceField(
        label="Статус",
        choices=[("", "Все статусы"), *Registration.Status.choices],
        required=False,
    )
    sort = forms.ChoiceField(
        label="Порядок",
        choices=[
            ("event__date", "Сначала ранние"),
            ("-event__date", "Сначала поздние"),
        ],
        required=False,
    )

    def apply(self, items):
        if not self.is_valid():
            return items.none()
        data = self.cleaned_data
        for field, key in [
            ("event", "event"),
            ("event__date", "date"),
            ("status", "status"),
        ]:
            if data[key]:
                items = items.filter(**{field: data[key]})
        return items.order_by(data["sort"] or "event__date", "pk")


class RegistrationForm(forms.ModelForm):
    def __init__(self, *args, participant=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.participant_id = participant.pk if participant is not None else self.instance.owner_id

    class Meta:
        model = Registration
        fields = ("event", "comment")
        widgets = {"comment": forms.Textarea(attrs={"rows": 2, "cols": 36})}

    def clean_event(self):
        event = self.cleaned_data["event"]
        if event.date < localdate():
            raise forms.ValidationError("Мероприятие уже прошло.")
        return event

    def clean(self):
        data = super().clean()
        event = data.get("event")
        if not event:
            return data
        others = event.registrations.exclude(pk=self.instance.pk).exclude(status="cancelled")
        if others.filter(owner_id=self.participant_id).exists():
            raise forms.ValidationError("Вы уже записаны.")
        if others.count() >= event.capacity:
            raise forms.ValidationError("Свободных мест нет.")
        return data
