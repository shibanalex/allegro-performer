"""Адаптер Cinematic Studio Solo Strings (CSSS, уже приобретена).

Этап 1b+/2+ — НЕ реализовывать до go/no-go после фортепианного MVP.

Примечание (см. ``docs/strings-ensemble.md``):
- Измерить фактические задержки конкретных артикуляций и legato-переходов
  (в обсуждении отмечалась возможность порядка ~250 мс) и компенсировать их
  по результатам замера, а не вслепую.
"""

from __future__ import annotations

from pathlib import Path


class CsssRenderer:
    """Адаптер маппинга Performance IR в keyswitches/CC/компенсацию задержек CSSS."""

    name = "csss"

    def __init__(self, legato_latency_ms: float | None = None) -> None:
        self.legato_latency_ms = legato_latency_ms

    def render(self, midi_path: Path, output_wav: Path, sample_rate: int = 44100) -> Path:
        """Заглушка рендера CSSS (Этап 1b+)."""
        raise NotImplementedError(
            "TODO(Алексей, Этап 1b+): не реализовывать до go/no-go после фортепианного MVP. "
            "Сначала измерить реальные задержки переходов CSSS (docs/strings-ensemble.md)."
        )
