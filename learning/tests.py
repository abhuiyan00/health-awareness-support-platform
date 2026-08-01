import os
from unittest.mock import patch

from django.contrib.auth import get_user_model
from django.core.management import call_command
from django.test import Client, TestCase
from django.urls import reverse

from .forms import CheckInForm
from .models import CheckIn, LearningModule, Progress
from .services import prompt_for


class PlatformTestCase(TestCase):
    @classmethod
    def setUpTestData(cls):
        users = get_user_model()
        cls.alice = users.objects.create_user("alice", password="test-only-password")
        cls.bob = users.objects.create_user("bob", password="test-only-password")
        cls.module = LearningModule.objects.create(
            slug="small-steps",
            title="Small steps",
            summary="A bounded action.",
            body="Choose one small action.",
            source_label="Primary source",
            source_url="https://example.org/source",
            order=1,
            is_published=True,
        )

    def test_private_views_require_authentication(self):
        for name in ("dashboard", "library", "check-in-create", "check-in-history"):
            response = self.client.get(reverse(name))
            self.assertEqual(response.status_code, 302)
            self.assertIn(reverse("login"), response.url)

    def test_history_is_scoped_to_current_user_and_escapes_notes(self):
        CheckIn.objects.create(
            user=self.alice, energy=3, focus=3, sleep_quality=3, note="Alice only <script>"
        )
        CheckIn.objects.create(
            user=self.bob, energy=4, focus=4, sleep_quality=4, note="Bob private phrase"
        )
        self.client.force_login(self.alice)
        response = self.client.get(reverse("check-in-history"))
        self.assertContains(response, "Alice only &lt;script&gt;", html=False)
        self.assertNotContains(response, "Bob private phrase")

    def test_check_in_owner_comes_from_session_not_post_body(self):
        self.client.force_login(self.alice)
        response = self.client.post(reverse("check-in-create"), {
            "user": self.bob.pk,
            "energy": 2,
            "focus": 3,
            "sleep_quality": 4,
            "note": "Broad reflection",
        })
        self.assertRedirects(response, reverse("dashboard"))
        self.assertEqual(CheckIn.objects.get().user, self.alice)

    def test_out_of_range_check_in_is_rejected(self):
        form = CheckInForm({"energy": 0, "focus": 6, "sleep_quality": 3, "note": ""})
        self.assertFalse(form.is_valid())
        self.assertIn("energy", form.errors)
        self.assertIn("focus", form.errors)

    def test_unpublished_module_is_not_visible(self):
        hidden = LearningModule.objects.create(
            slug="draft", title="Draft", summary="Hidden", body="Hidden",
            source_label="Source", source_url="https://example.org/hidden", is_published=False,
        )
        self.client.force_login(self.alice)
        self.assertEqual(self.client.get(reverse("module-detail", args=[hidden.slug])).status_code, 404)
        self.assertNotContains(self.client.get(reverse("library")), "Draft")

    def test_completion_is_post_only_idempotent_and_user_scoped(self):
        self.client.force_login(self.alice)
        url = reverse("mark-complete", args=[self.module.slug])
        self.assertEqual(self.client.get(url).status_code, 405)
        self.client.post(url)
        self.client.post(url)
        self.assertEqual(Progress.objects.filter(user=self.alice, module=self.module).count(), 1)
        self.assertFalse(Progress.objects.filter(user=self.bob).exists())

    def test_completion_rejects_missing_csrf_token(self):
        client = Client(enforce_csrf_checks=True)
        client.force_login(self.alice)
        response = client.post(reverse("mark-complete", args=[self.module.slug]))
        self.assertEqual(response.status_code, 403)

    def test_security_and_privacy_headers_ship_on_html(self):
        response = self.client.get(reverse("home"))
        self.assertEqual(response["X-Frame-Options"], "DENY")
        self.assertIn("default-src 'self'", response["Content-Security-Policy"])
        self.assertEqual(response["Permissions-Policy"], "camera=(), microphone=(), geolocation=()")
        self.assertEqual(response["Referrer-Policy"], "same-origin")

    def test_home_states_product_boundaries(self):
        response = self.client.get(reverse("home"))
        self.assertContains(response, "Education, not diagnosis")
        self.assertContains(response, "does not provide medical advice")
        self.assertContains(response, "Skip to content")

    def test_prompt_rules_are_deterministic_and_non_clinical(self):
        low_sleep = CheckIn(user=self.alice, energy=5, focus=5, sleep_quality=1)
        low_energy = CheckIn(user=self.alice, energy=1, focus=5, sleep_quality=5)
        steady = CheckIn(user=self.alice, energy=5, focus=5, sleep_quality=5)
        self.assertEqual(prompt_for(None).module_slug, "small-steps")
        self.assertEqual(prompt_for(low_sleep).module_slug, "sleep-foundations")
        self.assertEqual(prompt_for(low_energy).module_slug, "small-steps")
        self.assertEqual(prompt_for(steady).module_slug, "sustainable-learning")
        combined = " ".join(prompt_for(item).body for item in (low_sleep, low_energy, steady))
        for forbidden in ("diagnose", "treatment", "disease"):
            self.assertNotIn(forbidden, combined.lower())

    def test_seed_is_idempotent_and_does_not_create_default_credentials(self):
        with patch.dict(os.environ, {}, clear=True):
            call_command("seed_demo", verbosity=0)
            call_command("seed_demo", verbosity=0)
        self.assertEqual(LearningModule.objects.filter(slug="small-steps").count(), 1)
        self.assertFalse(get_user_model().objects.filter(username="demo").exists())

