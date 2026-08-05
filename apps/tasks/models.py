from django.db import models
from apps.projects.models import Project
# Create your models here.

class Task(models.Model):

    class STATUS(models.TextChoices):
        TODO = 'TODO', 'To Do'
        IN_PROGRESS = 'IN_PROGRESS', 'In Progress'
        DONE = 'DONE', 'Done'

    project = models.ForeignKey(Project, on_delete = models.CASCADE, related_name = 'tasks')
    title = models.CharField(max_length = 255)
    description = models.TextField(blank = True)
    status = models.CharField(max_length = 20, choices = STATUS.choices, default = STATUS.TODO)
    created_at = models.DateTimeField(auto_now_add = True)
    updated_at = models.DateTimeField(auto_now = True)

    def __str__(self):
        return self.title