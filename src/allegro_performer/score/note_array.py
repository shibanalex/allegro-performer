"""Извлечение структурированного массива нот из партитуры.

Этап 1 — текущий цикл.
См. ``docs/week-01.md`` (День 3): различия между beat, quarter, div и second.
"""

from __future__ import annotations

from typing import Any


def extract_score_note_array(score: Any) -> Any:
    """Возвращает массив нот партитуры: pitch, onset_beat, duration_beat, voice, id.

    Единицы измерения:
        - ``pitch``: MIDI-высота (0..127).
        - ``onset_beat``, ``duration_beat``: партитурные доли (quarter beats).
        - ``voice``: номер голоса (если доступен в исходной партитуре).
        - ``id``: устойчивый идентификатор ноты для проверки сохранения партитуры.

    Args:
        score: Объект партитуры, возвращённый ``load_score``.

    Returns:
        Структурированный массив NumPy (``score.note_array(...)`` в Partitura).
    """
    raise NotImplementedError(
        "TODO(Алексей): извлечь массив нот и явно задокументировать разницу "
        "beat / quarter / div / second (см. docs/week-01.md, День 3)."
    )
