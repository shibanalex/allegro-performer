"""Реестр корпусов данных с фиксацией источников, лицензий и этапов.

Этап 1 — текущий цикл. Автоматическая загрузка реализована только для ``vienna4x22``;
остальные корпуса перечислены как кандидаты (см. ``docs/datasets/``).
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class DatasetSpec:
    """Метаданные датасета в реестре проекта.

    Attributes:
        name: Короткий идентификатор датасета.
        url: Официальный адрес репозитория или страницы датасета.
        commit: Зафиксированный git-коммит для воспроизводимой загрузки (если применим).
        license: Лицензия (или ``[НЕ ПРОВЕРЕНО]`` до юридического аудита).
        stage: Этап дорожной карты, к которому относится корпус.
        downloadable: Поддерживается ли автоматическое клонирование через ``allegro fetch``.
        notes: Краткие ограничения и примечания.
    """

    name: str
    url: str
    commit: str | None
    license: str
    stage: str
    downloadable: bool
    notes: str


DATASETS: dict[str, DatasetSpec] = {
    "vienna4x22": DatasetSpec(
        name="vienna4x22",
        url="https://github.com/CPJKU/vienna4x22.git",
        commit="1033ade0899bfd03a89f370c9ad5d8443ddccd3e",
        license="CC-BY-4.0",
        stage="1",
        downloadable=True,
        notes="4 классических фрагмента × 22 исполнения (~21 МБ); учебный корпус для Дней 2–7.",
    ),
    "asap": DatasetSpec(
        name="asap",
        url="https://github.com/fosfrancesco/asap-dataset",
        commit=None,
        license="CC BY-NC-SA 4.0 (по данным Notion; проверить коммерческие ограничения)",
        stage="1",
        downloadable=False,
        notes="222 партитуры, 1068 исполнений; не для коммерческого обучения без разрешения.",
    ),
    "periscope": DatasetSpec(
        name="periscope",
        url="https://huggingface.co/datasets/SyMuPe/PERiScoPe",
        commit=None,
        license="[НЕ ПРОВЕРЕНО]",
        stage="1",
        downloadable=False,
        notes="Данные SyMuPe; возможное пересечение с ASAP/ATEPP — требуется аудит.",
    ),
    "atepp": DatasetSpec(
        name="atepp",
        url="https://github.com/tangjjbetsy/ATEPP",
        commit=None,
        license="[НЕ ПРОВЕРЕНО]",
        stage="1",
        downloadable=False,
        notes="Автоматические MIDI-транскрипции; проверить ошибки, alignment и лицензию.",
    ),
    "urmp": DatasetSpec(
        name="urmp",
        url="https://labsites.rochester.edu/air/projects/URMP.html",
        commit=None,
        license="[НЕ ПРОВЕРЕНО]",
        stage="1b+",
        downloadable=False,
        notes="44 камерных произведения, отдельные дорожки; записаны не вместе вживую.",
    ),
    "quartet": DatasetSpec(
        name="quartet",
        url="https://www.upf.edu/web/mtg/quartet-dataset",
        commit=None,
        license="[НЕ ПРОВЕРЕНО]",
        stage="4",
        downloadable=False,
        notes="96 мультимодальных записей квартета; проверить версию и права.",
    ),
    "mtg_eep": DatasetSpec(
        name="mtg_eep",
        url="https://www.upf.edu/web/mtg/eep",
        commit=None,
        license="[НЕ ПРОВЕРЕНО] (некоммерческие ограничения по Notion)",
        stage="4",
        downloadable=False,
        notes="Совместные и сольные исполнения; проверить пересечение с QUARTET.",
    ),
    "musicnet": DatasetSpec(
        name="musicnet",
        url="https://musicnet-inspector.github.io/",
        commit=None,
        license="[НЕ ПРОВЕРЕНО]",
        stage="2+",
        downloadable=False,
        notes="330 записей камерной музыки; без отдельных дорожек, возможны ошибки разметки.",
    ),
    "bach_violin": DatasetSpec(
        name="bach_violin",
        url="https://hermandong.com/bach-violin-dataset/",
        commit=None,
        license="[НЕ ПРОВЕРЕНО]",
        stage="1b",
        downloadable=False,
        notes="Кандидат для этапа сольных смычковых.",
    ),
}


def get_dataset_spec(name: str) -> DatasetSpec:
    """Возвращает описание датасета по имени.

    Args:
        name: Ключ из словаря ``DATASETS``.

    Returns:
        Объект ``DatasetSpec``.

    Raises:
        ValueError: Если датасет не зарегистрирован.
    """
    spec = DATASETS.get(name)
    if spec is None:
        known = ", ".join(sorted(DATASETS))
        raise ValueError(f"Неизвестный датасет '{name}'. Известные: {known}.")
    return spec
