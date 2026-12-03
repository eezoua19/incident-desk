"""Public CV content. Avoid adding private phone numbers or home addresses."""

PROFILE = {
    "name": "Aka Ange Noël Emmanuel Ezoua",
    "title": "Licence 2 en Génie Informatique · Systèmes Informatiques et Logiciels",
    "tagline": "À la recherche d’un stage en développement d’applications.",
    "summary": (
        "Passionné par le développement web et fort d’une expérience en support technique, je souhaite mettre mes compétences à profit tout en consolidant mon savoir-faire au sein d’une équipe professionnelle."
    ),

    "photo": "images/profile.jpg",
    "location": "Abidjan, Côte d'Ivoire",
    "github": "https://github.com/eezoua19",
    # Laisser vide pour ne rien afficher. Ne pas publier de téléphone/adresse privés.
    "email": "ezouaemmanuel07@gmail.com",
    "linkedin": "https://ci.linkedin.com/in/eezoua19",
}

SKILLS = [
    {"name": "C++", "category": "Programmation"},
    {"name": "Python", "category": "Programmation"},
    {"name": "Java", "category": "Programmation"},
    {"name": "JavaScript", "category": "Programmation"},
    {"name": "PHP", "category": "Programmation"},
    {"name": "HTML", "category": "Développement web"},
    {"name": "CSS", "category": "Développement web"},
    {"name": "React", "category": "Développement web"},
    {"name": "Tailwind CSS", "category": "Développement web"},
    {"name": "Django", "category": "Développement web"},
    {"name": "MySQL", "category": "Bases de données"},
    {"name": "PostgreSQL", "category": "Bases de données"},
    {"name": "Oracle Database", "category": "Bases de données"},
    {"name": "Git", "category": "Outils & IDE"},
    {"name": "GitHub Actions", "category": "Outils & IDE"},
    {"name": "Visual Studio Code", "category": "Outils & IDE"},
    {"name": "Microsoft Visual Studio", "category": "Outils & IDE"},
    {"name": "Dev-C++", "category": "Outils & IDE"},
    {"name": "LaTeX", "category": "Outils & IDE"},
    {"name": "Jupyter Notebook", "category": "Outils & IDE"},
    {"name": "Oracle VirtualBox", "category": "Outils & IDE"},
    {"name": "Vercel", "category": "Outils & IDE"},
    {"name": "Maintenance matérielle", "category": "Systèmes & maintenance"},
    {"name": "Maintenance logicielle", "category": "Systèmes & maintenance"},
    {"name": "Protection CSRF", "category": "Sécurité applicative"},
    {"name": "Contrôle d’accès", "category": "Sécurité applicative"},
    {"name": "En-têtes de sécurité", "category": "Sécurité applicative"},
]

PROJECTS = [
    {
        "name": "Incident Desk",
        "period": "2026",
        "summary": "Application Django de gestion d'incidents développée dans le cadre d'un projet de cours.",
        "details": [
            "Authentification, sessions, protection CSRF et en-têtes de sécurité.",
            "Accès aux incidents limité à leur propriétaire.",
            "Pipeline GitHub Actions : tests SQLite/PostgreSQL, scans SAST, dépendances, secrets et OWASP ZAP.",
            "Application déployée sur Vercel.",
        ],
        "tags": ["Django", "PostgreSQL", "CI/CD", "Sécurité"],
        "links": [
            {"label": "Code source", "url": "https://github.com/eezoua19/incident-desk"},
            {"label": "Version en ligne", "url": "https://ezouaemmanuel.vercel.app/"},
        ],
    },
    {
        "name": "Beach UJA",
        "period": "Projet personnel · 2026",
        "summary": (
            "Plateforme web d’inscription et de gestion des billets pour un événement, "
            "avec paiement en ligne et contrôle des entrées par QR code."
        ),
        "details": [
            "Choix du nombre de places, calcul automatique du montant et redirection vers Fineopay.",
            "Génération d’un QR code distinct par place et envoi des billets par courriel après validation du paiement.",
            "Espace d’administration pour suivre les réservations et valider les billets par scan caméra ou saisie manuelle.",
            "Technologies : HTML, CSS et JavaScript; intégrations Google Apps Script, Google Sheets et EmailJS.",
        ],
        "tags": ["HTML / CSS", "JavaScript", "Paiement en ligne", "QR Code"],
        "links": [
            {"label": "Code source", "url": "https://github.com/eezoua19/beach-uja.github.io"},
            {"label": "Version en ligne", "url": "https://eezoua19.github.io/beach-uja.github.io/"},
        ],
    },
    {
        "name": "ÉcoleNumériqueCI",
        "period": "Projet académique",
        "summary": "Site web de gestion scolaire en ligne.",
        "details": ["Technologies : HTML, CSS, JavaScript et SQL."],
        "tags": ["HTML / CSS", "JavaScript", "SQL"],
    },
    {
        "name": "CoopAgri",
        "period": "Projet académique",
        "summary": "Conception en cours d’une plateforme de gestion pour des coopératives agricoles.",
        "details": ["Technologies : HTML, CSS, JavaScript et Java."],
        "tags": ["HTML / CSS", "JavaScript", "Java"],
        "links": [
            {"label": "Code source", "url": "https://github.com/eezoua19/CoopAgri.github.io"},
            {"label": "Version en ligne", "url": "https://eezoua19.github.io/CoopAgri.github.io/"},
        ],
    },
]

EXPERIENCE = [
    {
        "role": "Stage d’imprégnation · Support informatique",
        "org": "SOTRA Côte d’Ivoire",
        "period": "Juin – Août 2025",
        "details": [
            "Assistance au support électronique et à la maintenance.",
            "Participation à l’automatisation du parcours d’achat de tickets SOTRA CI via NFC.",
        ],
    },
]

EDUCATION = [
    {
        "title": "Licence 2 en Génie Informatique · option Systèmes Informatiques et Logiciels",
        "school": "Université Jésuite d’Abidjan, Abidjan, Côte d’Ivoire",
        "period": "2025 – 2026",
    },
    {
        "title": "Baccalauréat Série D",
        "school": "Lycée Classique d’Abidjan, Abidjan, Côte d’Ivoire",
        "period": "2023 – 2024",
    },
]

CERTIFICATIONS = [
    {"name": "Informatique et services en ligne", "issuer": "ICDL", "period": "21 septembre 2024"},
    {"name": "Concepts fondamentaux de Microsoft Office", "issuer": "ICDL", "period": "31 janvier 2025"},
    {"name": "Tableurs · Microsoft Excel", "issuer": "ICDL", "period": "1er février 2025"},
    {"name": "Présentations · Microsoft PowerPoint", "issuer": "ICDL", "period": "1er février 2025"},
    {"name": "Traitement de texte · Microsoft Word", "issuer": "ICDL", "period": "1er février 2025"},
    {"name": "Model Context Protocol: Advanced Topics", "issuer": "Anthropic", "period": "22 avril 2026"},
]

SOFT_SKILLS = ["Sens de l’organisation", "Créativité", "Sociabilité"]
INTERESTS = ["Sport", "Infographie", "Lecture", "Technologie"]

LANGUAGES = [
    {"name": "Français", "level": "Courant (parlé, lu, écrit)"},
    {"name": "Anglais", "level": "Intermédiaire"},
]
