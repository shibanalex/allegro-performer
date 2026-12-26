"""Загрузка партитур, исполнительских MIDI и Match-файлов через Partitura.

Этап 1 — текущий цикл.
См. ``docs/week-01.md`` (Дни 2–3) и ``docs/tools.md``.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any


def load_score(path: Path) -> Any:
    """Загружает партитуру (MusicXML / MEI / Kern) с помощью ``partitura.load_score``.

    Не писать собственный парсер MusicXML (см. ``docs/week-01.md``, День 2).

    Args:
        path: Путь к файлу партитуры (или директории датасета).

    Returns:
        Объект партитуры Partitura (``Score`` / ``Part``).
    """
    raise NotImplementedError(
        "TODO(Алексей): загрузить партитуру через partitura.load_score "
        "(см. docs/week-01.md, День 2)."
    )


def load_performance_midi(path: Path) -> Any:
    """Загружает исполнительский MIDI-файл через ``partitura.load_performance_midi``.

    Args:
        path: Путь к ``.mid`` / ``.midi`` файлу исполнения.

    Returns:
        Объект ``Performance`` библиотеки Partitura.
    """
    raise NotImplementedError(
        "TODO(Алексей): загрузить исполнение через partitura.load_performance_midi."
    )


def load_match(path: Path) -> tuple[Any, Any, list[dict[str, Any]]]:
    """Загружает Match-файл Vienna 4x22 через ``partitura.load_match``.

    Args:
        path: Путь к ``.match`` файлу.

    Returns:
        Кортеж ``(performance, alignment, score)`` в формате Partitura.
    """
    raise NotImplementedError(
        "TODO(Алексей): загрузить Match-файл и проверить соответствия нот (День 2–4)."
    )
