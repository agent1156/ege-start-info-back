from rest_framework import serializers
from .models import VideoLesson


class VideoLessonSerializer(serializers.ModelSerializer):
    class Meta:
        model = VideoLesson
        fields = [
            'id',
            'title',
            'description',
            'order',
            'video_code',
            'task_number',
            'slug',
        ]