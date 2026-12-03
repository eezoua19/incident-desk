from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse


class HomePageTests(TestCase):
    def test_home_is_public_and_shows_the_cv(self):
        response = self.client.get(reverse("home"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Emmanuel Ezoua")
        self.assertContains(response, "Compétences")
        self.assertEqual(reverse("home"), "/")

    def test_cv_shows_the_profile_photo(self):
        response = self.client.get(reverse("home"))
        self.assertContains(response, '/static/images/profile.jpg')
        self.assertContains(response, 'alt="Photo de Aka Ange Noël Emmanuel Ezoua"')

    def test_cv_highlights_contact_and_pdf_actions(self):
        response = self.client.get(reverse("home"))
        self.assertContains(response, 'href="mailto:ezouaemmanuel07@gmail.com"')
        self.assertContains(response, 'href="/static/documents/CV_Ezoua_Emmanuel.pdf" download="CV_Ezoua_Emmanuel.pdf"')
        self.assertContains(response, 'class="button-primary cv-print-button"')
        self.assertContains(response, "Télécharger mon CV au format PDF")

    def test_cv_includes_reading_progress_and_skill_count_targets(self):
        response = self.client.get(reverse("home"))
        self.assertContains(response, 'id="cv-reading-progress"')
        self.assertContains(response, 'class="skill-level" data-count="3"')

    def test_cv_sections_are_visible_without_disclosure_controls(self):
        response = self.client.get(reverse("home"))
        self.assertContains(response, "SOTRA CI")
        self.assertContains(response, "Baccalauréat Série D")
        self.assertNotContains(response, '<details class="cv-item"')

    def test_home_has_no_inline_script_or_style_under_the_csp(self):
        html = self.client.get(reverse("home")).content.decode()
        self.assertNotIn("<script>", html)
        self.assertNotIn(' style="', html)
        self.assertIn("script-src 'self'", self.client.get(reverse("home"))["Content-Security-Policy"])

    def test_anonymous_sees_login_form_in_menu(self):
        html = self.client.get(reverse("home")).content.decode()
        self.assertIn('action="/accounts/login/"', html)
        self.assertIn('name="password"', html)
        self.assertNotIn("Log out", html)

    def test_signed_in_user_sees_logout_instead_of_login_form(self):
        user = get_user_model().objects.create_user(username="menu", password="test-password-only")
        self.client.force_login(user)
        html = self.client.get(reverse("home")).content.decode()
        self.assertIn("Log out", html)
        self.assertNotIn('id="menu_password"', html)

    def test_menu_login_redirects_to_incidents(self):
        get_user_model().objects.create_user(username="menu", password="test-password-only")
        response = self.client.post(reverse("login"), {"username": "menu", "password": "test-password-only", "next": reverse("incidents:list")})
        self.assertRedirects(response, reverse("incidents:list"), fetch_redirect_response=False)
