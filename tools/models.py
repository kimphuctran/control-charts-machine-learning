"""Evaluate the model over the control settings available in the browser."""
import csv
from itertools import product
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]


def axis(key, label, values, default):
    return [key, label, values, default]


def metric(key, label, unit="", scale=1, decimals=2):
    return [key, label, unit, scale, decimals]


def whole(key, label):
    return metric(key, label, "", 1, 0)


def spec():
    """Axes, displayed metrics, row label and context for this experiment."""
    axes = [
        axis('shift', 'Upward shift (σ)', [0.05, 0.1, 0.2, 0.25, 0.3, 0.4, 0.5, 0.6, 0.75, 0.9, 1, 1.25, 1.5, 2, 2.5, 3], 0.75),
    ]
    metrics = [
        metric('mean_capped', 'Capped mean run length'),
        metric('mc_se', 'Monte Carlo SE'),
        whole('censored', 'Censored trials'),
    ]
    return axes, metrics, 'chart', (
        'The first pair of bars is the in-control reference. The second pair follows an '
        'immediate shift. There are 1,000 trials per condition. A censored trial contributes '
        'the horizon of 2,000.'
    )


def generate():
    axes, metrics, label, context = spec()
    table = {}
    indices = [range(len(a[2])) for a in axes]
    with tempfile.TemporaryDirectory() as tmp:
        target = Path(tmp) / "results.csv"
        for point in product(*indices):
            options = []
            for (key, _, values, _), i in zip(axes, point):
                options.extend(["--" + key, str(values[i])])
            subprocess.run(
                [sys.executable, "lab.py", *options, "--csv", str(target)],
                cwd=ROOT, check=True, stdout=subprocess.DEVNULL,
            )
            with target.open(encoding="utf-8", newline="") as stream:
                header, *rows = csv.reader(stream)
            if not rows or label not in header or any(m[0] not in header for m in metrics):
                raise ValueError(f"Unexpected data for {options}")
            table[",".join(map(str, point))] = rows
    return dict(
        axes=axes, metrics=metrics, label=label, context=context,
        header=header, table=table,
    )
