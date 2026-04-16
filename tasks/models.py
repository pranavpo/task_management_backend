from django.db import models

# Create your models here.
from django.contrib.auth import get_user_model

User = get_user_model()

class Task(models.Model):
    STATUS_CHOICES = [
        ("backlog","Backlog"),
        ("todo","To Do"),
        ("in_progress", "In Progress"),
        ("done", "Done")
    ]

    project = models.ForeignKey("project.Project", on_delete=models.CASCADE, related_name="tasks")
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    assignee = models.ForeignKey(User,on_delete=models.SET_NULL, related_name="tasks",null=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="todo")
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name="created_tasks")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.title} ({self.project.name})"