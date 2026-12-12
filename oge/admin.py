from django.contrib import admin
from .models import TaskNumberOge, TaskOge

@admin.register(TaskNumberOge)
class TaskNumberOgeAdmin(admin.ModelAdmin):
    list_display = ('number', 'tema', 'title', 'is_active')
    search_fields = ('tema', 'number')

@admin.register(TaskOge)
class TaskOgeAdmin(admin.ModelAdmin):
    list_display = ('external_id', 'task_numbers', 'answer', 'is_active')
    list_filter = ('task_numbers', 'is_active')
    search_fields = ('text', 'external_id')