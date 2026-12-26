"""Базовый протокол моделей выразительного исполнения.

Этап 1 — текущий цикл.
"""

from __future__ import annotations

from typing import Any, Protocol


class PerformanceModel(Protocol):
    """Минимальный интерфейс модели предсказания исполнительских параметров."""

    def fit(self, features: Any, targets: Any) -> PerformanceModel:
        """Обучает модель на матрице признаков ``train`` и целевых значениях."""

    def predict(self, features: Any) -> Any:
        """Возвращает предсказания в тех же единицах, что и ``targets``."""
