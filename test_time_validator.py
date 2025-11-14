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