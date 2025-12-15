from django.db import models

class Report(models.Model):
    VIOLENCE_TYPES = [
        ('physical', 'Physical Violence'),
        ('sexual', 'Sexual Violence'),
        ('emotional', 'Emotional/Psychological Violence'),
        ('economic', 'Economic/Financial Violence'),
        ('digital', 'Digital/Online Violence'),
        ('other', 'Other'),
    ]

    STATUS_CHOICES = [
        ('pending', 'Pending Review'),
        ('reviewed', 'Reviewed'),
        ('escalated', 'Escalated to Authorities/Support'),
    ]

    description = models.TextField(help_text="Describe what happened")
    incident_date = models.DateTimeField(help_text="When did the incident occur?")
    location = models.CharField(max_length=200, blank=True, help_text="City, area, or approximate location (optional)")
    violence_type = models.CharField(max_length=20, choices=VIOLENCE_TYPES)
    reporter_contact = models.CharField(
        max_length=254,
        blank=True,
        help_text="Email or phone (optional - only if you want follow-up)"
    )
    evidence = models.FileField(upload_to='evidence/', blank=True, null=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Report #{self.id} - {self.get_violence_type_display()} ({self.created_at.date()})"

    class Meta:
        ordering = ['-created_at']
        verbose_name = "GBV Report"
        verbose_name_plural = "GBV Reports"

class ContactMessage(models.Model):
    email = models.EmailField(blank=True, null=True, help_text="Optional - only if you want a reply")
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Contact from {self.email or 'Anonymous'} - {self.created_at.strftime('%b %d, %Y')}"

    class Meta:
        ordering = ['-created_at']
        verbose_name = "Contact Message"
        verbose_name_plural = "Contact Messages"