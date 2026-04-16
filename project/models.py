from django.db import models
from django.contrib.auth import get_user_model
User = get_user_model()
# Create your models here.

class Project(models.Model):
    name = models.CharField(255)
    description = models.TextField(blank=False)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL,null=True, blank=True, related_name="projects_created")
    team_lead = models.ForeignKey(User,on_delete=models.SET_NULL, null=True, blank=True, related_name="projects_leading")
    team_member = models.ManyToManyField(User, related_name="projects_as_member")

    def __str__(self):
        return self.name
