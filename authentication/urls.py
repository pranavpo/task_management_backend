from django.urls import path
from rest_framework_simplejwt.views import (TokenRefreshView)
from .views import (RegisterView,PermissionTokenObtainPairView, ListTeamLeadersView, ListTeamMembersView)

urlpatterns = [
    path("register/", RegisterView.as_view(), name="register"),
    path("login/",PermissionTokenObtainPairView.as_view(), name="token_obtain_pair"),
    path('refresh/',TokenRefreshView.as_view(), name="token_refresh"),
    path('team-leaders/',ListTeamLeadersView.as_view(), name="list_team_leaders"),
    path('team-members/', ListTeamMembersView.as_view(), name="list_team_members")
]

