from rest_framework import viewsets
from rest_framework.pagination import PageNumberPagination
from .models import TaskNumberOge, TaskOge
from .serializers import TaskNumberOgeSerializer, TaskOgeSerializer

class TaskNumberOgeViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = TaskNumberOge.objects.filter(is_active=True)
    serializer_class = TaskNumberOgeSerializer
    pagination_class = None

class TaskOgeViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = TaskOgeSerializer
    pagination_class = PageNumberPagination

    def get_queryset(self):
        qs = TaskOge.objects.select_related('task_numbers').filter(is_active=True)
        task_slug = self.request.query_params.get('task_slug')
        if task_slug:
            qs = qs.filter(task_numbers__slug=task_slug)
        return qs