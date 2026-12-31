"""Data model and integrity checks shared by the catalog and manual intake tools."""
from __future__ import annotations

from collections import Counter
import csv
from datetime import date, timedelta
import json
import math
from pathlib import Path
import re
import unicodedata
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
SCOPES = {
    "Task": "Full task",
    "Step": "One step",
    "First output": "First output",
    "Stage": "Stage",
    "Amortized": "Amortized",
}
ROUTES = (
    "Caching and precomputation",
    "Search and pruning",
    "Compact representations",
    "Distillation and fewer steps",
    "Direct prediction",
    "Kernels and parallelism",
    "Scheduling and pipelining",
)
TIMINGS = ("Reported", "Approximate", "Upper bound", "Range", "Estimate", "Budget", "Amortized")
DATASETS = ("edition", "fields", "topics", "projects")


def load(name):
    return json.loads((DATA / f"{name}.json").read_text(encoding="utf-8"))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def number(value):
    return type(value) in (float, int) and value > 0 and math.isfinite(value)


def string(value, field):
    require(isinstance(value, str) and value and value.strip() == value, f"Empty or untrimmed {field}")
    require(not re.search(r"[\x00-\x1f|]", value), f"Invalid table text for {field}")
    require(not re.search(r"[\u3400-\u9fff]", value), f"Use English in {field}")


def link(url):
    u = urlsplit(url)
    require(u.scheme == "https" and u.hostname and not u.username, f"Bad URL {url}")
    require(not re.search(r'[\s<>"|()]', url), f"Escape special characters in URL {url}")


def day(text):
    d = date.fromisoformat(text)
    require(d.isoformat() == text, f"Use YYYY-MM-DD for {text}")
    return d


def source_key(url):
    """Collapse paper versions, alternate paper views and GitHub repository aliases."""
    parts = urlsplit(url)
    path = parts.path.rstrip("/")
    if parts.hostname in ("arxiv.org", "www.arxiv.org", "export.arxiv.org"):
        match = re.fullmatch(r"/(?:abs|html|pdf)/(\d{4}\.\d{4,5})(?:v\d+)?(?:\.pdf)?", path, re.I)
        if match:
            return "https://arxiv.org/abs/" + match[1]
    if parts.hostname in ("github.com", "www.github.com"):
        repo = "/".join(path.strip("/").split("/")[:2]).casefold().removesuffix(".git")
        return "https://github.com/" + repo
    return url.split("#")[0].rstrip("/").casefold()


def project_key(name):
    """Match spacing and punctuation changes, preserving non-Latin letters and digits."""
    normalized = unicodedata.normalize("NFKC", name).casefold()
    return "".join(c for c in normalized if c.isalnum() or c in "+#")


class Identities:
    """Use the same identity rules for a batch preview and the complete catalog."""
    def __init__(self):
        self.ids = {}
        self.sources = {}
        self.names = {}
        self.implementations = {}

    def register(self, row):
        """Return a duplicate diagnostic or remember a new method."""
        uid = row["id"]
        key = source_key(row["source"]["url"])
        name = project_key(row["name"])
        require(name, f"Empty project name for {uid}")
        require(uid not in self.ids or self.ids[uid] == key, f"Conflicting source for ID {uid}")
        if key in self.sources:
            return f"Duplicate source for {uid} and {self.sources[key]}"
        if name in self.names:
            return f"Duplicate name for {uid} and {self.names[name]}"
        # A paper and its standalone repository are one entry, in either order.
        # Distinct papers can share an implementation.
        if key in self.implementations:
            return f"Duplicate repository for {uid} and {self.implementations[key]}"
        if row.get("resource"):
            resource = source_key(row["resource"])
            if resource.startswith("https://github.com/"):
                if resource in self.sources:
                    return f"Duplicate repository for {uid} and {self.sources[resource]}"
                self.implementations.setdefault(resource, uid)
        self.ids[uid] = key
        self.sources[key] = uid
        self.names[name] = uid
        return None


def check_identities(projects):
    index = Identities()
    for row in projects:
        duplicate = index.register(row)
        require(duplicate is None, duplicate)
    return index


def verify(edition, fields, topics, projects):
    first, through = day(edition["from"]), day(edition["through"])
    freeze = day(edition["snapshot_through"])
    require(first <= freeze <= through, "Invalid dates")
    require((freeze - day(edition["snapshot_from"])).days == 29, "Invalid activity window")
    link(edition["repository"])
    link(edition["website"])
    for key, f in fields.items():
        require(re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", key), f"Invalid field slug {key}")
        for prop in ("label", "group", "description"):
            string(f[prop], f"{key}.{prop}")
    require(len({f["label"].casefold() for f in fields.values()}) == len(fields), "Duplicate category")
    for key, possibilities in (("field", fields), ("topic", topics)):
        require({r[key] for r in projects} == set(possibilities), f"Unknown or unused {key}")
    index = {r["id"]: r for r in projects}
    require(len(projects) == len(index) >= 100, "Missing projects or duplicate IDs")
    check_identities(projects)
    picks = edition["picks"]
    require(set(picks) <= index.keys() and len(set(picks)) == len(picks), "Unknown or duplicate pick")
    for i, r in index.items():
        require(re.fullmatch(r"[a-z0-9-]+", i), f"Invalid ID {i}")
        published = day(r["date"])
        added = day(r.get("added", edition["snapshot_through"]))
        require(freeze <= added <= through, f"{i} outside review range")
        require(added - timedelta(days=29) <= published <= added, f"{i} outside 30-day intake window")
        if "updated" in r:
            require(published <= day(r["updated"]) <= through, f"{i} invalid update")
        require(r["route"] in ROUTES and r["scope"] in SCOPES, f"{i} invalid route or scope")
        require(number(r["ms"]), f"Missing time for {i}")
        before = r["before_ms"]
        require(before is None or (number(before) and before > r["ms"]), f"Check baseline for {i}")
        require(r["timing"] in TIMINGS, f"Unknown timing {i}")
        require((r["scope"] == "Amortized") == (r["timing"] == "Amortized"), f"Amortization {i}")
        require(("lower_ms" in r) == (r["timing"] == "Range"), f"Range {i}")
        if "lower_ms" in r:
            require(number(r["lower_ms"]) and r["lower_ms"] < r["ms"], f"Invalid range {i}")
        kind = r.get("baseline_timing", "Reported")
        require(kind in ("Reported", "Approximate", "Budget", "Range"), f"Baseline type {i}")
        require(("before_max_ms" in r) == (kind == "Range"), f"Baseline range {i}")
        if kind != "Reported":
            require(before is not None, f"{i} missing baseline value")
        if kind == "Range":
            require(number(r["before_max_ms"]) and r["before_max_ms"] > before, f"Bad range {i}")
        for k in ("task", "name", "baseline", "method", "setup", "caveat", "note"):
            if k == "note" and k not in r:
                continue
            string(r[k], f"{i}.{k}")
        source = r["source"]
        require(source["type"] in ("Paper", "Repository", "Article"), f"Bad source type for {i}")
        for k in ("title", "location"):
            string(source[k], f"{i}.{k}")
        for url in (source["url"], source["evidence"], r.get("resource", source["url"])):
            link(url)
        if urlsplit(source["url"]).hostname == "arxiv.org":
            match = re.fullmatch(r"https://arxiv\.org/abs/(\d{4}\.\d{5})v1", source["url"])
            require(source["type"] == "Paper" and match, f"Use the arXiv v1 URL for {i}")
            paper = match[1]
            require(i == (paper.split(".")[1] if paper.startswith("2612.") else paper.replace(".", "-")),
                    f"Project ID does not match arXiv for {i}")
            pattern = r"https://arxiv\.org/(?:html|pdf)/" + re.escape(paper) + r"v1#.+"
            require(re.fullmatch(pattern, source["evidence"]), f"Missing v1 evidence anchor for {i}")
        elif source["type"] == "Repository" and urlsplit(source["url"]).hostname == "github.com":
            require(source["evidence"].startswith(source["url"].rstrip("/") + "/blob/") and
                    re.search(r"/blob/[0-9a-f]{40}/.+#.+", source["evidence"]), f"Pin the benchmark for {i}")
    counts, seen = Counter(), set()
    with (DATA / "matches.csv").open(encoding="utf-8") as f:
        for hit in csv.DictReader(f):
            aid, keys = hit["arxiv_id"], hit["topics"].split()
            require(re.fullmatch(r"2612\.\d{5}", aid) and aid not in seen, aid)
            require(keys and len(keys) == len(set(keys)) and set(keys) <= topics.keys(), aid)
            seen.add(aid)
            counts.update(keys)
    require(len(seen) <= edition["snapshot_size"], "Invalid study population")
    for key, t in topics.items():
        require(re.fullmatch(r"[a-z0-9-]+", key), f"Bad topic slug {key}")
        string(t["label"], key)
        if "pattern" in t:
            require(t["count"] == counts[key] and counts[key] > 0, f"Check activity for {key}")
            re.compile(t["pattern"])
        else:
            require(not counts[key] and "count" not in t, f"{key} cannot claim snapshot counts")
            string(t["signal"], f"{key}.signal")
            link(t["evidence"])
    return len(seen)
