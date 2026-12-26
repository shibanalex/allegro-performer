"""Адаптер SWAM Solo Strings v3.12.4 (через yabridge / wine-staging 9.21).

Этап 1b+/2+ — НЕ реализовывать до go/no-go после фортепианного MVP.

Обязательные ловушки SWAM (см. ``docs/audio-stack.md``):
- ``CC1`` в SWAM — это ``vibratoDepth``, НЕ динамика! Динамика/смычок — ``CC11`` (Expression).
- Zero-CC11 Gate: без хотя бы одного события ``CC11`` свежий SWAM 3.12.4 молчит (-240 dBFS).
- Изолированный рантейм: ``wine-9.21-staging-amd64`` (системный wine-11.22 ломает SWAM).
- Для сухого выхода под внешний реверб: ``roomEnabled=0.0``, ``reverbMix=0.0``,
  ``earlyReflectionGain=0.0`` и отключить ``CC90 -> reverbMix``.
"""

from __future__ import annotations

from pathlib import Path


class SwamRenderer:
    """Адаптер преобразования Performance IR / MIDI с непрерывными кривыми в SWAM 3."""

    name = "swam"

    def render(self, midi_path: Path, output_wav: Path, sample_rate: int = 44100) -> Path:
        """Заглушка рендера SWAM (см. ``~/.local/share/swam/prepare_full_violin.py``)."""
        raise NotImplementedError(
            "TODO(Алексей, Этап 1b+): не реализовывать до go/no-go после фортепианного MVP. "
            "Учитывать ловушки CC1/CC11 и Zero-CC11 Gate (docs/audio-stack.md)."
        )
