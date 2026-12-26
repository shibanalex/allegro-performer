"""Экспорт ``PerformanceIR`` в выразительный MIDI-файл.

Этап 1 — текущий цикл.
"""

from __future__ import annotations

from pathlib import Path

from allegro_performer.performance.ir import PerformanceIR


def export_performance_to_midi(
    performance: PerformanceIR,
    output_path: Path,
    ticks_per_beat: int = 480,
) -> Path:
    """Сохраняет ``PerformanceIR`` в стандартный SMF (MIDI) через ``mido``.

    Включает карту темпа, нотные события (velocity, onset/offset) и педальные CC.

    Args:
        performance: Объект ``PerformanceIR``.
        output_path: Целевой путь ``.mid`` (не коммитить в git).
        ticks_per_beat: Разрешение MIDI-тика на четвертную долю.

    Returns:
        Путь к сохранённому MIDI-файлу.
    """
    raise NotImplementedError(
        "TODO(Алексей): реализовать экспорт PerformanceIR в expressive MIDI "
        "(см. docs/week-01.md, День 6)."
    )
