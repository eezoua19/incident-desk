from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from incidents.models import Incident


class RoleBasedAccessTests(TestCase):
    """Least privilege: a simple user cannot delete; an administrator can."""

    @classmethod
    def setUpTestData(cls):
        User = get_user_model()
        cls.simple = User.objects.create_user(username="simple", password="test-password-only")
        cls.other = User.objects.create_user(username="other", password="test-password-only")
        cls.admin = User.objects.create_superuser(username="boss", password="test-password-only")
        cls.mine = Incident.objects.create(title="Simple report", description="Simple user synthetic report.", created_by=cls.simple)
        cls.theirs = Incident.objects.create(title="Other report", description="Other user synthetic report.", created_by=cls.other)

    def delete_url(self, incident):
        return reverse("incidents:delete", args=[incident.pk])

    def test_anonymous_is_sent_to_login_and_nothing_is_deleted(self):
        response = self.client.post(self.delete_url(self.mine))
        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse("login"), response["Location"])
        self.assertTrue(Incident.objects.filter(pk=self.mine.pk).exists())

    def test_simple_user_cannot_delete_even_own_incident(self):
        self.client.force_login(self.simple)
        self.assertEqual(self.client.get(self.delete_url(self.mine)).status_code, 403)
        self.assertEqual(self.client.post(self.delete_url(self.mine)).status_code, 403)
        self.assertTrue(Incident.objects.filter(pk=self.mine.pk).exists())

    def test_simple_user_cannot_delete_someone_elses_incident(self):
        self.client.force_login(self.simple)
        self.assertEqual(self.client.post(self.delete_url(self.theirs)).status_code, 403)
        self.assertTrue(Incident.objects.filter(pk=self.theirs.pk).exists())

    def test_simple_user_sees_no_delete_button(self):
        self.client.force_login(self.simple)
        response = self.client.get(reverse("incidents:detail", args=[self.mine.pk]))
        self.assertNotContains(response, "Delete incident")
        self.assertNotContains(response, self.delete_url(self.mine))

    def test_simple_user_still_sees_only_own_incidents(self):
        self.client.force_login(self.simple)
        response = self.client.get(reverse("incidents:list"))
        self.assertContains(response, "Simple report")
        self.assertNotContains(response, "Other report")

    def test_admin_sees_all_incidents_and_delete_button(self):
        self.client.force_login(self.admin)
        response = self.client.get(reverse("incidents:list"))
        self.assertContains(response, "Simple report")
        self.assertContains(response, "Other report")
        detail = self.client.get(reverse("incidents:detail", args=[self.theirs.pk]))
        self.assertContains(detail, "Delete incident")

    def test_admin_can_delete_after_confirmation_page(self):
        self.client.force_login(self.admin)
        self.assertContains(self.client.get(self.delete_url(self.theirs)), "Delete this incident?")
        response = self.client.post(self.delete_url(self.theirs))
        self.assertRedirects(response, reverse("incidents:list"))
        self.assertFalse(Incident.objects.filter(pk=self.theirs.pk).exists())

    def test_delete_requires_post_and_csrf(self):
        from django.test import Client
        strict = Client(enforce_csrf_checks=True)
        strict.force_login(self.admin)
        self.assertEqual(strict.post(self.delete_url(self.mine)).status_code, 403)
        self.assertTrue(Incident.objects.filter(pk=self.mine.pk).exists())

    def test_staff_flag_alone_does_not_grant_delete(self):
        staff = get_user_model().objects.create_user(username="staffonly", password="test-password-only", is_staff=True)
        self.client.force_login(staff)
        self.assertEqual(self.client.post(self.delete_url(self.mine)).status_code, 403)
