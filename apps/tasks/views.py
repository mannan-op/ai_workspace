from .models import Task
from rest_framework import viewsets
from .serializers import TaskSerializer
# Create your views here.

class TaskViewSet(viewsets.ModelViewSet):
    queryset = (Task.objects.select_related("project", "project__company",))
    serializer_class = TaskSerializer