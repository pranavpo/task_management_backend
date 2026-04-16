from django.urls import path
from .views import ProjectListAPIView, ProjectCreateAPIView, ProjectRetrieveAPIView, ProjectDeleteAPIView, ProjectEditAPIView

urlpatterns = [
    path("", ProjectListAPIView.as_view(), name="project_list"),
    path("create/",ProjectCreateAPIView.as_view(), name="project_create"),
    path("retrieve/<int:pk>/",ProjectRetrieveAPIView.as_view(), name="project_retrieve"),
    path("delete/<int:pk>/", ProjectDeleteAPIView.as_view(),name="project_delete"),
    path("update/<int:pk>/", ProjectEditAPIView.as_view(), name="project_edit")
]