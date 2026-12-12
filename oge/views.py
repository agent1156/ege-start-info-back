from rest_framework import viewsets
from rest_framework.pagination import PageNumberPagination
from .models import TaskNumberOge,TaskOge
from .serializers import TaskNumberOgeSerializer,TaskOgeSerializer

class TaskNumberOgeViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = TaskNumberOge.objects.filter(is_active=True)
    serializer_class = TaskNumberOgeSerializer
    pagination_class = None

class TaskOgeViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = TaskOgeSerializer
    pagination_class = PageNumberPagination