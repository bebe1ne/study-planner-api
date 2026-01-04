from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import SubjectViewSet, TaskViewSet, StudySessionViewSet

router = DefaultRouter()
router.register(r'subjects', SubjectViewSet, basename='subject')
router.register(r'tasks', TaskViewSet, basename='task')
router.register(r'sessions', StudySessionViewSet, basename='studysession')

urlpatterns = [
    path('', include(router.urls)),
]
