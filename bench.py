from __future__ import annotations

import argparse
import copy
import importlib.util
import statistics
import sys
import time
from pathlib import Path
from types import ModuleType
from typing import Iterable
from uuid import uuid4


def parse_args(argv: Iterable[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Benchmark Advent of Code solutions for a given day.",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    parser.add_argument(
        "day",
        help="Jour à tester (ex: 2, 02 ou day02).",
    )
    parser.add_argument(
        "--targets",
        nargs="*",
        help="Liste explicite des fichiers à benchmarker pour le jour (par défaut tous les .py du dossier).",
    )
    parser.add_argument(
        "--runs",
        type=int,
        default=5,
        help="Nombre de mesures (hors échauffement).",
    )
    parser.add_argument(
        "--warmup",
        type=int,
        default=1,
        help="Nombre d'exécutions d'échauffement.",
    )
    parser.add_argument(
        "--input",
        type=Path,
        help="Chemin du fichier d'entrée (par défaut <day>/input.txt).",
    )
    parser.add_argument(
        "--no-copy-data",
        dest="copy_data",
        action="store_false",
        help="Ne pas copier la structure parsée entre part1 et part2 (plus rapide mais risqué si part1 modifie les données).",
    )
    parser.set_defaults(copy_data=True)
    return parser.parse_args(list(argv))


def normalize_day(day_value: str) -> Path:
    day_path = Path(day_value)
    if day_path.is_dir():
        return day_path

    if day_value.isdigit():
        candidate = Path(f"day{int(day_value):02d}")
        if candidate.is_dir():
            return candidate

    raise SystemExit(f"Jour introuvable : {day_value}")


def discover_targets(day_path: Path, explicit: list[str] | None) -> list[Path]:
    if explicit:
        targets = []
        for name in explicit:
            path = Path(name)
            if not path.is_absolute():
                path = day_path / path
            if not path.is_file():
                raise SystemExit(f"Fichier cible introuvable : {path}")
            targets.append(path)
        return targets

    return sorted(
        p
        for p in day_path.glob("*.py")
        if p.is_file() and not p.name.startswith("_")
    )


def load_module(path: Path) -> ModuleType:
    module_name = f"aoc_{path.stem.replace('-', '_')}_{uuid4().hex}"
    spec = importlib.util.spec_from_file_location(module_name, path)
    if spec is None or spec.loader is None:
        raise ImportError(f"Impossible de charger {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)  # type: ignore[call-arg]
    return module


def has_expected_api(module: ModuleType) -> bool:
    return all(hasattr(module, attr) for attr in ("parse", "part1", "part2"))


def run_bench(module: ModuleType, text: str, runs: int, warmup: int, copy_data: bool):
    parse_fn = module.parse
    part1_fn = module.part1
    part2_fn = module.part2

    for _ in range(warmup):
        data = parse_fn(text)
        p1_data = copy.deepcopy(data) if copy_data else data
        part1_fn(p1_data)
        p2_data = copy.deepcopy(data) if copy_data else data
        part2_fn(p2_data)

    timings = {"parse": [], "part1": [], "part2": [], "total": []}
    outputs = None

    for _ in range(runs):
        t0 = time.perf_counter()
        data = parse_fn(text)
        t1 = time.perf_counter()

        p1_data = copy.deepcopy(data) if copy_data else data
        part1_start = time.perf_counter()
        part1_result = part1_fn(p1_data)
        t2 = time.perf_counter()

        p2_data = copy.deepcopy(data) if copy_data else data
        part2_start = time.perf_counter()
        part2_result = part2_fn(p2_data)
        t3 = time.perf_counter()

        timings["parse"].append(t1 - t0)
        timings["part1"].append(t2 - part1_start)
        timings["part2"].append(t3 - part2_start)
        timings["total"].append(t3 - t0)
        outputs = (part1_result, part2_result)

    return outputs, timings


def fmt_stats(values: list[float]) -> str:
    best = min(values)
    avg = statistics.mean(values)
    return f"{best*1_000:.2f} ms (moy {avg*1_000:.2f} ms)"


def main(argv: Iterable[str]) -> int:
    args = parse_args(argv)
    day_path = normalize_day(args.day)
    input_path = args.input or (day_path / "input.txt")

    if not input_path.is_file():
        raise SystemExit(f"Fichier d'entrée introuvable : {input_path}")

    text = input_path.read_text()
    targets = discover_targets(day_path, args.targets)

    if not targets:
        raise SystemExit(f"Aucun fichier .py trouvé dans {day_path}")

    print(f"Benchmark {day_path.name} sur {input_path} | runs={args.runs}, warmup={args.warmup}, copy_data={args.copy_data}")

    for path in targets:
        try:
            module = load_module(path)
        except Exception as exc:  # pragma: no cover - defensive
            print(f"- {path.name:20} impossible à charger ({exc})")
            continue

        if not has_expected_api(module):
            print(f"- {path.name:20} ignoré (parse/part1/part2 manquants)")
            continue

        try:
            outputs, timings = run_bench(module, text, args.runs, args.warmup, args.copy_data)
        except Exception as exc:  # pragma: no cover - defensive
            print(f"- {path.name:20} échec pendant le bench ({exc})")
            continue

        p1_out, p2_out = outputs if outputs is not None else ("-", "-")
        print(f"- {path.name:20} parse {fmt_stats(timings['parse'])} | part1 {fmt_stats(timings['part1'])} | part2 {fmt_stats(timings['part2'])} | total {fmt_stats(timings['total'])} | res=({p1_out}, {p2_out})")

    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
