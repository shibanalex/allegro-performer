"""Ансамблевый координатор (Virtual Conductor) для нескольких партий.

Этап 1b+/2+ — НЕ реализовывать до go/no-go после фортепианного MVP.
См. ``docs/strings-ensemble.md`` и ``docs/roadmap.md``.
"""

from __future__ import annotations

from typing import Any

from allegro_performer.performance.ir import PerformanceIR, TempoPlan


class EnsembleCoordinator:
    """Согласование общего темпа, динамики, передачи мотивов и баланса между голосами."""

    def plan_ensemble_tempo(self, part_scores: dict[str, Any]) -> TempoPlan:
        """Строит общий темповый план для ансамбля."""
        raise NotImplementedError(
            "TODO(Алексей, Этап 2+): не реализовывать до завершения фортепианного MVP "
            "(см. docs/strings-ensemble.md)."
        )

    def coordinate(
        self,
        part_performances: dict[str, PerformanceIR],
        tempo_plan: TempoPlan,
    ) -> dict[str, PerformanceIR]:
        """Согласует динамику, атаки и баланс партий в общем музыкальном времени."""
        raise NotImplementedError(
            "TODO(Алексей, Этап 2+): межголосовой контекст и баланс ансамбля."
        )
