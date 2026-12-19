from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import VideoLessonViewSet

router = DefaultRouter()
router.register(r'video-lessons', VideoLessonViewSet, basename='video-lessons')

urlpatterns = [
    path('', include(router.urls)),
]