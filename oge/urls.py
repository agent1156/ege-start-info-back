# oge/urls.py
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import TaskNumberOgeViewSet, TaskOgeViewSet

router = DefaultRouter()
router.register(r'task-numbers', TaskNumberOgeViewSet, basename='oge-task-numbers')
router.register(r'tasks', TaskOgeViewSet, basename='oge-tasks')

urlpatterns = [
    path('', include(router.urls)),
]