from rest_framework import viewsets
from .models import (
    InfoTopic, 
    LessonDifficulty, 
    ExamType, 
    LessonTag, 
    SchoolClass, 
    LessonPlan
)
from .serializers import (
    InfoTopicSerializer, 
    LessonDifficultySerializer, 
    ExamTypeSerializer, 
    LessonTagSerializer, 
    SchoolClassSerializer, 
    LessonPlanSerializer
)

# ==========================================
# 1. API СПРАВОЧНИКОВ
# ==========================================

class InfoTopicViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = InfoTopic.objects.filter(is_active=True)
    serializer_class = InfoTopicSerializer
    lookup_field = 'slug' # <-- Поиск по слагу

class LessonDifficultyViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = LessonDifficulty.objects.filter(is_active=True)
    serializer_class = LessonDifficultySerializer
    lookup_field = 'slug' # <-- Поиск по слагу

class ExamTypeViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = ExamType.objects.filter(is_active=True)
    serializer_class = ExamTypeSerializer
    lookup_field = 'slug' # <-- Поиск по слагу

class LessonTagViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = LessonTag.objects.filter(is_active=True)
    serializer_class = LessonTagSerializer
    lookup_field = 'slug' # <-- Поиск по слагу

class SchoolClassViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = SchoolClass.objects.filter(is_active=True)
    serializer_class = SchoolClassSerializer
    lookup_field = 'slug' # <-- ВОТ ЗДЕСЬ БЫЛА ОШИБКА, ТЕПЕРЬ ИСПРАВЛЕНО


# ==========================================
# 2. API ПЛАНОВ УРОКОВ
# ==========================================

class LessonPlanViewSet(viewsets.ReadOnlyModelViewSet):
    # Оставляем только активные уроки. Используем prefetch_related для оптимизации БД.
    queryset = LessonPlan.objects.filter(is_active=True).prefetch_related('tags', 'school_classes')
    serializer_class = LessonPlanSerializer
    lookup_field = 'slug' # <-- Уроки тоже ищем по слагу (например, /api/lessons/vvedenie-v-python/)

    # Эта функция позволяет фильтровать данные в URL
    def get_queryset(self):
        queryset = super().get_queryset()
        
        # Фильтр по теме (?topic=slug_темы)
        topic_slug = self.request.query_params.get('topic', None)
        if topic_slug:
            queryset = queryset.filter(topic__slug=topic_slug)
            
        # Фильтр по классу (?school_class=slug_класса)
        school_class_slug = self.request.query_params.get('school_class', None)
        if school_class_slug:
            queryset = queryset.filter(school_classes__slug=school_class_slug)
            
        # Фильтр по сложности (?difficulty=slug)
        difficulty_slug = self.request.query_params.get('difficulty', None)
        if difficulty_slug:
            queryset = queryset.filter(difficulty__slug=difficulty_slug)

        return queryset