"""Извлечение целевых исполнительских параметров из выравненных пар.

Этап 1 — текущий цикл.
См. ``docs/algorithms/performance-codec.md`` и ``docs/week-01.md`` (День 4).
"""

from __future__ import annotations

from typing import Any


def extract_performance_targets(
    score_note_array: Any,
    performance_note_array: Any,
    alignment: list[dict[str, Any]],
) -> dict[str, Any]:
    """Извлекает целевые переменные для обучения моделей EPR.

    Ожидаемые цели и единицы измерения:
        - ``velocity``: MIDI velocity (0..127).
        - ``local_tempo``: локальный темп (BPM или ``log_tempo``).
        - ``onset_residual_ms``: отклонение начала ноты (мс).
        - ``duration_ratio``: отношение исполненной длительности к нотной (или log ratio).

    Args:
        score_note_array: Массив нот партитуры (beats).
        performance_note_array: Массив нот исполнения (seconds).
        alignment: Соответствия нот партитуры и исполнения.

    Returns:
        Словарь ``{имя_цели: массив_длины_N}`` и маска валидности.
    """
    raise NotImplementedError(
        "TODO(Алексей): извлечь цели исполнения из выравненных пар Vienna 4x22 "
        "(см. docs/algorithms/performance-codec.md)."
    )
