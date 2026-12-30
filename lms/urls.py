from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import CourseViewSet, LessonListCreateAPIView, LessonDetailAPIView

router = DefaultRouter()
router.register(r"courses", CourseViewSet, basename="course")

urlpatterns = [
    path("", include(router.urls)),
    path("lessons/", LessonListCreateAPIView.as_view(), name="lesson-list"),
    path("lessons/<int:pk>/", LessonDetailAPIView.as_view(), name="lesson-detail"),
]
