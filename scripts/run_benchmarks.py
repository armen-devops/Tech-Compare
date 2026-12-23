"""
Benchmark runner (manual + auto-where-possible).

Usage:
    python -m scripts.run_benchmarks --id rtx-4070 --gaming cyberpunk_1440p_ultra=98
    python -m scripts.run_benchmarks --id ryzen-7-7800x3d --synthetic cinebench_r23_multi=19800
    python -m scripts.run_benchmarks --auto --id rtx-4070   # runs Geekbench if installed
"""
import argparse
import json
import platform
import shutil
import subprocess
import time
from datetime import datetime
from pathlib import Path

OUT = Path("data/benchmarks/measured.json")


def load_measured():
    if OUT.exists():
        return json.loads(OUT.read_text())
    return {}


def save_measured(data):
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(data, indent=2))


def record(item_id, category, test_key, score, source="measured"):
    data = load_measured()
    data.setdefault(item_id, {}).setdefault(category, {})[test_key] = score
    data[item_id].setdefault("_meta", {})[f"{category}.{test_key}"] = {
        "source": source,
        "timestamp": datetime.utcnow().isoformat(),
        "machine": platform.platform(),
    }
    save_measured(data)
    print(f"[saved] {item_id} -> {category}.{test_key} = {score}")


def run_geekbench(workload="compute"):
    """Runs Geekbench CLI if installed. Returns parsed score or None."""
    exe = shutil.which("geekbench6") or shutil.which("geekbench5")
    if not exe:
        print("[skip] geekbench not installed")
        return None
    try:
        out = subprocess.check_output([exe, "--" + workload], text=True, timeout=1800)
        # Geekbench prints a JSON path; simplified here
        print(out[-500:])
        return None  # parse the JSON file it emits if you want full automation
    except Exception as exc:
        print(f"[geekbench failed] {exc}")
        return None


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--id", required=True, help="Product id from the catalog")
    p.add_argument("--gaming", nargs="*", default=[], help="key=score pairs")
    p.add_argument("--synthetic", nargs="*", default=[], help="key=score pairs")
    p.add_argument("--compute", nargs="*", default=[], help="key=score pairs")
    p.add_argument("--auto", action="store_true", help="Try auto-running detected benchmarks")
    args = p.parse_args()

    for cat, pairs in (("gaming", args.gaming), ("synthetic", args.synthetic), ("compute", args.compute)):
        for pair in pairs:
            k, v = pair.split("=", 1)
            record(args.id, cat, k, float(v) if "." in v else int(v))

    if args.auto:
        t0 = time.time()
        score = run_geekbench("compute")
        if score:
            record(args.id, "synthetic", "geekbench_compute", score)
        print(f"[auto] finished in {time.time() - t0:.1f}s")


if __name__ == "__main__":
    main()