from django.contrib import admin
from .models import Project


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ['title', 'student', 'status', 'submitted_at']
    list_filter = ['status']
    search_fields = ['title', 'student__username', 'student__first_name']
