from abc import ABC, abstractmethod
from statistics import median
from typing import List, Dict, Any, Tuple

class Report(ABC):
    """Абстрактный базовый класс для всех отчётов."""

    @abstractmethod
    def generate(self, data: List[Dict[str, Any]]) -> List[Tuple[str, float]]:
        """
        Принимает список записей (словарей) и возвращает список кортежей
        (имя_студента, значение_метрики), отсортированный по убыванию значения.
        """
        pass

    @abstractmethod
    def name(self) -> str:
        """Возвращает имя отчёта (соответствует параметру --report)."""
        pass

class MedianCoffeeReport(Report):
    """Отчёт: медиана трат на кофе по каждому студенту."""

    def name(self) -> str:
        return "median-coffee"

    def generate(self, data: List[Dict[str, Any]]) -> List[Tuple[str, float]]:
        # Группируем траты по студенту
        student_spends = {}
        for row in data:
            student = row['student']
            coffee = row['coffee_spent']
            student_spends.setdefault(student, []).append(coffee)

        # Вычисляем медиану для каждого студента
        results = []
        for student, spends in student_spends.items():
            med = median(spends)
            results.append((student, med))

        # Сортируем по убыванию медианы
        results.sort(key=lambda x: x[1], reverse=True)
        return results
