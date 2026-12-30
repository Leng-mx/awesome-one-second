"""Import the upstream measurements or recalculate both studies, using only the standard library."""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import csv
from math import comb
from pathlib import Path
import re
from statistics import mean, median

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data/lab"
SUITES = {"views": "Mip-NeRF 360", "eth3d": "ETH3D", "tnt": "Tanks and Temples"}


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def read(file):
    with file.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def save(file, rows):
    with file.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def import_span(folder):
    runs = defaultdict(list)
    for r in read(folder / "timings.csv"):
        runs[(r["suite"], r["scene"])].append(r)
    rows = []
    for suite, name in SUITES.items():
        for row in read(folder / (suite + ".csv")):
            scene = row["scene"]
            if suite == "views" and scene in {"train", "truck", "drjohnson", "playroom"}:
                continue
            batch = sorted(runs[suite, scene], key=lambda x: int(x["run"]))
            require(len(batch) == 3, "Expected 3 timed runs for " + scene)
            chosen = sorted(batch, key=lambda x: float(x["total_s"]))[1]
            require(chosen["selected"] == "1" and chosen["registered"] == row["reg"]
                    and chosen["total_s"] == row["total_s"], "Median mismatch in " + scene)
            out = dict(dataset=name, scene=scene, cameras=row["n"], registered=row["reg"])
            for i, run in enumerate(batch, 1):
                out[f"run{i}_s"] = f'{float(run["total_s"]):.8f}'
            rows.append(out)
    save(DATA / "span.csv", rows)


def read_drops(files, start, count):
    drops = {}
    for f in files:
        for line in f.read_text(encoding="utf-8").splitlines():
            if line.startswith("Passed ") or not line:
                continue
            m = re.fullmatch(r"(\d+)\s+([0-9.]+) effective turns\s+(PASS|FAIL)", line)
            require(m is not None, f"Unexpected output in {f.name}: {line}")
            seed, turns, result = m.groups()
            seed = int(seed)
            require(seed not in drops, f"Duplicate drop {seed}")
            drops[seed] = (turns, int(result == "PASS"))
    require(set(drops) == set(range(start, start + count)), "Missing or extraneous drop seeds")
    return drops


def import_pen(folder):
    for series, start, count in (("default", 845230, 128), ("extended", 845358, 1024)):
        groups = {}
        if series == "default":
            for policy in ("nominal", "thick", "adjusted"):
                groups[policy] = read_drops([folder / (policy + ".log")], start, count)
        else:
            for policy in ("thick", "adjusted"):
                logs = sorted((folder / "extension").glob(policy + "*.log"))
                groups[policy] = read_drops(logs, start, count)
        data = []
        for seed in range(start, start + count):
            record = dict(seed=seed)
            for policy, results in groups.items():
                record[policy + "_turns"], record[policy + "_pass"] = results[seed]
            data.append(record)
        save(DATA / ("pen-" + series + ".csv"), data)


def span():
    items = []
    for row in read(DATA / "span.csv"):
        times = [float(row[f"run{i}_s"]) for i in (1, 2, 3)]
        registered, total = int(row["registered"]), int(row["cameras"])
        require(0 <= registered <= total and min(times) > 0, row["scene"])
        items.append(dict(name=row["scene"], group=row["dataset"], secs=median(times),
                          complete=(registered == total), n=total, reg=registered,
                          fastest=min(times), slowest=max(times)))
    require(len({(r["name"], r["group"]) for r in items}) == len(items) == 55, "Scene set")
    for group in [*SUITES.values(), "Total"]:
        subset = [r for r in items if r["group"] == group or group == "Total"]
        vals = [r["secs"] for r in subset]
        print(f'{group:20} {len(vals):2}   mean {mean(vals):.4f}s   median {median(vals):.4f}s'
              f'   all cameras {sum(r["complete"] for r in subset)}'
              f'   registered {sum(r["reg"] for r in subset)}/{sum(r["n"] for r in subset)}')
    for bound in (1, 2, 3, 5):
        sub = [r for r in items if r["secs"] <= bound]
        print(f'≤ {bound}s   {len(sub)}/55   all cameras {sum(r["complete"] for r in sub)}/55'
              f'   all three runs within budget {sum(r["slowest"] <= bound for r in sub)}')
    return items


def drops(series):
    rows = read(DATA / ("pen-" + series + ".csv"))
    n, low = (128, 845230) if series == "default" else (1024, 845358)
    require([int(r["seed"]) for r in rows] == list(range(low, low + n)), "Drop order or count")
    for row in rows:
        for k, v in row.items():
            if k.endswith("_pass"):
                require(v in ("0", "1"), "Invalid outcome")
                if v == "1":
                    require(float(row[k[:-5] + "_turns"]) >= 10, "Invalid pass")
    pairs = Counter((int(r["thick_pass"]), int(r["adjusted_pass"])) for r in rows)
    wins, losses = pairs[0, 1], pairs[1, 0]
    discordant = wins + losses
    # Two-sided exact McNemar test. Under the null, the directions of discordant pairs
    # are equiprobable, conditional on their number.
    p = min(1.0, 2 * sum(comb(discordant, i) for i in range(min(wins, losses) + 1)) / 2**discordant)
    both = pairs[1, 1]
    if series == "default":
        print("16 mm original", sum(int(r["nominal_pass"]) for r in rows), "/", n)
    print(f'{series:8} 17.6 mm original {both + losses}/{n}  adjusted {both + wins}/{n}'
          f'  +{wins} −{losses}  both passed {both}  both failed {pairs[0, 0]}'
          f'  change {(wins-losses)*100/n:+.3f} pp  p={p:.7f}')
    return pairs


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--span-from", type=Path, help="SpanSfM benchmarks/results directory")
    cli.add_argument("--pen-from", type=Path, help="directory of text outputs described in docs/lab.md")
    args = cli.parse_args()
    if args.span_from:
        import_span(args.span_from)
    if args.pen_from:
        import_pen(args.pen_from)
    span()
    drops("default")
    drops("extended")


if __name__ == "__main__":
    main()
