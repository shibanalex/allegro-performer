"""Базовый протокол адаптера внешнего аудиорендерера.

Этап 1 — текущий цикл.
При сравнении моделей EPR всегда фиксировать один и тот же рендерер и громкость фрагмента.
"""

from __future__ import annotations

from pathlib import Path
from typing import Protocol


class AudioRenderer(Protocol):
    """Интерфейс преобразования expressive MIDI в аудиофайл WAV."""

    name: str

    def render(self, midi_path: Path, output_wav: Path, sample_rate: int = 44100) -> Path:
        """Рендерит ``midi_path`` в ``output_wav`` и возвращает путь к WAV."""
