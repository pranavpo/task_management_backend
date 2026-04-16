from django.shortcuts import render

# Create your views here.
from rest_framework import generics, permissions, status

from rest_framework.response import Response

from django.core.exceptions import PermissionDenied

from django.db.models import Q

from .models import Task

from .serializers import TaskCreateSerilizer, TaskViewSerializer, TaskUpdateSerializer

from django.contrib.auth import get_user_model

from project.models import Project

User = get_user_model()

def user_is_manager(user):
    return user.groups.filter(name="manager").exists()

def user_is_team_lead(user,project):
    return project.team_lead_id == user.id

def user_is_project_member(user, project):
    return project.team_member.filter(id=user.id).exists()

class TaskCreateAPIView(generics.CreateAPIView):
    serializer_class = TaskCreateSerilizer
    permission_classes = [permissions.IsAuthenticated]

    def create(self, request, *args, **kwargs):
        user = request.user
        project_id = request.data.get("project")

        if not project_id:
            return Response({"error": "Project is required"}, status=400)

        # Get the project
        try:
            project = Project.objects.get(id=project_id)
        except Project.DoesNotExist:
            raise PermissionDenied("Project not found")

        # Permission logic
        if user_is_manager(user):
            pass  # managers can create tasks anywhere

        elif user_is_team_lead(user, project):
            pass  # team leads can create tasks for their project

        else:
            raise PermissionDenied("Only managers and team leads can create tasks.")

        # Inject created_by automatically
        data = request.data.copy()
        data["created_by"] = user.id

        serializer = self.get_serializer(data=data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        # breakpoint()

        return Response(serializer.data, status=status.HTTP_201_CREATED)


class TaskListByProjectAPIView(generics.ListAPIView):
    serializer_class = TaskViewSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        project_id = self.kwargs["project_id"]
        user = self.request.user

        try:
            project = Project.objects.get(id=project_id)
        except Project.DoesNotExist:
            raise PermissionDenied("Project not found")
        
        if user_is_manager(user):
            return Task.objects.filter(project_id=project_id)
        
        if user_is_team_lead(user,project) or user_is_project_member(user,project):
            return Task.objects.filter(project_id=project_id)
        
        raise PermissionDenied("You do not have permission to view tasks of this project.")
    
class TaskRetrieveAPIView(generics.RetrieveAPIView):
    queryset = Task.objects.all()
    serializer_class = TaskViewSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        task = super().get_object()
        user = self.request.user
        project = task.project

        if user_is_manager(user):
            return task
        
        if user_is_team_lead(user, project):
            return task

        if user_is_project_member(user, project):
            return task

        raise PermissionDenied("You do not have permission to view this task.")
    
class TaskUpdateAPIView(generics.UpdateAPIView):
    queryset = Task.objects.all()
    serializer_class = TaskCreateSerilizer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        task = super().get_object()
        user = self.request.user
        project = task.project

        if user_is_manager(user) or user_is_team_lead(user, project):
            return task

        raise PermissionDenied("Only managers and team leads can update tasks.")


class TaskDeleteAPIView(generics.DestroyAPIView):
    queryset = Task.objects.all()
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        task = super().get_object()
        user = self.request.user

        if not user_is_manager(user) and not user_is_team_lead(user, task.project):
            raise PermissionDenied("You do not have permissions to delete task.")
        

        return task
    
class TaskUpdateStatusAPIView(generics.UpdateAPIView):
    queryset = Task.objects.all()
    serializer_class = TaskUpdateSerializer  # just include 'status' field

    def update(self, request, *args, **kwargs):
        task = self.get_object()
        new_status = request.data.get("status")
        task.status = new_status
        task.save()
        return Response({"status": task.status})
