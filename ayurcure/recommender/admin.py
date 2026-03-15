from django.contrib import admin
from .models import Consultation

@admin.register(Consultation)
class ConsultationAdmin(admin.ModelAdmin):
    list_display = ('user', 'created_at', 'symptoms_preview')
    list_filter = ('user', 'created_at')
    search_fields = ('user__username', 'symptoms', 'recommendation')

    def symptoms_preview(self, obj):
        return obj.symptoms[:50] + '...' if len(obj.symptoms) > 50 else obj.symptoms
    symptoms_preview.short_description = 'Symptoms Preview'
