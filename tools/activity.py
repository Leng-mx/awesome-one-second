"""Rebuild the topic activity snapshot from local arXiv OAI-PMH JSONL metadata."""
from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path
import re
import unicodedata

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"


def normalize(value):
    return " ".join(re.findall(r"[a-z0-9]+", unicodedata.normalize("NFKC", value).casefold()))


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("source", type=Path, help="JSONL with id, created, title and abstract")
    cli.add_argument("--write", action="store_true", help="replace the committed activity data")
    args = cli.parse_args()
    topics = json.loads((DATA / "topics.json").read_text(encoding="utf-8"))
    rules = {k: re.compile(r"\b(?:" + t["pattern"] + r")\b") for k, t in topics.items() if "pattern" in t}
    seen, rows = set(), []
    with args.source.open(encoding="utf-8") as records:
        for line in records:
            p = json.loads(line)
            aid = p["id"]
            if aid in seen or not re.fullmatch(r"2612\.\d{5}", aid):
                continue
            if not "2026-12-01" <= p["created"][:10] <= "2026-12-30":
                continue
            seen.add(aid)
            # A phrase must occur wholly in the title or wholly in the abstract.
            doc = normalize(p["title"]) + "\n" + normalize(p["abstract"])
            keys = [k for k, rule in rules.items() if rule.search(doc)]
            if keys:
                rows.append((aid, " ".join(keys)))
    rows.sort()
    print("Papers", len(seen), "Matched", len(rows))
    for k, t in topics.items():
        if k not in rules:
            continue
        count = sum(k in terms.split() for _, terms in rows)
        if not args.write and count != t["count"]:
            raise SystemExit(f"Topic count mismatch for {k}")
        t["count"] = count
        print(k, t["label"], t["count"])
    if args.write:
        with (DATA / "matches.csv").open("w", encoding="utf-8", newline="") as handle:
            writer = csv.writer(handle, lineterminator="\n")
            writer.writerow(["arxiv_id", "topics"])
            writer.writerows(rows)
        (DATA / "topics.json").write_text(
            json.dumps(topics, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
        )
    else:
        with (DATA / "matches.csv").open(encoding="utf-8") as f:
            data = list(csv.reader(f))[1:]
        if rows != list(map(tuple, data)) or len(seen) != 45326:
            raise SystemExit("Snapshot mismatch. Inspect metadata and filters before writing.")


if __name__ == "__main__":
    main()
