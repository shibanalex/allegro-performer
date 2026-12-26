"""Количественные метрики выразительного исполнения.

Этап 1 — текущий цикл.
См. ``docs/algorithms/evaluation-metrics.md`` и ``docs/algorithms/statistics-reporting.md``.
"""

from __future__ import annotations

from typing import Any


def compute_performance_metrics(
    y_true: dict[str, Any],
    y_pred: dict[str, Any],
    piece_ids: Any | None = None,
) -> dict[str, float]:
    """Считает ошибки по явно заданным единицам и агрегирует по произведениям.

    Не считать тысячи нот одного произведения независимыми наблюдениями:
    в отчёт выводить средние и разброс/интервалы по произведениям.

    Ожидаемые метрики:
        - onset/timing error (мс)
        - velocity MAE (единицы MIDI 0..127)
        - local tempo / log tempo error
        - duration_ratio / log duration ratio error
        - корреляции фразовых кривых

    Args:
        y_true: Эталонные цели человеческого исполнения.
        y_pred: Предсказанные моделью параметры.
        piece_ids: Идентификаторы произведений для корректной групповой агрегации.

    Returns:
        Словарь ``{имя_метрики: значение}``.
    """
    raise NotImplementedError(
        "TODO(Алексей): реализовать метрики и агрегацию по произведениям "
        "(см. docs/algorithms/evaluation-metrics.md)."
    )
