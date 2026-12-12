from django.db import models
from django.utils.text import slugify
from pytils.translit import slugify as ru_slugify


class TaskNumberOge(models.Model):
    is_active = models.BooleanField(
        default=True,
        verbose_name="Активно",
        help_text="Если снять галочку, задание скроется с сайта"
    )
    title = models.CharField(
        max_length=255, blank=True, default='',
        verbose_name='Название задачи',
        help_text="Короткое название или заголовок условия"
    )
    orders = models.PositiveSmallIntegerField(
        default=0,
        verbose_name='Порядок сортировки',
        help_text='Чем меньше число, тем выше задание',
    )
    number = models.PositiveSmallIntegerField(
        unique=True,
        verbose_name='Номер задания (1-16)',
    )
    tema = models.CharField(
        max_length=255, blank=True, default='',
        verbose_name='Тема задания',
        help_text='Тема'
    )
    slug = models.SlugField(
        max_length=255, unique=True, blank=True,
        verbose_name="ЧПУ"
    )

    class Meta:
        verbose_name = "Номер задания"
        verbose_name_plural = 'Номера заданий (справочник)'
        ordering = ['orders', 'number']

    def __str__(self):
        if self.tema:
            return f'Задание {self.number}: {self.tema}'
        return f'Задание {self.number}'

    def save(self, *args, **kwargs):
        if not self.slug:
            base_text = self.tema if self.tema else f"zadanie-{self.number}"
            transliterated = ru_slugify(base_text)
            self.slug = slugify(transliterated)
        super().save(*args, **kwargs)


class TaskOge(models.Model):
    external_id = models.PositiveIntegerField(
        unique=True, 
        null=True, 
        blank=True, 
        db_index=True,
        verbose_name='ID на источнике'
    )
    is_active = models.BooleanField(
        default=True, verbose_name="Активно",
        help_text="Активность задачи"
    )
    task_numbers = models.ForeignKey(
        TaskNumberOge,
        on_delete=models.CASCADE,
        verbose_name="Номер задания"
    )
    image_url = models.URLField(
        max_length=500, blank=True, default='',
        verbose_name='Ссылка на картинку',
        help_text="Прямая ссылка на картинку"
    )
    text = models.TextField(verbose_name="Текст задачи")
    image = models.ImageField(
        upload_to='oge/files/',
        verbose_name='Прикрепленный файл (картинка)',
        blank=True, null=True,
        help_text="Схема, график, таблица"
    )
    answer = models.CharField(
        max_length=255, blank=True, default='',
        verbose_name="Ответ"
    )
    created_at = models.DateTimeField(
        auto_now_add=True, verbose_name="Дата добавления"
    )
    updated_at = models.DateTimeField(
        auto_now=True, verbose_name="Дата обновления"
    )

    class Meta:
        verbose_name = "Задача"
        verbose_name_plural = "База задач"
        ordering = ['task_numbers__number', '-created_at']

    def __str__(self):
        return f'Задача {self.task_numbers.number} (ID: {self.id})'