from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.core.exceptions import PermissionDenied
from django.urls import reverse, reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView
from .forms import IncidentForm
from .models import Incident

# Role model (least privilege):
#   - simple user  : creates incidents, sees ONLY their own, cannot delete.
#   - administrator: holds Django's "incidents.delete_incident" permission
#                    (every superuser does), sees all incidents and may delete.
ADMIN_PERMISSION = "incidents.delete_incident"


def is_incident_admin(user):
    return user.is_authenticated and user.is_active and user.has_perm(ADMIN_PERMISSION)


class ScopedIncidentsMixin(LoginRequiredMixin):
    def get_queryset(self):
        # This filter is required on detail views as well as the list.
        queryset = Incident.objects.select_related("created_by")
        if is_incident_admin(self.request.user):
            return queryset
        return queryset.filter(created_by=self.request.user)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["is_admin"] = is_incident_admin(self.request.user)
        return context


class IncidentListView(ScopedIncidentsMixin, ListView):
    model = Incident
    template_name = "incidents/list.html"
    context_object_name = "incidents"
    paginate_by = 10


class IncidentDetailView(ScopedIncidentsMixin, DetailView):
    model = Incident
    template_name = "incidents/detail.html"
    context_object_name = "incident"


class IncidentCreateView(LoginRequiredMixin, CreateView):
    model = Incident
    form_class = IncidentForm
    template_name = "incidents/form.html"

    def form_valid(self, form):
        form.instance.created_by = self.request.user
        response = super().form_valid(form)
        messages.success(self.request, "Your incident has been recorded.")
        return response

    def get_success_url(self):
        return reverse("incidents:detail", kwargs={"pk": self.object.pk})


class IncidentDeleteView(PermissionRequiredMixin, DeleteView):
    """Administrators only: anonymous -> login page, simple user -> 403."""
    model = Incident
    template_name = "incidents/confirm_delete.html"
    context_object_name = "incident"
    permission_required = ADMIN_PERMISSION
    success_url = reverse_lazy("incidents:list")

    def handle_no_permission(self):
        if self.request.user.is_authenticated:
            raise PermissionDenied
        return super().handle_no_permission()

    def form_valid(self, form):
        reference = self.object.reference
        response = super().form_valid(form)
        messages.success(self.request, f"Incident {reference} has been deleted.")
        return response
