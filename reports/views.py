from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import TemplateView, CreateView
from django.urls import reverse_lazy
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.messages.views import SuccessMessageMixin 

from .models import Report, ContactMessage
from .forms import ReportForm, ContactForm


# Public Pages
class HomePageView(TemplateView):
    template_name = 'home.html'


class ReportCreateView(CreateView):
    model = Report
    form_class = ReportForm
    template_name = 'report_form.html'
    success_url = reverse_lazy('thank_you')


class ThankYouView(TemplateView):
    template_name = 'thank_you.html'

class ContactView(SuccessMessageMixin, CreateView):
    model = ContactMessage
    form_class = ContactForm
    template_name = 'contact.html'
    success_url = reverse_lazy('contact')
    success_message = "Thank you! Your message has been sent successfully. We'll get back to you soon if you provided an email."

    def form_valid(self, form):
        messages.success(self.request, self.success_message)
        return super().form_valid(form)    


# Admin Dashboard with Status Update
@login_required
def admin_dashboard(request):
    if not request.user.is_staff:
        return redirect('home')

    reports = Report.objects.all().order_by('-created_at')

    if request.method == 'POST':
        report_id = request.POST.get('report_id')
        new_status = request.POST.get('new_status')

        if report_id and new_status in ['pending', 'reviewed', 'escalated']:
            report = get_object_or_404(Report, id=report_id)
            old_status = report.get_status_display()
            report.status = new_status
            report.save()
            messages.success(request, f"Status updated for Report #{report.id}: {old_status} → {report.get_status_display()}")
        else:
            messages.error(request, "Invalid request.")

        return redirect('dashboard')  # Critical: redirect after POST

    # For GET requests
    return render(request, 'dashboard.html', {'reports': reports})