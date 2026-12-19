from django.db import models
from django.utils.text import slugify
from pytils.translit import slugify as ru_slugify


class VideoLesson(models.Model):
    """Видеоурок для подготовки к ЕГЭ"""

    is_active = models.BooleanField(
        default=True,
        verbose_name='Активность',
        help_text='Если снять галочку, урок скроется с сайта'
    )

    title = models.CharField(
        max_length=255,
        verbose_name='Заголовок'
    )

    description = models.TextField(
        blank=True,
        default='',
        verbose_name='Описание'
    )

    order = models.PositiveSmallIntegerField(
        default=0,
        verbose_name='Сортировка',
        help_text='Чем меньше число, тем выше урок в списке'
    )

    video_code = models.TextField(
        verbose_name='Код для вставки видео',
        help_text='Вставьте HTML-код iframe (YouTube, VK, Rutube и т.д.)',
        blank=True,
        default=''
    )

    task_number = models.PositiveSmallIntegerField(
        verbose_name='Номер задания (1-27)',
        db_index=True,
        help_text='К какому заданию ЕГЭ относится урок'
    )

    slug = models.SlugField(
        max_length=255,
        unique=True,
        blank=True,
        verbose_name='Слаг (ЧПУ)'
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Дата создания'
    )

    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name='Дата изменения'
    )

    class Meta:
        verbose_name = 'Видеоурок'
        verbose_name_plural = 'Видеоуроки'
        ordering = ['order', 'task_number', '-created_at']

    def __str__(self):
        return f'Задание {self.task_number}: {self.title}'

    def save(self, *args, **kwargs):
        if not self.slug:
            base_text = self.title or f'video-{self.task_number}'
            transliterated = ru_slugify(base_text)
            self.slug = slugify(transliterated)
        super().save(*args, **kwargs)