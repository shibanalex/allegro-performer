"""Резервный воспроизводимый рендерер фортепиано через FluidSynth + Salamander Grand Piano.

Этап 1 — текущий цикл.
См. ``docs/audio-stack.md``. Не использовать SF2 неясного происхождения для публикуемых примеров.
"""

from __future__ import annotations

from pathlib import Path


class FluidSynthRenderer:
    """Рендерит MIDI в WAV через ``fluidsynth`` / ``pyfluidsynth`` с открытым SF2 (CC-BY)."""

    name = "fluidsynth"

    def __init__(self, soundfont_path: Path | None = None) -> None:
        self.soundfont_path = Path(soundfont_path) if soundfont_path is not None else None

    def render(self, midi_path: Path, output_wav: Path, sample_rate: int = 44100) -> Path:
        """Рендерит ``midi_path`` в WAV с использованием ``Salamander Grand Piano`` (CC-BY)."""
        raise NotImplementedError(
            "TODO(Алексей): скачать Salamander Grand Piano (CC-BY) и реализовать рендер "
            "через FluidSynth / pyfluidsynth (см. docs/audio-stack.md)."
        )
