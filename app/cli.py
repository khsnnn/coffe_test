#!/usr/bin/env python3
import argparse
import sys
from tabulate import tabulate

from utils import read_csv_files
from reports import MedianCoffeeReport

# Регистрируем доступные отчёты
AVAILABLE_REPORTS = {
    "median-coffee": MedianCoffeeReport,
}

def main():
    parser = argparse.ArgumentParser(description="Формирование отчётов по данным студентов")
    parser.add_argument("--files", nargs="+", required=True,
                        help="Пути к CSV-файлам с данными")
    parser.add_argument("--report", required=True,
                        help="Название отчёта (например, median-coffee)")

    args = parser.parse_args()

    # Проверяем существование файлов
    for f in args.files:
        try:
            open(f).close()
        except FileNotFoundError:
            print(f"Ошибка: файл '{f}' не найден.", file=sys.stderr)
            sys.exit(1)

    # Проверяем, существует ли запрошенный отчёт
    if args.report not in AVAILABLE_REPORTS:
        print(f"Ошибка: неизвестный отчёт '{args.report}'. "
              f"Доступные: {list(AVAILABLE_REPORTS.keys())}", file=sys.stderr)
        sys.exit(1)

    # Читаем данные
    try:
        data = read_csv_files(args.files)
    except Exception as e:
        print(f"Ошибка при чтении файлов: {e}", file=sys.stderr)
        sys.exit(1)

    # Создаём отчёт
    report_class = AVAILABLE_REPORTS[args.report]
    report = report_class()
    results = report.generate(data)

    # Формируем таблицу
    headers = ["student", args.report]
    table = [(student, value) for student, value in results]
    print(tabulate(table, headers=headers, tablefmt="pipe"))

if __name__ == "__main__":
    main()
