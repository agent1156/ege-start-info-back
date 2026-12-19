from django.contrib import admin
from .models import VideoLesson


@admin.register(VideoLesson)
class VideoLessonAdmin(admin.ModelAdmin):
    list_display = ('task_number', 'title', 'is_active', 'order')
    list_filter = ('is_active', 'task_number')
    search_fields = ('title', 'description')
    list_editable = ('is_active', 'order')
    prepopulated_fields = {'slug': ('title',)}
    fieldsets = (
        ('Основное', {
            'fields': ('title', 'description', 'task_number', 'order', 'is_active')
        }),
        ('Видео', {
            'fields': ('video_code',),
            'description': 'Вставьте HTML-код iframe (YouTube, VK, Rutube и т.д.)'
        }),
        ('Служебное', {
            'fields': ('slug',)
        }),
    )