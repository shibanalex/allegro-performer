"""Реестр экстракторов признаков и сборка матрицы ``X``.

Этап 1 — текущий цикл.
См. ``docs/algorithms/basis-functions.md`` и ``docs/research-question.md``.
"""

from __future__ import annotations

from collections.abc import Sequence
from typing import Any, Protocol


class FeatureExtractor(Protocol):
    """Протокол одного экстрактора признаков (аналог basis functions)."""

    name: str

    def __call__(self, score: Any, note_array: Any) -> Any:
        """Возвращает столбец(цы) признаков для всех нот в ``note_array``."""


def build_feature_matrix(
    score: Any,
    note_array: Any,
    feature_names: Sequence[str],
) -> tuple[Any, list[str]]:
    """Собирает матрицу признаков ``X`` формы ``(n_notes, n_features)`` и имена столбцов.

    Важно: нормализация признаков должна обучаться только на ``train``-разбиении
    во избежание утечки данных.

    Args:
        score: Объект партитуры.
        note_array: Массив нот партитуры длины ``n_notes``.
        feature_names: Упорядоченный список имён признаков из конфига эксперимента.

    Returns:
        Кортеж ``(X, column_names)``.
    """
    raise NotImplementedError(
        "TODO(Алексей): реализовать сборку матрицы признаков для Baseline A и модели B "
        "(см. docs/algorithms/basis-functions.md)."
    )
