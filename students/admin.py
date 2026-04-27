from django.contrib import admin
from .models import ExamForm


@admin.register(ExamForm)
class ExamFormAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'course', 'year', 'phone_number', 'user', 'submitted_at')
    list_filter = ('year', 'course', 'submitted_at')
    search_fields = ('full_name', 'course', 'phone_number')
    readonly_fields = ('submitted_at',)
