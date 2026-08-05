from rest_framework import serializers
from .models import Task 
from apps.projects.serializers import ProjectSerializer
from apps.projects.models import Project

class TaskSerializer(serializers.ModelSerializer):
    project = ProjectSerializer(read_only=True)
    project_id = serializers.PrimaryKeyRelatedField(
        queryset=Project.objects.all(),
        source="project",
        write_only=True,
    )

    class Meta:
        model = Task
        fields = (
            "id",
            "project",
            "project_id",
            "title",
            "description",
            "status",
            "created_at",
            "updated_at",
        )
    def validate_title(self, value):
        if any(char.isdigit() for char in value):
            raise serializers.ValidationError("Title cannot contain numbers")
        return value