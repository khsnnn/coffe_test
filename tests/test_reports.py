import pytest
from coffee_report.reports import MedianCoffeeReport

def test_median_coffee_report(sample_csv_data):
    report = MedianCoffeeReport()
    result = report.generate(sample_csv_data)
    # Ожидаем: Иван -> median(600,700)=650, Петр -> median(400,500)=450, Мария -> 200
    expected = [
        ("Иван", 650.0),
        ("Петр", 450.0),
        ("Мария", 200.0),
    ]
    assert result == expected

def test_median_coffee_report_empty():
    report = MedianCoffeeReport()
    result = report.generate([])
    assert result == []
