# oge/serializers.py
from rest_framework import serializers
from .models import TaskNumberOge, TaskOge

class TaskNumberOgeSerializer(serializers.ModelSerializer):
    class Meta:
        model = TaskNumberOge
        fields = '__all__' # Или перечислите нужные поля: ['id', 'number', 'title', 'tema', 'slug']

class TaskOgeSerializer(serializers.ModelSerializer):
    # Добавляем поля из связанной модели для удобства фронтенда
    task_number = serializers.IntegerField(source='task_numbers.number', read_only=True)
    task_topic = serializers.CharField(source='task_numbers.tema', read_only=True)

    class Meta:
        model = TaskOge
        fields = '__all__'