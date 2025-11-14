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