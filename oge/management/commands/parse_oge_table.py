import re
import os
from bs4 import BeautifulSoup
from django.core.management.base import BaseCommand
from oge.models import TaskOge, TaskNumberOge

class Command(BaseCommand):
    help = 'Парсит задачи ОГЭ с таблицами (6-е задание)'

    def add_arguments(self, parser):
        parser.add_argument('--file', type=str, default='tbodytr.txt', help='Имя файла с HTML')
        parser.add_argument('--num', type=int, default=6, help='Номер задания ОГЭ')

    def handle(self, *args, **kwargs):
        file_path = kwargs['file']
        OGE_TASK_NUMBER = kwargs['num']
        
        if not os.path.exists(file_path):
            self.stderr.write(self.style.ERROR(f'Файл {file_path} не найден!'))
            return

        with open(file_path, 'r', encoding='utf-8') as f:
            html_content = f.read()

        soup = BeautifulSoup(html_content, 'html.parser')

        task_num, _ = TaskNumberOge.objects.get_or_create(
            number=OGE_TASK_NUMBER, 
            defaults={'tema': f'Задание {OGE_TASK_NUMBER} ОГЭ'}
        )

        count = 0
        # Ищем все строки таблицы
        for row in soup.find_all('tr'):
            topic_cell = row.find('td', class_='topicview')
            if not topic_cell:
                continue

            js_code = str(topic_cell)

            # 1. Ищем ID задачи
            num_match = re.search(r'\(№\s*(?:&nbsp;)?\s*(\d+)\)', js_code)
            if not num_match:
                continue
            task_id = int(num_match.group(1))

            # 2. Вытаскиваем весь текст из ячейки (включая HTML таблицы)
            text_match = re.search(r"document\.write\(\s*changeImageFilePath\(['\"](.*?)['\"]\)\s*\);", js_code, re.DOTALL)
            if not text_match:
                continue
            raw_text = text_match.group(1)

            # 3. ОЧИСТКА: заменяем HTML-теги на переносы строк
            raw_text = re.sub(r'<br\s*/?>', '\n', raw_text, flags=re.IGNORECASE)
            
            # Обрабатываем таблицу с кодом (заменяем теги таблицы на пробелы/переносы, чтобы код не слипался)
            raw_text = re.sub(r'</td>', '\n', raw_text)
            raw_text = re.sub(r'<td[^>]*>', '\n--- Код ---\n', raw_text)
            raw_text = re.sub(r'</tr>', '\n', raw_text)
            raw_text = re.sub(r'<tr[^>]*>', '\n', raw_text)
            raw_text = re.sub(r'</table>', '\n', raw_text)
            raw_text = re.sub(r'<table[^>]*>', '\n', raw_text)
            raw_text = re.sub(r'<th[^>]*>', '\n', raw_text)
            raw_text = re.sub(r'</th>', '\n', raw_text)
            raw_text = re.sub(r'<pre[^>]*>', '\n', raw_text)
            raw_text = re.sub(r'</pre>', '\n', raw_text)

            # Удаляем оставшиеся HTML-теги (например, <i>, <b>, <sup>)
            raw_text = re.sub(r'<[^>]+>', '', raw_text)

            # Убираем лишние пробелы и пустые строки
            clean_text = '\n'.join([line.strip() for line in raw_text.split('\n')])
            clean_text = re.sub(r'\n{3,}', '\n\n', clean_text)
            clean_text = clean_text.strip()

            # 4. Ответ (в следующей строке)
            answer = ''
            answer_row = row.find_next_sibling('tr')
            if answer_row and answer_row.find('td', class_='answer'):
                ans_div = answer_row.find('div', class_='hidedata')
                if ans_div:
                    ans_html = str(ans_div)
                    ans_match = re.search(r"changeImageFilePath\(\s*['\"](.*?)['\"]\s*\)", ans_html, re.DOTALL)
                    if ans_match:
                        answer = ans_match.group(1).strip()

            # 5. СОХРАНЕНИЕ
            task, created = TaskOge.objects.get_or_create(
                external_id=task_id,
                defaults={
                    'task_numbers': task_num,
                    'text': clean_text,
                    'answer': answer,
                }
            )

            if created:
                count += 1
                self.stdout.write(self.style.SUCCESS(f'Сохранена задача №{task_id} (Ответ: {answer})'))
            else:
                self.stdout.write(f'Пропуск №{task_id} (уже есть)')

        self.stdout.write(self.style.SUCCESS(f'\nГотово! Добавлено: {count}'))