"""Простой темповый план для сольного этапа (Этап 1).

Этап 1 — текущий цикл.
"""

from __future__ import annotations

from typing import Any

from allegro_performer.performance.ir import TempoPlan


def build_tempo_plan(
    score_note_array: Any,
    local_tempo_bpm: Any,
) -> TempoPlan:
    """Преобразует предсказания локального темпа по нотам/долям в единый ``TempoPlan``.

    Args:
        score_note_array: Массив нот партитуры (единицы: beats).
        local_tempo_bpm: Предсказанный локальный темп (BPM) на долю или ноту.

    Returns:
        Объект ``TempoPlan`` с монотонными ``onset_beat``.
    """
    raise NotImplementedError(
        "TODO(Алексей): реализовать построение общей карты темпа для фортепиано."
    )
