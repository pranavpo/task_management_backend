from rest_framework import serializers
from .models import Task
from project.models import Project
from django.contrib.auth import get_user_model

User = get_user_model()

class UserMiniSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id","username","email"]


class TaskCreateSerilizer(serializers.ModelSerializer):
    class Meta:
        model= Task
        fields = ["id","project","title","description","assignee","status",'created_by']

class TaskViewSerializer(serializers.ModelSerializer):
    assignee = UserMiniSerializer(read_only=True)
    created_by = UserMiniSerializer(read_only=True)
    project_name = serializers.SerializerMethodField()

    class Meta:
        model = Task
        fields = [
            "id","title","description","status","project","project_name","assignee","created_by", "created_at","updated_at"
        ]

    def get_project_name(self, obj):
        return obj.project.name
    

class TaskUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = ["status"]