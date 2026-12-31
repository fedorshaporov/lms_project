from rest_framework import viewsets
from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from rest_framework.permissions import IsAuthenticated

from .models import Course, Lesson
from .permissions import IsModer, IsOwner, NotModerator
from .serializers import CourseSerializer, LessonSerializer


class CourseViewSet(viewsets.ModelViewSet):
    serializer_class = CourseSerializer

    def get_queryset(self):
        user = self.request.user
        if user.groups.filter(name="moderators").exists():
            return Course.objects.all()
        return Course.objects.filter(owner=user)

    def get_permissions(self):
        if self.action == "create":
            permission_classes = [NotModerator]
        elif self.action == "destroy":
            permission_classes = [IsOwner]
        elif self.action in ("update", "partial_update"):
            permission_classes = [IsModer | IsOwner]
        else:
            permission_classes = [IsAuthenticated]
        return [permission() for permission in permission_classes]

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)


class LessonListCreateAPIView(ListCreateAPIView):
    """GET /api/lessons/ — список, POST /api/lessons/ — создание."""

    serializer_class = LessonSerializer

    def get_queryset(self):
        user = self.request.user
        if user.groups.filter(name="moderators").exists():
            return Lesson.objects.all()
        return Lesson.objects.filter(owner=user)

    def get_permissions(self):
        if self.request.method == "POST":
            return [NotModerator()]
        return [IsAuthenticated()]

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)


class LessonDetailAPIView(RetrieveUpdateDestroyAPIView):
    """GET / PATCH / DELETE /api/lessons/<pk>/ — одна сущность."""

    serializer_class = LessonSerializer

    def get_queryset(self):
        user = self.request.user
        if user.groups.filter(name="moderators").exists():
            return Lesson.objects.all()
        return Lesson.objects.filter(owner=user)

    def get_permissions(self):
        if self.request.method in ("PUT", "PATCH"):
            return [IsModer() | IsOwner()]
        if self.request.method == "DELETE":
            return [IsOwner()]
        return [IsAuthenticated()]
