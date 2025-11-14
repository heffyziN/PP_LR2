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

def main():
   # Основная функция для пользовательского интерфейса
    validator = TimeValidator()

    print("=== Валидатор времени в формате ЧЧ:ММ:СС ===")
    print("1. Проверить отдельное время")
    print("2. Найти времена в тексте")
    print("3. Найти времена на веб-странице")
    print("4. Найти времена в файле")

    choice = input("\nВыберите опцию (1-4): ")

    if choice == '1':
        time_input = input("Введите время для проверки (ЧЧ:ММ:СС): ")
        if validator.validate_time(time_input):
            print(f"✅ '{time_input}' - корректное время")
        else:
            print(f"❌ '{time_input}' - некорректное время")

    elif choice == '2':
        text = input("Введите текст для поиска времен: ")
        times = validator.find_times_in_text(text)
        if times:
            print(f"Найдены времена: {times}")
        else:
            print("Времена не найдены")

    elif choice == '3':
        url = input("Введите URL веб-страницы: ")
        times = validator.find_times_on_webpage(url)
        if times:
            print(f"Найдены времена: {times}")
        else:
            print("Времена не найдены")

    elif choice == '4':
        file_path = input("Введите путь к файлу: ")
        times = validator.find_times_in_file(file_path)
        if times:
            print(f"Найдены времена: {times}")
        else:
            print("Времена не найдены")

    else:
        print("Неверный выбор")


if __name__ == "__main__":
    main()