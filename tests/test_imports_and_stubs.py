"""Проверка импорта всех модулей, схемы PerformanceIR и заглушек ядра."""

from __future__ import annotations

import importlib
from pathlib import Path

import pytest

from allegro_performer.analysis.harmony import compute_harmonic_features
from allegro_performer.analysis.metrical import compute_metrical_features
from allegro_performer.analysis.phrase import compute_phrase_features
from allegro_performer.analysis.voices import extract_voice_roles
from allegro_performer.coordinator.ensemble import EnsembleCoordinator
from allegro_performer.coordinator.tempo_plan import build_tempo_plan
from allegro_performer.data.splits import assert_no_piece_leakage, make_piece_splits
from allegro_performer.evaluation.invariants import verify_score_fidelity
from allegro_performer.evaluation.listening import prepare_blind_ab_pack
from allegro_performer.evaluation.metrics import compute_performance_metrics
from allegro_performer.export.midi import export_performance_to_midi
from allegro_performer.features.groups import (
    extract_basic_features,
    extract_structural_features,
)
from allegro_performer.features.registry import build_feature_matrix
from allegro_performer.models.baseline0 import DeadpanBaselineModel
from allegro_performer.models.linear import RidgePerformanceModel
from allegro_performer.models.strings import StringsPerformanceModel
from allegro_performer.performance.codec import decode_performance, encode_performance
from allegro_performer.performance.ir import (
    ContinuousCurve,
    NotePerformanceEvent,
    PedalEvent,
    PerformanceIR,
    TempoPlan,
    TempoPoint,
)
from allegro_performer.performance.targets import extract_performance_targets
from allegro_performer.render.csss import CsssRenderer
from allegro_performer.render.fluidsynth import FluidSynthRenderer
from allegro_performer.render.pianoteq import PianoteqRenderer
from allegro_performer.render.swam import SwamRenderer
from allegro_performer.score.alignment import align_score_performance
from allegro_performer.score.load import load_match, load_performance_midi, load_score
from allegro_performer.score.note_array import extract_score_note_array

ALL_MODULES = [
    "allegro_performer",
    "allegro_performer.cli",
    "allegro_performer.config",
    "allegro_performer.runlog",
    "allegro_performer.data",
    "allegro_performer.data.registry",
    "allegro_performer.data.fetch",
    "allegro_performer.data.splits",
    "allegro_performer.score",
    "allegro_performer.score.load",
    "allegro_performer.score.note_array",
    "allegro_performer.score.alignment",
    "allegro_performer.analysis",
    "allegro_performer.analysis.metrical",
    "allegro_performer.analysis.harmony",
    "allegro_performer.analysis.phrase",
    "allegro_performer.analysis.voices",
    "allegro_performer.features",
    "allegro_performer.features.registry",
    "allegro_performer.features.groups",
    "allegro_performer.performance",
    "allegro_performer.performance.ir",
    "allegro_performer.performance.targets",
    "allegro_performer.performance.codec",
    "allegro_performer.coordinator",
    "allegro_performer.coordinator.tempo_plan",
    "allegro_performer.coordinator.ensemble",
    "allegro_performer.models",
    "allegro_performer.models.base",
    "allegro_performer.models.baseline0",
    "allegro_performer.models.linear",
    "allegro_performer.models.strings",
    "allegro_performer.evaluation",
    "allegro_performer.evaluation.metrics",
    "allegro_performer.evaluation.invariants",
    "allegro_performer.evaluation.listening",
    "allegro_performer.export",
    "allegro_performer.export.midi",
    "allegro_performer.render",
    "allegro_performer.render.base",
    "allegro_performer.render.pianoteq",
    "allegro_performer.render.fluidsynth",
    "allegro_performer.render.swam",
    "allegro_performer.render.csss",
]


@pytest.mark.parametrize("module_name", ALL_MODULES)
def test_module_imports(module_name: str) -> None:
    module = importlib.import_module(module_name)
    assert module is not None


def test_performance_ir_piano_and_curves() -> None:
    note = NotePerformanceEvent(
        note_id="n1",
        occurrence_id="occ1",
        voice_id="v1",
        instrument_id="piano",
        onset_beat=0.0,
        duration_beat=1.0,
        score_pitch=60,
        onset_sec=0.0,
        offset_sec=0.5,
        velocity=72.0,
        onset_residual_ms=0.0,
        duration_ratio=1.0,
        local_tempo=120.0,
    )
    ir = PerformanceIR(
        work_id="chopin_op10_no3",
        performance_id="human_01",
        tempo_plan=TempoPlan(points=(TempoPoint(onset_beat=0.0, bpm=120.0),)),
        notes=(note,),
        pedals=(PedalEvent(onset_sec=0.0, controller=64, value=127),),
    )
    assert ir.continuous_curves == {}
    assert ir.notes[0].mask is True

    curve = ContinuousCurve(
        name="f0_cents",
        unit="cents",
        times_sec=(0.0, 0.1),
        values=(0.0, 5.0),
    )
    ir_strings = PerformanceIR(
        work_id="bach_bwv1001",
        performance_id="test",
        continuous_curves={"f0_cents": curve},
    )
    assert "f0_cents" in ir_strings.continuous_curves


def test_all_core_stubs_raise_not_implemented_with_todo() -> None:
    ir = PerformanceIR(work_id="w", performance_id="p")
    dummy_path = Path("dummy")
    calls = [
        lambda: make_piece_splits({"p1": "w1"}),
        lambda: assert_no_piece_leakage([], {}),
        lambda: load_score(dummy_path),
        lambda: load_performance_midi(dummy_path),
        lambda: load_match(dummy_path),
        lambda: extract_score_note_array(None),
        lambda: align_score_performance(None, None),
        lambda: compute_metrical_features(None, None),
        lambda: compute_harmonic_features(None, None),
        lambda: compute_phrase_features(None, None),
        lambda: extract_voice_roles(None, None),
        lambda: build_feature_matrix(None, None, ["pitch"]),
        lambda: extract_basic_features(None, None),
        lambda: extract_structural_features(None, None),
        lambda: extract_performance_targets(None, None, []),
        lambda: encode_performance(None, None, []),
        lambda: decode_performance(None, {}, "w", "p"),
        lambda: build_tempo_plan(None, None),
        lambda: EnsembleCoordinator().plan_ensemble_tempo({}),
        lambda: EnsembleCoordinator().coordinate({}, TempoPlan()),
        lambda: DeadpanBaselineModel().fit(None, None),
        lambda: DeadpanBaselineModel().predict(None),
        lambda: RidgePerformanceModel().fit(None, None),
        lambda: RidgePerformanceModel().predict(None),
        lambda: StringsPerformanceModel().fit(None, None),
        lambda: StringsPerformanceModel().predict(None),
        lambda: compute_performance_metrics({}, {}),
        lambda: verify_score_fidelity(None, ir),
        lambda: prepare_blind_ab_pack(dummy_path, dummy_path, dummy_path),
        lambda: export_performance_to_midi(ir, dummy_path),
        lambda: PianoteqRenderer().render(dummy_path, dummy_path),
        lambda: FluidSynthRenderer().render(dummy_path, dummy_path),
        lambda: SwamRenderer().render(dummy_path, dummy_path),
        lambda: CsssRenderer().render(dummy_path, dummy_path),
    ]
    for call in calls:
        with pytest.raises(NotImplementedError, match="TODO"):
            call()
