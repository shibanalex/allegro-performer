"""Разбиение данных по произведениям и проверка отсутствия утечек.

Этап 1 — текущий цикл.
См. ``docs/research-question.md`` и ``docs/algorithms/statistics-reporting.md``.
"""

from __future__ import annotations

from collections.abc import Iterable, Mapping
from dataclasses import dataclass


@dataclass(frozen=True)
class PieceSplit:
    """Одно разбиение на train / validation / test по идентификаторам произведений.

    Все редакции, версии с/без повторов и близкие дубликаты одного произведения
    должны быть объединены в одну группу (``group_id``) до разбиения.
    """

    split_name: str
    train_ids: tuple[str, ...]
    val_ids: tuple[str, ...]
    test_ids: tuple[str, ...]


def make_piece_splits(
    piece_groups: Mapping[str, str],
    strategy: str = "leave_one_piece_out",
    seed: int = 42,
) -> list[PieceSplit]:
    """Строит разбиения строго по группам произведений (не по нотам и не по исполнениям).

    Args:
        piece_groups: Отображение ``{performance_id: work_group_id}``.
        strategy: Схема разбиения (для Vienna 4x22: ``leave_one_piece_out``).
        seed: Зерно генератора случайных чисел для воспроизводимости.

    Returns:
        Список объектов ``PieceSplit``.
    """
    raise NotImplementedError(
        "TODO(Алексей): реализовать разбиение по группам произведений "
        "(см. docs/research-question.md)."
    )


def assert_no_piece_leakage(
    splits: Iterable[PieceSplit],
    piece_groups: Mapping[str, str],
) -> None:
    """Проверяет, что ни одна группа произведений не попадает одновременно в train/val/test.

    Args:
        splits: Проверяемые разбиения.
        piece_groups: Отображение ``{performance_id: work_group_id}``.

    Raises:
        AssertionError / ValueError: При обнаружении утечки между выборками.
    """
    raise NotImplementedError(
        "TODO(Алексей): реализовать проверку отсутствия утечек между train/val/test."
    )
