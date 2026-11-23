from django.test import SimpleTestCase
from django.urls import reverse


class HealthViewTests(SimpleTestCase):

    def test_health_ok(self):
        response = self.client.get(reverse("bts:health"))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"status": "ok", "app": "bts"})

    def test_health_url(self):
        self.assertEqual(reverse("bts:health"), "/api/bts/health/")
