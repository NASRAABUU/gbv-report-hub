from django.contrib import admin
from .models import Report
from .models import ContactMessage

@admin.register(Report)
class ReportAdmin(admin.ModelAdmin):
    list_display = ('id', 'violence_type', 'incident_date', 'location', 'status', 'created_at')
    list_filter = ('violence_type', 'status', 'created_at')
    search_fields = ('description', 'location')
    readonly_fields = ('created_at',)
    fieldsets = (
        ('Incident Details', {
            'fields': ('description', 'incident_date', 'location', 'violence_type')
        }),
        ('Reporter (Optional)', {
            'fields': ('reporter_contact',)
        }),
        ('Evidence & Status', {
            'fields': ('evidence', 'status', 'created_at')
        }),
    )

from .models import ContactMessage

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('email', 'message_preview', 'created_at')
    readonly_fields = ('created_at',)
    search_fields = ('email', 'message')

    def message_preview(self, obj):
        return obj.message[:50] + "..." if len(obj.message) > 50 else obj.message
    message_preview.short_description = "Message Preview"