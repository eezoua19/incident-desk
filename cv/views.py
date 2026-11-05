from django.views.generic import TemplateView

from . import data


class HomeView(TemplateView):
    template_name = "cv/home.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update(
            profile=data.PROFILE,
            skills=data.SKILLS,
            skill_categories=sorted({s["category"] for s in data.SKILLS}),
            projects=data.PROJECTS,
            experience=data.EXPERIENCE,
            education=data.EDUCATION,
            languages=data.LANGUAGES,
        )
        return context
