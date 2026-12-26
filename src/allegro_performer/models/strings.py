"""Специализированная модель выразительного исполнения для смычковых инструментов.

Этап 1b+/2+ — НЕ реализовывать до go/no-go после фортепианного MVP.
См. ``docs/strings-ensemble.md`` и ``docs/algorithms/f0-vibrato.md``.
"""

from __future__ import annotations

from typing import Any


class StringsPerformanceModel:
    """Предсказание непрерывных смычковых кривых (громкость, F0, вибрато, атака/штрихи)."""

    def fit(self, features: Any, targets: Any) -> StringsPerformanceModel:
        """Обучает смычковую модель (не применяется к фортепиано)."""
        raise NotImplementedError(
            "TODO(Алексей, Этап 1b+): не реализовывать до go/no-go после фортепианного MVP."
        )

    def predict(self, features: Any) -> Any:
        """Предсказывает нотные события и непрерывные кривые для струнной партии."""
        raise NotImplementedError(
            "TODO(Алексей, Этап 1b+): предсказание параметров смычковых."
        )
