from django.contrib import admin
from .models import Task
# Register your models here.

@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = [
        "id",
        "title",
        "project",
        "status",
    ]
    list_filter = [
        "project",
        "status",
    ]
    search_fields = [
        "title",
    ]