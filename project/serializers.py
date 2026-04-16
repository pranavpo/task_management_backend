from rest_framework import serializers
from django.contrib.auth import get_user_model
User = get_user_model()
from .models import Project

class UserNanoSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id","username","email"]

class CreateProjectSerializer(serializers.ModelSerializer):
    team_lead = serializers.IntegerField(required=False)
    team_member = serializers.ListField(
        child = serializers.IntegerField(),
        required=False
    )

    class Meta:
        model = Project
        fields = ["id","name","description", "team_lead", "team_member"]

class ListProjectSerializer(serializers.ModelSerializer):
    created_by = UserNanoSerializer(read_only=True)
    team_lead = UserNanoSerializer(read_only=True)
    team_member = UserNanoSerializer(read_only=True, many=True)

    class Meta:
        model = Project
        fields = [
            "id",
            "name",
            "description",
            "created_by",
            "team_lead",
            "team_member",
        ]