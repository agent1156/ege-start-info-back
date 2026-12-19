from rest_framework import viewsets
from rest_framework.pagination import PageNumberPagination
from .models import VideoLesson
from .serializers import VideoLessonSerializer


class VideoLessonViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = VideoLessonSerializer
    pagination_class = PageNumberPagination

    def get_queryset(self):
        qs = VideoLesson.objects.filter(is_active=True)

        task_number = self.request.query_params.get('task_number')
        if task_number:
            qs = qs.filter(task_number=task_number)

        return qs