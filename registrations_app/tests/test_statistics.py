from django.urls import reverse

from registrations_app.models import Registration


def test_statistics(member, item, other_item, other):
    Registration.objects.create(owner=other, event=item.event, status="cancelled")
    other_item.status = "completed"
    other_item.save()
    response = member.get(reverse("events:stats"))
    assert response.status_code == 200
    totals = {e.pk: (e.taken, e.free) for e in response.context["events"]}
    # Историческая заполняемость учитывает завершённые участия.
    assert totals == {item.event_id: (1, 0), other_item.event_id: (1, 1)}
    assert other_item.comment not in response.content.decode()
