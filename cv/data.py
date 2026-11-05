"""CV content: edit THIS file only.

Everything marked "À compléter" is a placeholder: replace it with your real
information. Nothing here is sent anywhere; the page is rendered server-side.
Do not put a private phone number or home address on a public page.
"""

PROFILE = {
    "name": "Aka Ange Noël Emmanuel Ezoua",
    "title": "Étudiant en Systemes d'Informatique et Logiciels",
    "tagline": "Je construis des applications web et j'apprends à les protéger.",
    "summary": (
        "Étudiant passionné par le développement web sécurisé. Ce site est mon projet de "
        "cours : une application Django de gestion d'incidents, déployée sur Vercel avec une "
        "base PostgreSQL, protégée par une chaîne CI/CD et des contrôles de sécurité."
    ),
    "location": "Abidjan, Côte d'Ivoire",
    "github": "https://github.com/eezoua19",
    # Laisser vide pour ne rien afficher. Ne pas publier de téléphone/adresse privés.
    "email": "ezouaemmanuel07@gmail.com",
    "linkedin": "https://ci.linkedin.com/in/eezoua19",
}

# Niveau de 1 à 5. "category" sert au filtre interactif.
SKILLS = [
    {"name": "Python", "category": "Langages", "level": 3},
    {"name": "Django", "category": "Web", "level": 3},
    {"name": "HTML / CSS", "category": "Web", "level": 3},
    {"name": "PostgreSQL", "category": "Données", "level": 2},
    {"name": "Git & GitHub", "category": "Outils", "level": 3},
    {"name": "Vercel (déploiement)", "category": "Outils", "level": 2},
    {"name": "CI/CD (GitHub Actions)", "category": "Sécurité", "level": 2},
    {"name": "OWASP / injection SQL", "category": "Sécurité", "level": 2},
    {"name": "Contrôle d'accès (moindre privilège)", "category": "Sécurité", "level": 2},
]

PROJECTS = [
    {
        "name": "Incident Desk",
        "period": "2026",
        "summary": "Application Django de gestion d'incidents (projet de cours).",
        "details": [
            "Authentification, sessions, CSRF et en-têtes de sécurité (CSP).",
            "Rôles : l'utilisateur simple ne supprime pas, l'administrateur oui.",
            "Déploiement continu sur Vercel, base PostgreSQL hébergée (Neon).",
            "Pipeline CI : tests, analyse statique (SAST), dépendances, secrets, ZAP.",
        ],
        "tags": ["Django", "PostgreSQL", "CI/CD", "Sécurité"],
    },
    {
        "name": "À compléter — autre projet",
        "period": "À compléter",
        "summary": "Décris ici un autre projet personnel ou scolaire.",
        "details": ["À compléter."],
        "tags": ["À compléter"],
    },
]

EXPERIENCE = [
    {
        "role": "À compléter — stage, job ou engagement",
        "org": "À compléter",
        "period": "À compléter",
        "details": ["À compléter."],
    },
]

EDUCATION = [
    {
        "title": "À compléter — diplôme / formation en cours",
        "school": "À compléter",
        "period": "À compléter",
        "details": ["Cours : sécurité des applications (projet Incident Desk)."],
    },
]

LANGUAGES = [
    {"name": "Français", "level": "Parfait"},
    {"name": "Anglais", "level": "Moyen"},
]
