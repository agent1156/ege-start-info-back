import re
import os
import requests
from bs4 import BeautifulSoup
from django.core.management.base import BaseCommand
from django.core.files.base import ContentFile
from oge.models import TaskOge, TaskNumberOge

class Command(BaseCommand):
    help = 'Парсит задачи ОГЭ из локального файла'

    def add_arguments(self, parser):
        # Добавляем аргументы командной строки
        parser.add_argument('--file', type=str, default='tbodytr.txt', help='Имя файла с HTML (по умолчанию: tbodytr.txt)')
        parser.add_argument('--num', type=int, default=1, help='Номер задания ОГЭ (по умолчанию: 1)')

    def handle(self, *args, **kwargs):
        file_path = kwargs['file']
        OGE_TASK_NUMBER = kwargs['num']
        
        if not os.path.exists(file_path):
            self.stderr.write(self.style.ERROR(f'Файл {file_path} не найден!'))
            return

        self.stdout.write(f"Чтение файла {file_path} для Задания №{OGE_TASK_NUMBER}...")
        with open(file_path, 'r', encoding='utf-8') as f:
            html_content = f.read()

        soup = BeautifulSoup(html_content, 'html.parser')

        # Создаем или получаем номер задания из базы
        task_num, _ = TaskNumberOge.objects.get_or_create(
            number=OGE_TASK_NUMBER, 
            defaults={'tema': f'Задание {OGE_TASK_NUMBER} ОГЭ'}
        )

        base_images = 'https://kpolyakov.spb.ru/cms/images/'
        
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
            'Referer': 'https://kpolyakov.spb.ru/school/oge.htm',
        }

        count = 0
        for row in soup.find_all('tr'):
            topic_cell = row.find('td', class_='topicview')
            if not topic_cell:
                continue

            js_code = str(topic_cell)

            # 1. Номер задачи
            num_match = re.search(r'\(№\s*(?:&nbsp;)?\s*(\d+)\)', js_code)
            if not num_match:
                continue
            task_id = int(num_match.group(1))

            # 2. Текст задачи
            text_match = re.search(r"document\.write\(\s*changeImageFilePath\(['\"](.*?)['\"]\)\s*\);", js_code, re.DOTALL)
            if not text_match:
                continue
            raw_text = text_match.group(1)

            # 3. КАРТИНКА
            image_url = ''
            img_match = re.search(r'<img\s+src=["\']([^"\']+\.(?:gif|png|jpg|jpeg))["\']', raw_text, re.IGNORECASE)
            if img_match:
                src = img_match.group(1)
                filename = src.rsplit('/', 1)[-1]
                image_url = base_images + filename
                raw_text = raw_text.replace(img_match.group(0), '').strip()

            # 4. ОЧИСТКА ТЕКСТА
            raw_text = re.sub(r'<br\s*/?>', '\n', raw_text, flags=re.IGNORECASE)
            raw_text = re.sub(r'<pre[^>]*>', '\n', raw_text, flags=re.IGNORECASE)
            raw_text = re.sub(r'</pre>', '\n', raw_text, flags=re.IGNORECASE)
            
            soup_text = BeautifulSoup(raw_text, 'html.parser')
            clean_text = soup_text.get_text(separator='')
            
            clean_text = re.sub(r'\n{3,}', '\n\n', clean_text)
            clean_text = '\n'.join([line.strip() for line in clean_text.split('\n')])
            clean_text = clean_text.strip()

            # 5. Ответ
            answer = ''
            answer_row = row.find_next_sibling('tr')
            if answer_row and answer_row.find('td', class_='answer'):
                ans_div = answer_row.find('div', class_='hidedata')
                if ans_div:
                    ans_html = str(ans_div)
                    ans_match = re.search(r"changeImageFilePath\(\s*['\"](.*?)['\"]\s*\)", ans_html, re.DOTALL)
                    if ans_match:
                        answer = ans_match.group(1).strip()

            # 6. СОХРАНЕНИЕ
            task, created = TaskOge.objects.get_or_create(
                external_id=task_id,
                defaults={
                    'task_numbers': task_num,
                    'text': clean_text,
                    'answer': answer,
                    'image_url': image_url,
                }
            )

            if created:
                count += 1
                
                # 7. СКАЧИВАНИЕ КАРТИНКИ
                if image_url:
                    try:
                        self.stdout.write(f"  -> Скачиваю картинку: {image_url}")
                        img_resp = requests.get(image_url, headers=headers, timeout=10)
                        img_resp.raise_for_status()
                        
                        filename = image_url.rsplit('/', 1)[-1]
                        task.image.save(filename, ContentFile(img_resp.content), save=True)
                        self.stdout.write(self.style.SUCCESS(f'  -> Картинка {filename} сохранена'))
                    except Exception as e:
                        self.stderr.write(f'  -> Ошибка скачивания картинки: {e}')

                self.stdout.write(self.style.SUCCESS(f'Сохранена задача №{task_id} (Ответ: {answer})'))
            else:
                self.stdout.write(f'Пропуск №{task_id} (уже есть)')

        self.stdout.write(self.style.SUCCESS(f'\nГотово! Добавлено: {count}'))