from time_validator import TimeValidator


def demonstrate_functionality():
    # Демонстрация работы валидатора времени
    validator = TimeValidator()

    print("ДЕМОНСТРАЦИЯ РАБОТЫ ВАЛИДАТОРА ВРЕМЕНИ\n")

    # Тестирование отдельных времен
    test_times = ["12:30:45", "23:59:59", "24:00:00", "12:5:30", "ab:cd:ef"]

    print("1. Проверка отдельных времен:")
    for time_str in test_times:
        is_valid = validator.validate_time(time_str)
        status = "✅ ВАЛИДНО" if is_valid else "❌ НЕВАЛИДНО"
        print(f"   {time_str} -> {status}")

    # Тестирование поиска в тексте
    print("\n2. Поиск времен в тексте:")
    sample_text = """
    Расписание:
    - Подъем: 07:00:00
    - Завтрак: 08:30:00  
    - Обед: 13:15:30
    - Ужин: 19:45:00
    - Отбой: 23:00:00
    Некорректные: 24:00:00, 12:5:30
    """

    found_times = validator.find_times_in_text(sample_text)
    print(f"   Найдены времена: {found_times}")

    # Создание тестового файла
    print("\n3. Работа с файлом:")
    test_file_content = """
    Лог событий сервера:
    10:30:00 - Server started
    12:45:30 - Backup completed
    15:20:15 - User login
    18:00:00 - System update
    """

    with open('test_times.txt', 'w', encoding='utf-8') as f:
        f.write(test_file_content)

    file_times = validator.find_times_in_file('test_times.txt')
    print(f"   Времена в файле: {file_times}")

    # Очистка
    import os
    if os.path.exists('test_times.txt'):
        os.remove('test_times.txt')


if __name__ == "__main__":
    demonstrate_functionality()