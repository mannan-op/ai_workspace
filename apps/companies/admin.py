from django.contrib import admin
from .models import Company
# Register your models here.

@admin.register(Company)
class CompanyAdmin(admin.ModelAdmin):
    list_display = ('id', "name", "email", "phone", "created_at", "updated_at",)

    search_fields = ("name", "email",)

    ordering = ("id",)
