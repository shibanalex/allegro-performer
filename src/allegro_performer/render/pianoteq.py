"""Адаптер рендеринга фортепиано через Pianoteq 9 (нативный Linux VST3 + pedalboard).

Этап 1 — текущий цикл. Основной рендерер фортепиано.
См. ``docs/audio-stack.md``.
"""

from __future__ import annotations

from pathlib import Path

DEFAULT_PIANOTEQ_VST3 = Path.home() / ".vst3" / "Pianoteq 9.vst3"


class PianoteqRenderer:
    """Рендерит MIDI-файл через VST3-плагин Pianoteq 9 с помощью библиотеки ``pedalboard``.

    Примечание: на машине установлен только плагин (без standalone). Тип лицензии
    (полная / trial) проверить вручную перед финальными демо.
    """

    name = "pianoteq"

    def __init__(self, vst3_path: Path | None = None, preset_path: Path | None = None) -> None:
        self.vst3_path = Path(vst3_path) if vst3_path is not None else DEFAULT_PIANOTEQ_VST3
        self.preset_path = preset_path

    def render(self, midi_path: Path, output_wav: Path, sample_rate: int = 44100) -> Path:
        """Офлайн-рендерит ``midi_path`` в WAV через ``pedalboard.load_plugin``."""
        raise NotImplementedError(
            "TODO(Алексей): реализовать офлайн-рендеринг MIDI через Pianoteq 9 VST3 "
            "и pedalboard (см. docs/audio-stack.md и docs/week-01.md, День 6)."
        )
