"""Схема промежуточного представления исполнения (Performance IR).

Этап 1 — текущий цикл.
ЧЕРНОВИК интерфейса Performance IR (по разделам 13 и 15 Notion); Алексей может свободно
пересмотреть поля, единицы измерения и структуру на Неделях 3–4.
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True)
class ContinuousCurve:
    """Временной ряд непрерывного исполнительского параметра (например, F0, громкость, вибрато).

    Для фортепианного этапа (Этап 1) эти кривые обычно не заполняются.

    Attributes:
        name: Имя параметра (например, ``f0_cents``, ``relative_loudness``, ``vibrato_depth``).
        unit: Явная единица измерения (``cents``, ``dB``, ``Hz``, ``norm_0_1`` и т.д.).
        times_sec: Временные отметки в секундах (или нормированной фазе — указать в ``unit``).
        values: Значения параметра, соответствующие ``times_sec``.
    """

    name: str
    unit: str
    times_sec: tuple[float, ...]
    values: tuple[float, ...]


@dataclass(frozen=True)
class TempoPoint:
    """Точка глобальной карты темпа.

    Attributes:
        onset_beat: Позиция в партитурных долях (quarter beats).
        bpm: Локальный темп в ударах в минуту (BPM).
    """

    onset_beat: float
    bpm: float


@dataclass(frozen=True)
class TempoPlan:
    """Общий темповый план произведения или фрагмента."""

    points: tuple[TempoPoint, ...] = ()


@dataclass(frozen=True)
class PedalEvent:
    """Событие фортепианной педали (CC64/CC66/CC67).

    Attributes:
        onset_sec: Время события в секундах.
        controller: Номер MIDI CC (64 — sustain, 66 — sostenuto, 67 — una corda).
        value: Значение контроллера в диапазоне 0..127.
    """

    onset_sec: float
    controller: int
    value: int


@dataclass(frozen=True)
class NotePerformanceEvent:
    """Исполнительское событие одной партитурной ноты (черновая схема из раздела 15 Notion).

    Attributes:
        note_id: Устойчивый идентификатор ноты в партитуре.
        occurrence_id: Идентификатор конкретного прозвучания (учитывает повторы).
        voice_id: Идентификатор голоса в партитуре.
        instrument_id: Идентификатор инструмента / партии.
        onset_beat: Начало ноты в партитурных долях (beats).
        duration_beat: Длительность ноты в партитурных долях (beats).
        score_pitch: Высота по партитуре в стандарте MIDI (0..127).
        onset_sec: Фактическое/предсказанное начало в секундах (``None``, если не задано).
        offset_sec: Фактическое/предсказанное окончание в секундах.
        velocity: Сила удара / MIDI velocity (0..127).
        onset_residual_ms: Отклонение начала от общей карты темпа в миллисекундах.
        duration_ratio: Отношение исполненной длительности к нотной (безразмерное).
        local_tempo: Локальный темп в BPM.
        confidence: Оценка достоверности выравнивания (0..1).
        mask: Флаг включения события в обучение/оценку (``False`` при ненадёжной метке).
    """

    note_id: str
    occurrence_id: str
    voice_id: str
    instrument_id: str
    onset_beat: float
    duration_beat: float
    score_pitch: int
    onset_sec: float | None = None
    offset_sec: float | None = None
    velocity: float | None = None
    onset_residual_ms: float | None = None
    duration_ratio: float | None = None
    local_tempo: float | None = None
    confidence: float = 1.0
    mask: bool = True


@dataclass(frozen=True)
class PerformanceIR:
    """Унифицированное представление исполнения для передачи в экспорт MIDI и адаптеры синтеза.

    Attributes:
        work_id: Идентификатор произведения.
        performance_id: Идентификатор конкретного исполнения или прогона модели.
        tempo_plan: Общая карта темпа.
        notes: Последовательность исполнительских событий нот.
        pedals: События педалей (для фортепиано).
        continuous_curves: Опциональные непрерывные кривые для смычковых и будущих этапов;
            для фортепиано остаётся пустым словарём.
    """

    work_id: str
    performance_id: str
    tempo_plan: TempoPlan = field(default_factory=TempoPlan)
    notes: tuple[NotePerformanceEvent, ...] = ()
    pedals: tuple[PedalEvent, ...] = ()
    continuous_curves: dict[str, ContinuousCurve] = field(default_factory=dict)
