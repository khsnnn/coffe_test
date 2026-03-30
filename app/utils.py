import csv
from collections import defaultdict
from typing import List, Dict, Any

def read_csv_files(filenames: List[str]) -> List[Dict[str, Any]]:
    """
    Читает один или несколько CSV-файлов и возвращает список словарей с данными.
    Ожидается, что все файлы имеют одинаковую структуру столбцов.
    """
    data = []
    for filename in filenames:
        with open(filename, mode='r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                # Преобразуем coffee_spent в int для корректной медианы
                row['coffee_spent'] = int(row['coffee_spent'])
                data.append(row)
    return data
