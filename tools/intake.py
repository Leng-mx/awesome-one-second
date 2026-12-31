"""Prepare one editorial review or validate and import a batch of verified projects."""
from __future__ import annotations

import argparse
from copy import deepcopy
from datetime import date, datetime, timedelta, timezone
import json
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import urlencode

from catalog import DATA, DATASETS, ROOT, check_identities, day, load, project_key, require, verify


def plan(as_of, edition):
    start = as_of - timedelta(days=29)
    print("Review window", start, "to", as_of, "UTC")
    print("Last accepted batch", edition["through"])
    print("Search recent papers and verify the first version of each candidate.")
    for term in ("subsecond", '"one second"', '"real-time" latency', "milliseconds speedup"):
        params = {
            "query": term, "searchtype": "all", "order": "-announced_date_first",
            "abstracts": "show", "size": "50",
        }
        print("https://arxiv.org/search/?" + urlencode(params))
    for term in ("latency benchmark", "real-time inference", "subsecond"):
        q = f"{term} in:readme created:{start}..{as_of} archived:false fork:false"
        print("https://github.com/search?" + urlencode({"q": q, "type": "repositories", "s": "stars", "o": "desc"}))
    print(edition["repository"] + "/issues?q=is%3Aissue+is%3Aopen")
    print("Check project releases and technical blogs for other original benchmarks.")


def label_key(label):
    return project_key(label.replace("&", " and "))


def classify(value, definitions, kind):
    """Resolve existing keys or add a new category or topic from its inline definition."""
    if isinstance(value, str):
        require(value in definitions, f"Unknown {kind} {value}. Supply an inline definition.")
        return value
    require(isinstance(value, dict), f"Invalid {kind}")
    name = value["label"].strip()
    slug = value.get("key", re.sub(r"[^a-z0-9]+", "-", name.casefold()).strip("-"))
    require(re.fullmatch("[a-z0-9]+(?:-[a-z0-9]+)*", slug), f"Invalid {kind} slug")
    for key, definition in definitions.items():
        if label_key(definition["label"]) == label_key(name):
            require("key" not in value or key == slug, f"Conflicting {kind} key for {name}")
            return key
    require(slug not in definitions, f"Duplicate {kind} key {slug}")
    keys = ("group", "description") if kind == "field" else ("signal", "evidence")
    definitions[slug] = {"label": name, **{k: value[k] for k in keys}}
    return slug


def merge(data, additions, as_of, *, skipped=None):
    """Strict by default. Supply a list to collect and omit known methods."""
    edition, fields, topics, projects = deepcopy(data)
    require(day(edition["through"]) <= as_of, "Review precedes the last accepted batch")
    require(isinstance(additions, list) and (additions or skipped is not None), "Expected a nonempty JSON array")
    identities = check_identities(projects)
    accepted = []
    for r in deepcopy(additions):
        duplicate = identities.register(r)
        if duplicate:
            require(skipped is not None, duplicate)
            skipped.append(duplicate)
            continue
        require(as_of - timedelta(days=29) <= day(r["date"]) <= as_of,
                f'{r["id"]} outside the 30-day review window')
        r["field"] = classify(r["field"], fields, "field")
        r["topic"] = classify(r["topic"], topics, "topic")
        r["added"] = as_of.isoformat()
        accepted.append(r)
    if accepted:
        edition["through"] = as_of.isoformat()
    return edition, fields, topics, projects + accepted


def encode(item):
    return (json.dumps(item, ensure_ascii=False, indent=2) + "\n").encode()


def apply(data):
    # The caller verifies the complete candidate catalog before modifying tracked data.
    paths = [DATA / (key + ".json") for key in DATASETS]
    previous = {p: p.read_bytes() for p in paths}
    command = [sys.executable, str(ROOT / "tools" / "build.py")]
    try:
        for path, item in zip(paths, data):
            path.write_bytes(encode(item))
        subprocess.run(command, check=True)
        subprocess.run(command + ["--check"], check=True)
    except BaseException:
        for path, contents in previous.items():
            path.write_bytes(contents)
        subprocess.run(command, check=False)
        raise


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("batch", nargs="?", type=Path, help="JSON array of manually reviewed projects")
    parser.add_argument("--as-of", type=day, help="Review date, defaults to today in UTC")
    parser.add_argument("--apply", action="store_true", help="Write validated projects and rebuild")
    parser.add_argument("--skip-known", action="store_true", help="Report and omit known methods and repeated results")
    args = parser.parse_args()
    today = datetime.now(timezone.utc).date()
    as_of = args.as_of or today
    data = tuple(map(load, DATASETS))
    if not args.batch:
        require(not (args.apply or args.skip_known), "Supply a batch file to import")
        plan(as_of, data[0])
        return
    require(not args.apply or as_of <= today, "Cannot publish a future review")
    additions = json.loads(args.batch.read_text(encoding="utf-8"))
    skipped = [] if args.skip_known else None
    merged = merge(data, additions, as_of, skipped=skipped)
    verify(*merged)
    if skipped:
        for reason in skipped:
            print("Skipped", reason)
    count = len(merged[3]) - len(data[3])
    if not count:
        print("No new projects. Catalog unchanged.")
        return
    print(f"Validated {count} {'addition' if count == 1 else 'additions'} for {as_of}")
    for key in merged[1].keys() - data[1].keys():
        print("New category", key, merged[1][key]["label"])
    if args.apply:
        apply(merged)
    else:
        print("Preview only. Use --apply to update local files.")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, TypeError, AttributeError, OSError) as error:
        sys.exit(f"Intake failed. {error}")
