from django.shortcuts import render
from rest_framework import viewsets, permissions
from rest_framework.exceptions import ValidationError
from django.utils import timezone
from .models import Subject, Task, StudySession
from .serializers import SubjectSerializer, TaskSerializer, StudySessionSerializer


class IsOwner(permissions.BasePermission):
    """
    Only allow owners of the object to access it.
    """

    def has_object_permission(self, request, view, obj):
        return obj.user == request.user


class SubjectViewSet(viewsets.ModelViewSet):
    serializer_class = SubjectSerializer
    permission_classes = [permissions.IsAuthenticated, IsOwner]

    def get_queryset(self):
        return Subject.objects.filter(user=self.request.user).order_by('-created_at')

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class TaskViewSet(viewsets.ModelViewSet):
    serializer_class = TaskSerializer
    permission_classes = [permissions.IsAuthenticated, IsOwner]

    def get_queryset(self):
        return Task.objects.filter(user=self.request.user).order_by('-created_at')

    def perform_create(self, serializer):
        due_date = serializer.validated_data.get('due_date')
        if due_date and due_date < timezone.now().date():
            raise ValidationError({"due_date": "Due date cannot be in the past."})
        serializer.save(user=self.request.user)

    def perform_update(self, serializer):
        due_date = serializer.validated_data.get('due_date', serializer.instance.due_date)
        if due_date and due_date < timezone.now().date():
            raise ValidationError({"due_date": "Due date cannot be in the past."})
        serializer.save()


class StudySessionViewSet(viewsets.ModelViewSet):
    serializer_class = StudySessionSerializer
    permission_classes = [permissions.IsAuthenticated, IsOwner]

    def get_queryset(self):
        return StudySession.objects.filter(user=self.request.user).order_by('-date')

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    def perform_update(self, serializer):
        serializer.save()

