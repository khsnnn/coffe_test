import pytest
from coffee_report.utils import read_csv_files

def test_read_csv_files(temp_csv_file):
    data = read_csv_files([temp_csv_file])
    assert len(data) == 5
    assert data[0]['student'] == 'Иван'
    assert data[0]['coffee_spent'] == 600
    assert isinstance(data[0]['coffee_spent'], int)
