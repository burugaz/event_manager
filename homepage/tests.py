from django.test import TestCase
from django.urls import reverse


class NavigationTests(TestCase):
    def test_home(self):
        response = self.client.get(reverse("homepage:index"))
        self.assertTemplateUsed(response, "base.html")
        self.assertContains(response, reverse("events:list"))

    def test_pages(self):
        from django.utils.timezone import localdate
        from users.models import User
        from events_app.models import Event
        from registrations_app.models import Registration

        user = User.objects.create_user("tester")
        self.client.force_login(user)
        event = Event.objects.create(title="Тест", date=localdate(), capacity=1)
        Registration.objects.create(owner=user, event=event)
        for section in ("events", "registrations"):
            self.assertEqual(
                self.client.get(reverse(section + ":list")).status_code, 200
            )
            for key, status in [(1, 200), (999, 404)]:
                url = reverse(section + ":detail", args=[key])
                self.assertEqual(self.client.get(url).status_code, status)
