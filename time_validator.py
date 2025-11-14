import re
import requests
from typing import List
import os


class TimeValidator:
   # Класс для проверки и поиска времени в формате ЧЧ:ММ:СС


    def __init__(self):
        # Регулярное выражение для времени в формате ЧЧ:ММ:СС
        self.time_pattern = r'\b(?:[01][0-9]|2[0-3]):(?:[0-5][0-9]):(?:[0-5][0-9])\b'
        self.compiled_pattern = re.compile(self.time_pattern)


    def validate_time(self, time_str: str) -> bool:
        # Проверяет, является ли строка корректным временем в формате ЧЧ:ММ:СС
        return bool(self.compiled_pattern.fullmatch(time_str))


    def find_times_in_text(self, text: str) -> List[str]:
        # Находит все корректные времена в тексте
        return self.compiled_pattern.findall(text)


    def find_times_on_webpage(self, url: str) -> List[str]:
        # Находит все корректные времена на веб-странице по URL
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            return self.find_times_in_text(response.text)
        except requests.RequestException as e:
            print(f"Ошибка при загрузке страницы: {e}")
            return []


    def find_times_in_file(self, file_path: str) -> List[str]:
        # Находит все корректные времена в файле
        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                content = file.read()
                return self.find_times_in_text(content)
        except FileNotFoundError:
            print(f"Файл {file_path} не найден")
            return []
        except Exception as e:
            print(f"Ошибка при чтении файла: {e}")
            return []