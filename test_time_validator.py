import unittest
import tempfile
import os

from time_validator import TimeValidator


class TestTimeValidator(unittest.TestCase):
    # Unit-тесты для валидатора времени

    def setUp(self):
        self.validator = TimeValidator()

    def test_valid_times(self):
        # Тестирование корректных времен
        valid_times = [
            "00:00:00", "12:30:45", "23:59:59",
            "01:05:30", "15:45:00", "09:09:09"
        ]

        for time_str in valid_times:
            with self.subTest(time=time_str):
                self.assertTrue(
                    self.validator.validate_time(time_str),
                    f"Время {time_str} должно быть валидным"
                )

    def test_invalid_times(self):
        # Тестирование некорректных времен
        invalid_times = [
            "24:00:00", "23:60:00", "23:59:60",
            "1:30:45", "01:5:45", "01:30:5",
            "01:30:45:00", "ab:cd:ef", "25:61:61",
            "12:30", "12:30:45:", ":12:30:45"
        ]

        for time_str in invalid_times:
            with self.subTest(time=time_str):
                self.assertFalse(
                    self.validator.validate_time(time_str),
                    f"Время {time_str} должно быть невалидным"
                )

    def test_find_times_in_text(self):
        # Тестирование поиска времен в тексте
        test_text = """
        Расписание на день:
        Завтрак в 08:30:00, обед в 13:15:30, ужин в 19:45:00.
        Встреча запланирована на 14:20:15.
        Неправильные времена: 24:00:00, 23:60:00, 12:5:30.
        """

        expected_times = ["08:30:00", "13:15:30", "19:45:00", "14:20:15"]
        found_times = self.validator.find_times_in_text(test_text)

        self.assertEqual(found_times, expected_times)

    def test_file_operations(self):
        # Тестирование работы с файлами
        test_content = """
        Лог событий:
        2024-01-01 10:30:00 - Система запущена
        2024-01-01 12:45:30 - Обновление завершено
        2024-01-01 18:20:15 - Резервное копирование
        """

        with tempfile.NamedTemporaryFile(mode='w', delete=False, encoding='utf-8') as f:
            f.write(test_content)
            temp_file_path = f.name

        try:
            found_times = self.validator.find_times_in_file(temp_file_path)
            expected_times = ["10:30:00", "12:45:30", "18:20:15"]
            self.assertEqual(found_times, expected_times)

        finally:
            if os.path.exists(temp_file_path):
                os.unlink(temp_file_path)

    def test_nonexistent_file(self):
        # Тестирование обработки несуществующего файла
        result = self.validator.find_times_in_file("nonexistent_file.txt")
        self.assertEqual(result, [])


if __name__ == '__main__':
    unittest.main()