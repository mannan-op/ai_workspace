from django.shortcuts import render
from .models import Project
from .serializers import ProjectSerializer
from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated
# Create your views here.

class ProjectViewSet(ModelViewSet):
    permission_classes = [IsAuthenticated]
    queryset = Project.objects.select_related("company").prefetch_related("tasks")
    serializer_class = ProjectSerializer