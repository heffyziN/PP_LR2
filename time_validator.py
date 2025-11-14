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
