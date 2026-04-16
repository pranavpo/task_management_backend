from rest_framework.response import Response
from django.contrib.auth import get_user_model
from rest_framework.generics import ListAPIView
from .serializers import RegisterSerializer, PermissionTokenObtainPairSerializer, ListTeamLeadersNanoSerializer, ListTeamMembersNanoSerializer
from rest_framework import status
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework import generics
from rest_framework.permissions import AllowAny
from .permissions import IsManager as isManager

# Create your views here.

User = get_user_model()

class RegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer
    permission_classes = [AllowAny]

    def create(self, request, *args, **kwargs):
        response = super().create(request, *args, **kwargs)

        return Response(
            {"message": "User Registered Successfully","user":response.data},
            status=status.HTTP_201_CREATED
        )
    

class PermissionTokenObtainPairView(TokenObtainPairView):
    serializer_class = PermissionTokenObtainPairSerializer


class ListTeamLeadersView(ListAPIView):
    permission_classes = [isManager]
    serializer_class = ListTeamLeadersNanoSerializer
    queryset = User.objects.filter(groups__name="team_lead")

class ListTeamMembersView(ListAPIView):
    permission_classes = [isManager]
    serializer_class = ListTeamMembersNanoSerializer
    queryset = User.objects.all()
