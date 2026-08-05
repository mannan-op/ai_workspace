from rest_framework import serializers
from apps.companies.models import Company
from apps.companies.serializers import CompanySerializer
from .models import Project

class ProjectSerializer(serializers.ModelSerializer):
    company = CompanySerializer(read_only=True)
    company_id = serializers.PrimaryKeyRelatedField(
        queryset=Company.objects.all(),
        source="company",
        write_only=True,
    )

    class Meta:
        model = Project
        fields = (
            "id",
            "company",
            "company_id",
            "name",
            "description",
            "created_at",
            "updated_at",
        )
    def validate_name(self, value):
        if any(char.isdigit() for char in value):
            raise serializers.ValidationError("Name cannot contain numbers")
        return value