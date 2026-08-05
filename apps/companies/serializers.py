from rest_framework import serializers
from .models import Company

class CompanySerializer(serializers.ModelSerializer):
    class Meta:
        model = Company
        fields = [
            "id",
            "name",
            "email",
            "phone",
            "created_at",
            "updated_at",
        ]

        def validate_name(self, value):
            if any(char.isdigit() for char in value):
                raise serializers.ValidationError("Name cannot contain numbers")
            return value