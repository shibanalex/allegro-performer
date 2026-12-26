"""Линейная и ridge-регрессия (Baseline A и структурная модель B).

Этап 1 — текущий цикл.
См. ``docs/algorithms/ridge-regression.md`` и ``docs/research-question.md``.
"""

from __future__ import annotations

from typing import Any


class RidgePerformanceModel:
    """Регуляризованная линейная регрессия (L2 / ridge) для предсказания параметров исполнения.

    Рекомендуется сначала написать учебный вариант с закрытой формулой на NumPy
    для понимания регуляризации, затем сопоставить со ``sklearn.linear_model.Ridge``.
    """

    def __init__(self, alpha: float = 1.0) -> None:
        self.alpha = alpha

    def fit(self, features: Any, targets: Any) -> RidgePerformanceModel:
        """Обучает веса модели на ``train``-признаках (нормализация — строго по ``train``)."""
        raise NotImplementedError(
            "TODO(Алексей): реализовать обучение ridge-регрессии "
            "(см. docs/algorithms/ridge-regression.md)."
        )

    def predict(self, features: Any) -> Any:
        """Предсказывает целевые параметры исполнения."""
        raise NotImplementedError(
            "TODO(Алексей): реализовать предсказание ridge-регрессии."
        )
