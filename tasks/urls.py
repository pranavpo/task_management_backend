from django.urls import path
from .views import (
    TaskListByProjectAPIView,
    TaskRetrieveAPIView,
    TaskUpdateAPIView,
    TaskDeleteAPIView,
    TaskCreateAPIView,
    TaskUpdateStatusAPIView
)

urlpatterns = [
    path("project/<int:project_id>",TaskCreateAPIView.as_view(), name="task_create"),
    path("project/<int:project_id>/", TaskListByProjectAPIView.as_view(), name="task_list_by_project"),
    path("<int:pk>/", TaskRetrieveAPIView.as_view(), name="task_retrieve"),
    path("<int:pk>/update/", TaskUpdateAPIView.as_view(), name="task_update"),
    path("<int:pk>/delete/", TaskDeleteAPIView.as_view(), name="task_delete"),
    path("<int:pk>/update-status/",TaskUpdateStatusAPIView.as_view(), name="task-update-status")
]
