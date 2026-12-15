from django.test import SimpleTestCase
from django.urls import reverse


class NavigationTests(SimpleTestCase):
    def test_home(self):
        response = self.client.get(reverse("homepage:index"))
        self.assertTemplateUsed(response, "base.html")
        self.assertContains(response, reverse("events:list"))

    def test_pages(self):
        for section in ("events", "registrations"):
            self.assertEqual(self.client.get(reverse(section + ":list")).status_code, 200)
            for key, status in [(1, 200), (999, 404)]:
                url = reverse(section + ":detail", args=[key])
                self.assertEqual(self.client.get(url).status_code, status)
