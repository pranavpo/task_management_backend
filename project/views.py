from django.shortcuts import render
from rest_framework import generics, permissions,status
from .serializers import CreateProjectSerializer, ListProjectSerializer
from .models import Project
from django.contrib.auth import get_user_model
from rest_framework.response import Response
from django.db.models import Q

User = get_user_model()
# from 
# Create your views here.

class ProjectListAPIView(generics.ListAPIView):
    serializer_class = ListProjectSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user

        # breakpoint()
        if user.groups.filter(name="manager").exists():
            # Managers can view all projects
            return Project.objects.all()
        
        elif user.groups.filter(name="team_lead").exists():
            return Project.objects.filter(
                Q(team_lead=user) | Q(team_member=user)
            ).distinct()

        elif user.groups.filter(name="member").exists():
            # Team members can view projects they are member of
            return Project.objects.filter(team_member=user)
        
        else:
            # Fallback: no projects
            return Project.objects.none()
        

class ProjectCreateAPIView(generics.CreateAPIView):
    queryset = Project.objects.all()
    serializer_class = CreateProjectSerializer

    def create(self,request, *args, **kwargs):

        if not request.user.has_perm("project.add_project"):
            return Response(
                {"detail": "You do not have permission to create projects."},
                status=status.HTTP_403_FORBIDDEN
            )

        data = request.data.copy()

        team_lead_id = data.get("team_lead")

        team_members_id = data.get("team_member", [])

        project = Project.objects.create(
            name=data.get("name"),
            description = data.get("description"),
            created_by = request.user
        )

        if team_lead_id:
            try:
                project.team_lead = User.objects.get(id=team_lead_id)
                project.save()
            except User.DoesNotExist:
                return Response(
                    {"team_lead": "Invalid user ID"},
                    status=status.HTTP_400_BAD_REQUEST
                )

        if team_members_id:
            users = User.objects.filter(id__in=team_members_id)
            project.team_member.set(users)

        output_serializer = ListProjectSerializer(project)
        return Response(output_serializer.data, status=status.HTTP_201_CREATED)
    
class ProjectRetrieveAPIView(generics.RetrieveAPIView):
    queryset = Project.objects.all()
    serializer_class = ListProjectSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        is_manager = self.request.user.groups.filter(name="manager").exists()

        if is_manager:
            return Project.objects.all()
        else:

            user = self.request.user

            return Project.objects.filter(
                Q(team_lead=user) | Q(team_member__in=[user]) |  Q(created_by=user)
            ).distinct()
        
class ProjectDeleteAPIView(generics.DestroyAPIView):
    queryset = Project.objects.all()
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        obj = super().get_object()
        user = self.request.user
        is_manager = user.groups.filter(name="manager").exists()  # must call exists()

        if not is_manager:
            raise PermissionDenied("You do not have permission to delete this project.")

        return obj
    
class ProjectEditAPIView(generics.UpdateAPIView):
    queryset = Project.objects.all()
    serializer_class = CreateProjectSerializer  # Use Create serializer for input
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        obj = super().get_object()
        user = self.request.user
        is_manager = user.groups.filter(name="manager").exists()

        if not is_manager:
            raise PermissionDenied("You do not have permission to edit this project.")

        return obj

    def update(self, request, *args, **kwargs):
        project = self.get_object()
        data = request.data.copy()

        # Update basic fields
        project.name = data.get("name", project.name)
        project.description = data.get("description", project.description)

        # Update team lead
        team_lead_id = data.get("team_lead")
        if team_lead_id:
            try:
                project.team_lead = User.objects.get(id=team_lead_id)
            except User.DoesNotExist:
                return Response(
                    {"team_lead": "Invalid user ID"},
                    status=status.HTTP_400_BAD_REQUEST
                )

        # Update team members
        team_members_id = data.get("team_member", [])
        if team_members_id:
            users = User.objects.filter(id__in=team_members_id)
            project.team_member.set(users)

        project.save()
        serializer = ListProjectSerializer(project)
        return Response(serializer.data, status=status.HTTP_200_OK)