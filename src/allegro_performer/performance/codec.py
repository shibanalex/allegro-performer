"""Обратимое кодирование и декодирование параметров исполнения (Performance Codec).

Этап 1 — текущий цикл.
См. ``docs/algorithms/performance-codec.md`` и Partitura ``performance_codec``.
"""

from __future__ import annotations

from typing import Any

from allegro_performer.performance.ir import PerformanceIR


def encode_performance(
    score_note_array: Any,
    performance_note_array: Any,
    alignment: list[dict[str, Any]],
) -> dict[str, Any]:
    """Кодирует пару (партитура, исполнение) в относительные исполнительские параметры.

    Args:
        score_note_array: Массив нот партитуры (beats).
        performance_note_array: Массив нот исполнения (seconds).
        alignment: Выравнивание нот.

    Returns:
        Словарь закодированных параметров (beat period / tempo, timing, articulation, velocity).
    """
    raise NotImplementedError(
        "TODO(Алексей): изучить и реализовать/адаптировать performance codec "
        "(см. docs/algorithms/performance-codec.md)."
    )


def decode_performance(
    score_note_array: Any,
    predictions: dict[str, Any],
    work_id: str,
    performance_id: str,
) -> PerformanceIR:
    """Восстанавливает ``PerformanceIR`` (в секундах и MIDI velocity) из предсказаний модели.

    Высоты, порядок и состав голосов партитуры сохраняются без изменений.

    Args:
        score_note_array: Исходный массив нот партитуры.
        predictions: Словарь предсказанных исполнительских параметров.
        work_id: Идентификатор произведения.
        performance_id: Идентификатор запуска / модели.

    Returns:
        Объект ``PerformanceIR``, готовый к проверке инвариантов и экспорту MIDI.
    """
    raise NotImplementedError(
        "TODO(Алексей): реализовать декодирование предсказаний в PerformanceIR."
    )
