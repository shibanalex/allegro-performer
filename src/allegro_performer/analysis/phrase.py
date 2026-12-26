"""Фразовые и каденционные признаки партитуры.

Этап 1 — текущий цикл (подключается после Baseline A, Недели 5–6).
Не выдавать эвристику за строгий анализ Шенкера или Каплина (см. docs/curriculum.md).
"""

from __future__ import annotations

from typing import Any


def compute_phrase_features(score: Any, note_array: Any) -> dict[str, Any]:
    """Вычисляет позицию во фразе и близость к каденции для каждой ноты.

    Args:
        score: Объект партитуры.
        note_array: Массив нот партитуры (единицы: beats).

    Returns:
        Словарь ``{имя_признака: массив_длины_N}`` (например, ``phrase_position`` в [0, 1],
        ``cadence_proximity`` в beats или нормированной шкале).
    """
    raise NotImplementedError(
        "TODO(Алексей): разметить 5–10 контрольных фрагментов и реализовать фразовые признаки "
        "(см. docs/roadmap.md, Недели 5–6)."
    )
