"""Командная строка ``allegro`` для работы с проектом.

Этап 1 — текущий цикл. Не импортирует модули поздних этапов (струнные/ансамбли).
"""

from __future__ import annotations

import argparse
import platform
import shutil
import sys
from importlib import metadata
from pathlib import Path

from allegro_performer import __version__
from allegro_performer.config import load_experiment_config
from allegro_performer.data.fetch import MANIFEST_FILENAME, fetch_dataset
from allegro_performer.data.registry import DATASETS
from allegro_performer.render.fluidsynth import FluidSynthRenderer
from allegro_performer.render.pianoteq import DEFAULT_PIANOTEQ_VST3, PianoteqRenderer
from allegro_performer.runlog import TRACKED_PACKAGES, create_run_dir, write_run_metrics
from allegro_performer.score.load import load_score


def build_parser() -> argparse.ArgumentParser:
    """Собирает парсер аргументов CLI ``allegro``."""
    parser = argparse.ArgumentParser(
        prog="allegro",
        description="Каркас исследования Allegro Performer (Этап 1: фортепианный цикл).",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("info", help="Показать версии окружения, датасеты и доступные рендереры.")

    p_fetch = sub.add_parser(
        "fetch",
        help="Скачать разрешённый датасет и создать SHA-256 манифест.",
    )
    p_fetch.add_argument("dataset", help="Имя датасета (например, vienna4x22).")
    p_fetch.add_argument(
        "--data-dir",
        type=Path,
        default=Path("data"),
        help="Корневая директория для данных (по умолчанию: data).",
    )

    p_run = sub.add_parser("run", help="Запустить эксперимент по TOML-конфигурации.")
    p_run.add_argument("config", type=Path, help="Путь к TOML-файлу эксперимента.")
    p_run.add_argument(
        "--runs-dir",
        type=Path,
        default=Path("runs"),
        help="Директория журналов запусков (по умолчанию: runs).",
    )
    p_run.add_argument(
        "--dry-run",
        action="store_true",
        help="Только провалидировать конфиг и создать запись в runs/.",
    )

    p_render = sub.add_parser("render", help="Отрендерить MIDI в WAV выбранным рендерером.")
    p_render.add_argument("midi", type=Path, help="Входной MIDI-файл.")
    p_render.add_argument("--out", type=Path, required=True, help="Выходной WAV-файл.")
    p_render.add_argument(
        "--backend",
        choices=("pianoteq", "fluidsynth"),
        required=True,
        help="Рендерер фортепиано.",
    )
    p_render.add_argument(
        "--soundfont",
        type=Path,
        default=None,
        help="Путь к SF2-файлу (для FluidSynth; рекомендуется Salamander Grand Piano CC-BY).",
    )

    return parser


def _cmd_info() -> int:
    print(f"allegro-performer: {__version__}")
    print(f"Python: {platform.python_version()}")
    print("Пакеты:")
    for pkg in TRACKED_PACKAGES:
        try:
            version = metadata.version(pkg)
        except metadata.PackageNotFoundError:
            version = "не установлен"
        print(f"  - {pkg}: {version}")

    print("Датасеты в реестре:")
    for name, spec in DATASETS.items():
        auto = "auto" if spec.downloadable else "manual"
        print(f"  - {name} (этап {spec.stage}, {auto}): {spec.license}")

    print("Локальные рендереры фортепиано:")
    pianoteq_ok = DEFAULT_PIANOTEQ_VST3.exists()
    fluidsynth_path = shutil.which("fluidsynth")
    print(
        f"  - Pianoteq 9 VST3 ({DEFAULT_PIANOTEQ_VST3}): "
        f"{'найден' if pianoteq_ok else 'не найден'}"
    )
    print(f"  - fluidsynth: {fluidsynth_path or 'не найден'}")
    return 0


def _cmd_fetch(args: argparse.Namespace) -> int:
    try:
        dataset_dir = fetch_dataset(args.dataset, data_root=args.data_dir)
    except ValueError as exc:
        print(f"Ошибка: {exc}", file=sys.stderr)
        return 1

    manifest_path = dataset_dir / MANIFEST_FILENAME
    file_count = 0
    if manifest_path.is_file():
        import json

        data = json.loads(manifest_path.read_text(encoding="utf-8"))
        file_count = int(data.get("file_count", 0))
    print(f"Готово: {dataset_dir} (файлов в манифесте: {file_count})")
    return 0


def _cmd_run(args: argparse.Namespace) -> int:
    try:
        config = load_experiment_config(args.config)
    except (FileNotFoundError, ValueError) as exc:
        print(f"Ошибка конфигурации: {exc}", file=sys.stderr)
        return 1

    run_dir = create_run_dir(config, runs_root=args.runs_dir, dry_run=args.dry_run)
    if args.dry_run:
        write_run_metrics(run_dir, status="dry_run", metrics={})
        print(f"Dry-run завершён успешно. Журнал: {run_dir}")
        return 0

    try:
        # Первая точка входа в ядро: загрузка партитуры (TODO Алексея, День 2–3).
        load_score(Path("data/raw") / config.dataset)
    except NotImplementedError as exc:
        write_run_metrics(run_dir, status="not_implemented", error=str(exc))
        print(f"Запуск остановлен на нереализованном шаге ядра: {exc}", file=sys.stderr)
        print(f"Журнал запуска сохранён в: {run_dir}", file=sys.stderr)
        return 2

    write_run_metrics(run_dir, status="completed", metrics={})
    print(f"Эксперимент завершён. Журнал: {run_dir}")
    return 0


def _cmd_render(args: argparse.Namespace) -> int:
    if args.backend == "pianoteq":
        renderer = PianoteqRenderer()
    else:
        renderer = FluidSynthRenderer(soundfont_path=args.soundfont)

    try:
        renderer.render(args.midi, args.out)
    except NotImplementedError as exc:
        print(f"Рендерер '{args.backend}' ещё не реализован: {exc}", file=sys.stderr)
        return 2
    return 0


def main(argv: list[str] | None = None) -> int:
    """Точка входа CLI ``allegro``.

    Args:
        argv: Необязательный список аргументов (по умолчанию ``sys.argv[1:]``).

    Returns:
        Код завершения процесса.
    """
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "info":
        return _cmd_info()
    if args.command == "fetch":
        return _cmd_fetch(args)
    if args.command == "run":
        return _cmd_run(args)
    if args.command == "render":
        return _cmd_render(args)

    parser.error(f"Неизвестная команда: {args.command}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
