from rest_framework import serializers
from .models import Subject, Task, StudySession


class SubjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Subject
        fields = ['id', 'name', 'description', 'created_at']


class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = [
            'id',
            'title',
            'description',
            'due_date',
            'is_completed',
            'priority',
            'subject',
            'created_at',
        ]


class StudySessionSerializer(serializers.ModelSerializer):
    class Meta:
        model = StudySession
        fields = [
            'id',
            'subject',
            'date',
            'duration_minutes',
            'notes',
            'created_at',
        ]
