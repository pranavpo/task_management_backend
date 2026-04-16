from rest_framework import serializers
from django.contrib.auth.models import Group
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from django.contrib.auth import get_user_model
User = get_user_model()

class RegisterSerializer(serializers.ModelSerializer):
    
    password = serializers.CharField(write_only = True)

    class Meta:
        model = User
        fields = ["username","email","password"]

    def create(self,validated_data):
        user = User.objects.create_user(
            username = validated_data['username'],
            email = validated_data["email"],
            password=validated_data['password']
        )

        member_group, _ = Group.objects.get_or_create(name="member")

        user.groups.add(member_group)

        return user
    

class PermissionTokenObtainPairSerializer(TokenObtainPairSerializer):
    @classmethod
    def get_token(cls,user):
        token = super().get_token(user)

        token['username'] = user.username
        token['email'] = user.email

        perms = list(user.get_all_permissions())

        # breakpoint()

        token['permissions'] = perms

        token['group'] = user.groups.first().name if user.groups.exists() else None

        return token
    
class ListTeamLeadersNanoSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id","username","email"]

class ListTeamMembersNanoSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id","username","email"]  