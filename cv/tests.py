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
        self.assertContains(response, 'class="cv-tech-visual" aria-hidden="true"')
        self.assertContains(response, "GÉNIE INFORMATIQUE · LOGICIELS")

    def test_cv_is_localized_and_has_social_metadata(self):
        response = self.client.get(reverse("home"))
        self.assertContains(response, '<html lang="fr">')
        self.assertContains(response, 'property="og:title"')
        self.assertContains(response, 'property="og:image"')
        self.assertContains(response, "Emmanuel Ezoua")
        self.assertContains(response, "Espace Incident Desk")

    def test_cv_highlights_contact_and_pdf_actions(self):
        response = self.client.get(reverse("home"))
        self.assertContains(response, 'href="mailto:ezouaemmanuel07@gmail.com"')
        self.assertContains(response, 'href="/static/documents/CV_Ezoua_Emmanuel.pdf" download="CV_Ezoua_Emmanuel.pdf"')
        self.assertContains(response, 'class="button-primary cv-download-button"')
        self.assertContains(response, "Télécharger mon CV au format PDF")

    def test_cv_projects_have_evidence_links_and_no_placeholder_entry(self):
        response = self.client.get(reverse("home"))
        html = response.content.decode()
        self.assertLess(html.index("Beach UJA"), html.index("ÉcoleNumériqueCI"))
        self.assertContains(response, 'href="https://github.com/eezoua19/incident-desk"')
        self.assertContains(response, 'href="https://ezouaemmanuel.vercel.app/"')
        self.assertContains(response, "tests SQLite/PostgreSQL")
        self.assertContains(response, "ÉcoleNumériqueCI")
        self.assertContains(response, "CoopAgri")
        self.assertContains(response, "Conception en cours")
        self.assertContains(response, 'href="https://github.com/eezoua19/CoopAgri.github.io"')
        self.assertContains(response, 'href="https://eezoua19.github.io/CoopAgri.github.io/"')
        self.assertContains(response, "Beach UJA")
        self.assertContains(response, "redirection vers Fineopay")
        self.assertContains(response, "QR code distinct par place")
        self.assertContains(response, "valider les billets par scan caméra")
        self.assertContains(response, 'href="https://github.com/eezoua19/beach-uja.github.io"')
        self.assertContains(response, 'href="https://eezoua19.github.io/beach-uja.github.io/"')
        self.assertNotContains(response, "À compléter")
        self.assertNotContains(response, "<li></li>")

    def test_cv_uses_skills_from_source_and_announces_filter_results(self):
        response = self.client.get(reverse("home"))
        self.assertContains(response, 'id="skill-filter-status" role="status" aria-live="polite"')
        self.assertContains(response, 'data-filter="Programmation"')
        self.assertContains(response, "Tailwind CSS")
        self.assertContains(response, "Maintenance matérielle")

    def test_cv_includes_reading_progress_and_section_navigation(self):
        response = self.client.get(reverse("home"))
        self.assertContains(response, 'id="cv-reading-progress"')
        self.assertContains(response, 'href="#certifications"')
        self.assertContains(response, 'href="#extras"')

    def test_cv_sections_are_visible_without_disclosure_controls(self):
        response = self.client.get(reverse("home"))
        self.assertContains(response, "SOTRA CI")
        self.assertContains(response, "Baccalauréat Série D")
        self.assertContains(response, "Licence 2 en Génie Informatique")
        self.assertContains(response, "Université Jésuite d’Abidjan")
        self.assertNotContains(response, '<details class="cv-item"')

    def test_cv_shows_certifications_soft_skills_and_interests(self):
        response = self.client.get(reverse("home"))
        self.assertContains(response, "Model Context Protocol: Advanced Topics")
        self.assertContains(response, "Anthropic")
        self.assertContains(response, "Sens de l’organisation")
        self.assertContains(response, "Infographie")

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
        self.assertIn("Déconnexion", html)
        self.assertNotIn('id="menu_password"', html)

    def test_menu_login_redirects_to_incidents(self):
        get_user_model().objects.create_user(username="menu", password="test-password-only")
        response = self.client.post(reverse("login"), {"username": "menu", "password": "test-password-only", "next": reverse("incidents:list")})
        self.assertRedirects(response, reverse("incidents:list"), fetch_redirect_response=False)
