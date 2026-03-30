import pytest
import tempfile
import csv

@pytest.fixture
def sample_csv_data():
    """Возвращает список записей для тестов."""
    return [
        {"student": "Иван", "coffee_spent": 600, "date": "2024-01-01"},
        {"student": "Иван", "coffee_spent": 700, "date": "2024-01-02"},
        {"student": "Петр", "coffee_spent": 400, "date": "2024-01-01"},
        {"student": "Петр", "coffee_spent": 500, "date": "2024-01-02"},
        {"student": "Мария", "coffee_spent": 200, "date": "2024-01-01"},
    ]

@pytest.fixture
def temp_csv_file(tmp_path, sample_csv_data):
    """Создаёт временный CSV-файл с данными и возвращает путь."""
    file_path = tmp_path / "test.csv"
    with open(file_path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=sample_csv_data[0].keys())
        writer.writeheader()
        writer.writerows(sample_csv_data)
    return str(file_path)
