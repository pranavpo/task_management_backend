from rest_framework.permissions import BasePermission
from django.contrib.auth.models import Group

class IsManager(BasePermission):
    def has_permission(self,request,view):
        user = request.user

        if not user.is_authenticated:
            return False
        
        return user.groups.filter(name="manager").exists()