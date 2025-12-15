# reports/forms.py

from django import forms
from .models import Report
from .models import ContactMessage

class ReportForm(forms.ModelForm):
    class Meta:
        model = Report
        fields = [
            'description',
            'incident_date',
            'location',
            'violence_type',
            'reporter_contact',
            'evidence',
        ]
        widgets = {
            'description': forms.Textarea(attrs={'rows': 5, 'class': 'form-control'}),
            'incident_date': forms.DateTimeInput(attrs={'type': 'datetime-local', 'class': 'form-control'}),
            'location': forms.TextInput(attrs={'class': 'form-control'}),
            'violence_type': forms.Select(attrs={'class': 'form-control'}),
            'reporter_contact': forms.TextInput(attrs={'class': 'form-control'}),
            'evidence': forms.FileInput(attrs={'class': 'form-control'}),
        }
        labels = {
            'description': 'What happened? (Please provide as much detail as you feel comfortable sharing)',
            'incident_date': 'When did this happen?',
            'location': 'Location (optional - e.g., city, neighborhood)',
            'violence_type': 'Type of violence',
            'reporter_contact': 'Contact info (optional - email or phone, only if you want follow-up)',
            'evidence': 'Upload evidence (photo, screenshot, document, etc. - optional)',
        }

class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['email', 'message']
        widgets = {
            'message': forms.Textarea(attrs={'rows': 5}),
        }
        labels = {
            'email': 'Your Email (optional)',
            'message': 'Your Message',
        }