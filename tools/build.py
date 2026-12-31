"""Render the GitHub catalog, benchmark sheets, CSV, charts and offline explorer."""
from __future__ import annotations

import argparse
from collections import defaultdict
import csv
from datetime import timedelta
from hashlib import sha256
from html import escape
import io
import json
import re
import sys
from urllib.parse import quote, urlsplit
from xml.etree import ElementTree as ET

import art
from catalog import ROOT, ROUTES, SCOPES, DATASETS, day, load, require, verify

BOOK, FIELDS, TOPICS, RECORDS = map(load, DATASETS)
# Preserve the order of the groups when a new field joins an existing one.
GROUPS = list(dict.fromkeys(field["group"] for field in FIELDS.values()))
FIELDS = dict(sorted(FIELDS.items(), key=lambda pair: GROUPS.index(pair[1]["group"])))
REPO = BOOK["repository"]
SITE = BOOK["website"]
SNAPSHOT = BOOK["snapshot_through"]
MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()


def project_count(n):
    return f"{n} project" if n == 1 else f"{n} projects"


def by_intake():
    grouped = defaultdict(list)
    for r in RECORDS:
        grouped[r.get("added", SNAPSHOT)].append(r)
    return {k: sorted(grouped[k], key=lambda r: r["date"], reverse=True)
            for k in sorted(grouped, reverse=True)}


def pretty(iso):
    d = day(iso)
    return f"{d.day} {MONTHS[d.month - 1]} {d.year}"


def number(n):
    return f"{n:.6f}".rstrip("0").rstrip(".")


def fmt(ms):
    if ms is None:
        return "—"
    for unit, scale in (("h", 3600000), ("min", 60000)):
        if ms >= scale and ms % scale == 0:
            return f"{number(ms / scale)} {unit}"
    if ms >= 1000:
        return number(ms / 1000) + " s"
    if ms < 0.1:
        return number(ms * 1000) + " µs"
    return number(ms) + " ms"


def range_text(lo, hi):
    a, b = fmt(lo), fmt(hi)
    if a.split()[-1] == b.split()[-1]:
        a = a.split()[0]
    return a + "–" + b


def now(r):
    if r["timing"] == "Range":
        return range_text(r["lower_ms"], r["ms"])
    prefix = {"Upper bound": "< ", "Estimate": "est. ", "Approximate": "≈ ",
              "Budget": "budget "}.get(r["timing"], "")
    return prefix + fmt(r["ms"])


def before(r):
    kind = r.get("baseline_timing")
    if kind == "Range":
        return range_text(r["before_ms"], r["before_max_ms"])
    return {"Budget": "budget ", "Approximate": "≈ "}.get(kind, "") + fmt(r["before_ms"])


def clock_md(r):
    result = f'[**{escape(now(r))}**]({r["source"]["evidence"]})'
    value = result if r["before_ms"] is None else before(r) + " → " + result
    return value.replace(" ", "\u00a0")


def ref(r, prefix=""):
    return f'{prefix}fields/{r["field"]}.md#p-{r["id"]}'


def resource_label(url):
    domain = urlsplit(url).hostname
    return {"github.com": "Repo", "gitlab.com": "Repo", "huggingface.co": "Model"}.get(domain, "Project")


def source_links(r):
    s = r["source"]
    kind = {"Repository": "Repo", "Paper": "Paper", "Article": "Blog"}[s["type"]]
    links = [f'[{kind}]({s["url"]})']
    if r.get("resource"):
        links.append(f'[{resource_label(r["resource"])}]({r["resource"]})')
    return "\u00a0·\u00a0".join(links)


def entries(records, field):
    rows = [r for r in records if r["field"] == field]
    # Most recently added batch first. Preserve the editor's ordering within it.
    return sorted(rows, key=lambda r: r.get("added", SNAPSHOT), reverse=True)


def crossing():
    return [r for r in RECORDS if r["scope"] == "Task" and
            (r["before_ms"] or 0) > 1000 >= r["ms"] and
            r.get("baseline_timing") != "Budget" and r["timing"] not in ("Budget", "Estimate")]


def section(key):
    return "cat-" + key


def table(rows, prefix="docs/"):
    t = ["| Project | Task | Baseline → Result | Links |", "|:---|:---|---:|:---|"]
    for r in rows:
        tag = "" if r["scope"] == "Task" else f' `{r["scope"]}`'
        t.append(f'| [{r["name"]}]({ref(r, prefix)}) | {r["task"]}{tag} | {clock_md(r)} | {source_links(r)} |')
    return "\n".join(t)


def readme():
    added, batch = next(iter(by_intake().items()))
    duration = load("film")["duration"]
    groups = defaultdict(list)
    for key, field in FIELDS.items():
        groups[field["group"]].append(f'[{field["label"]}](#{section(key)})')
    contents = [f'- **{group}** · ' + ' · '.join(links) for group, links in groups.items()]
    parts = [
        '<img align="right" width="64" height="64" src="assets/mark.svg" alt="">',
        f'# {BOOK["name"]}',
        "A curated list of papers and projects that cut latency to milliseconds or a few seconds.",
        f'**[Explore the list]({SITE})** · [Watch the film · {duration}s]({SITE}#film=1) · '
        f'[Latency map]({SITE}#view=map) · [Compare 3D]({SITE}#compare=45186,29510,spansfm)',
        '[Latest additions](docs/recent.md) · [Subsecond tasks](docs/crossing.md) · '
        '[CSV](data/projects.csv) · [Contribute](CONTRIBUTING.md)',
        f'**{len(RECORDS)}** projects · **{len(FIELDS)}** categories · '
        f'[{len(batch)} added on {pretty(added)}]({SITE}#batch={added})',
        '<a id="fields"></a>', "## Contents", "\n".join(contents),
        "Project names link to setup details. Results link to original measurements. [Timing guide](docs/method.md#clock)",
    ]
    for key, f in FIELDS.items():
        parts += [f'<a id="{section(key)}"></a>', f'## {f["label"]}',
                  table(entries(RECORDS, key)), '[↑ Contents](#fields)']
    parts += [
        "## Resources",
        "- [Film chapters and sources](docs/film.md) · [Compare 3D workloads](docs/origins.md)\n"
        "- [Acceleration techniques](docs/methods.md) · [Topic activity](docs/topics.md) · [Selection criteria](docs/method.md)\n"
        "- [Reproduction data](docs/lab.md) · [Open problems](docs/ideas.md)\n"
        "- [JSON](data/projects.json) · [Data dictionary](data/README.md) · [Offline explorer](index.html)",
        "## Contributing",
        f'[Suggest a project]({REPO}/issues/new?template=project.yml) or '
        '[submit a pull request](CONTRIBUTING.md) with the original timing, workload and hardware.',
    ]
    return "\n\n".join(parts) + "\n"


def field_doc(key, field):
    rows = entries(RECORDS, key)
    index = [f'[{r["name"]}](#p-{r["id"]})' for r in rows]
    parts = [
        f'[Awesome One Second](../../README.md) / [All categories](../../README.md#fields) / {field["label"]}',
        '<a id="overview"></a>', f'# {field["label"]}',
        f'{field["description"]}.',
        f'**{project_count(len(rows))}** · [Filter in explorer]({SITE}#field={key}) · [Timing definitions](../method.md#clock)',
        " · ".join(index),
    ]
    for r in rows:
        i, s, topic = r["id"], r["source"], TOPICS[r["topic"]]
        stamp = r["date"] + (" · updated " + r["updated"] if "updated" in r else "")
        title = s["title"].replace("[", r"\[").replace("]", r"\]")
        links = [source_links(r), f'[{s["location"]}]({s["evidence"]})',
                 f'[{topic["label"]}](../topics.md#t-{r["topic"]})']
        if i in ("spansfm", "weng"):
            links.append('[Reproduction](../lab.md#' + ("span" if i == "spansfm" else "pen") + ')')
        links.append('[↑ Index](#overview)')
        lines = [
            "| Metric | Benchmark |", "|:---|:---|",
            f'| {SCOPES[r["scope"]]} | {r["task"]} |',
            f'| Time | {clock_md(r)} |',
            f'| Baseline | {r["baseline"]} |',
            f'| Setup | {r["setup"]} |',
            f'| Method | {r["method"]} |',
            f'| Trade-offs | {r["caveat"]} |',
        ]
        if r.get("note"):
            lines.append(f'| Comparison | {r["note"]} |')
        parts += [f'<a id="p-{i}"></a>', f'## {r["name"]}',
                  f'[{title}]({s["url"]}) · {stamp}', "\n".join(lines), " · ".join(links)]
    moved = [r for r in RECORDS if r.get("previous_field") == key]
    if moved:
        parts.append("## Reclassified projects")
    for r in moved:
        parts += [f'<a id="p-{r["id"]}"></a>',
                  f'[{r["name"]}]({r["field"]}.md#p-{r["id"]}) · {FIELDS[r["field"]]["label"]}']
    return "\n\n".join(parts) + "\n"


def crossing_doc():
    rows = crossing()
    parts = ["[Awesome One Second](../README.md#fields)", "# Subsecond tasks",
             f'**{len(rows)} complete tasks** with a baseline above one second and a reported result at or below one second. '
             'Inputs, devices and preprocessing can differ. Each project links to the exact conditions.',
             f'[Filter in explorer]({SITE}#scope=Task&time=cross) · [Timing definitions](method.md#clock)']
    for k, f in FIELDS.items():
        subset = entries(rows, k)
        if subset:
            parts += [f'## {f["label"]}', table(subset, "")]
    return "\n\n".join(parts) + "\n"


def recent_doc():
    parts = ["[Awesome One Second](../README.md#fields)", "# Latest additions",
             f'[Explore the latest additions]({SITE}#batch=latest) · [Sort by publication date]({SITE}#sort=recent) · [Suggest a project](../CONTRIBUTING.md)']
    for added, batch in by_intake().items():
        start = day(added) - timedelta(days=29)
        parts += [f"## {pretty(added)} · {project_count(len(batch))}"]
        parts += [f'Release window {start} to {added} UTC · [Explore these projects]({SITE}#batch={added})']
        lines = ["| Published | Project | Category | Baseline → Result | Scope |", "|:---|:---|:---|---:|:---|"]
        for r in batch:
            lines.append(f'| {r["date"]} | [{r["name"]}]({ref(r)}) | {FIELDS[r["field"]]["label"]} | {clock_md(r)} | {r["scope"]} |')
        parts.append("\n".join(lines))
    return "\n\n".join(parts) + "\n"


def methods_doc():
    parts = ["[Awesome One Second](../README.md#fields)", "# Acceleration techniques"]
    parts.append(" · ".join(f"[{name}](#m{j})" for j, name in enumerate(ROUTES, 1)))
    for j, route in enumerate(ROUTES, 1):
        rows = [r for r in RECORDS if r["route"] == route]
        parts += [f'<a id="m{j}"></a>', f"## {route}",
                  f'[{project_count(len(rows))} in explorer]({SITE}#route={quote(route)})']
        lines = ["| Project | Technique | Scope | Result |", "|:---|:---|:---|---:|"]
        for r in rows:
            lines.append(f'| [{r["name"]}]({ref(r)}) | {r["method"]} | {r["scope"]} | {escape(now(r))} |')
        parts.append("\n".join(lines))
    return "\n\n".join(parts) + "\n"


def topics_doc():
    lines = [
        "[Awesome One Second](../README.md#fields)", "", "# Topic activity", "",
        f'{BOOK["snapshot_size"]:,} arXiv records · {BOOK["snapshot_from"]} to {SNAPSHOT} UTC · '
        '[Method](method.md#interest) · [Search patterns](../data/topics.json) · [Paper IDs](../data/matches.csv)', "",
        "Counts measure mentions in titles or abstracts. Topics overlap. A separate evidence link covers topics added after this snapshot.", "",
        "| Topic | Matches or evidence | Projects |", "|:---|---:|:---|",
    ]
    for key, topic in sorted(TOPICS.items(), key=lambda x: -x[1].get("count", 0)):
        rows = [r for r in RECORDS if r["topic"] == key]
        links = " · ".join(f'[{r["name"]}]({ref(r)})' for r in rows)
        count = f'{topic["count"]:,}' if "count" in topic else f'[{topic["signal"]}]({topic["evidence"]})'
        lines.append(f'| <a id="t-{key}"></a>{topic["label"]} | {count} | {links} |')
    return "\n".join(lines) + "\n"


# Both exports share one column order, including optional values and formatted times.
COLUMNS = ("id name date updated field topic papers route task scope timing ms lower_ms reading baseline "
           "before_ms before_reading setup method caveat note source_type title source evidence location resource added baseline_timing before_max_ms").split()
CSV_KEYS = dict.fromkeys(COLUMNS)
CSV_KEYS.update(field="field_name", topic="topic_name", papers="heat", reading="after",
                before_reading="prior", source_type="source.type", title="source.title",
                source="source.url", evidence="source.evidence", location="source.location")


def item(r):
    topic = TOPICS[r["topic"]]
    return dict(r, field_name=FIELDS[r["field"]]["label"], topic_name=topic["label"],
                heat=topic.get("count"), after=now(r), prior=before(r),
                added=r.get("added", SNAPSHOT), resource_label=resource_label(r["resource"]) if "resource" in r else None)


def export_csv(records=None, columns=COLUMNS):
    if records is None:
        records = RECORDS
    f = io.StringIO(newline="")
    w = csv.writer(f, lineterminator="\n")
    w.writerow(columns)
    for record in records:
        r = item(record)
        row = []
        for col in columns:
            key = CSV_KEYS[col]
            value = r
            for part in (key or col).split("."):
                value = value.get(part, "")
            if isinstance(value, str):
                require(not value.startswith(("=", "+", "-", "@", "\t", "\r")), f"Check CSV cell {r['id']}/{col}")
            row.append(value)
        w.writerow(row)
    return "\ufeff" + f.getvalue()


def film_cases(film):
    """The published film is a dated selection. Later fields can join the live list."""
    cutoff = day(film["edition"])
    require(cutoff <= day(BOOK["through"]), "Film date is after the catalog date")
    require(0 < film["outro"] < film["reflection"] < film["question"] < film["duration"],
            "Invalid closing sequence")
    by_id = {r["id"]: r for r in RECORDS}
    rows, seen, previous = [], set(), 0
    for cue in film["chapters"]:
        require(previous < cue["start"] < cue["at"] < film["outro"], "Invalid film times")
        previous = cue["at"]
        r = by_id.get(cue["id"])
        require(r and day(r.get("added", SNAPSHOT)) <= cutoff, "Unknown film project")
        require(r["field"] not in seen, "Duplicate film chapter")
        require(is_film_pair(r), "Missing film comparison")
        seen.add(r["field"])
        rows.append((cue["at"], r))
    require(rows, "Missing film chapters")
    return rows


def is_film_pair(r):
    return (r["before_ms"] is not None and r["timing"] == "Reported"
            and r.get("baseline_timing", "Reported") == "Reported")


def film_sample(film):
    """Keep later additions out of the film, even if the paper predates the cut."""
    catalog = [r for r in RECORDS if r.get("added", SNAPSHOT) <= film["edition"]]
    order = [r["field"] for _, r in film_cases(film)]
    require(set(order) == {r["field"] for r in catalog}, "Missing field in the film")
    pairs = [r for r in catalog if is_film_pair(r)]
    counts = dict(catalog=len(catalog), paired=len(pairs),
                  before=sum(r["before_ms"] <= 1000 for r in pairs),
                  after=sum(r["ms"] <= 1000 for r in pairs))
    require(counts == film["sample"], "Film totals disagree with the dated catalog")
    # Order exactly as the dots on screen, top to bottom and then left to right.
    return sorted(pairs, key=lambda r: (order.index(r["field"]), r["before_ms"] > 1000,
                                        r["ms"] > 1000, r["ms"]))


def film_csv():
    columns = "id field name scope task baseline before_ms ms setup caveat source evidence".split()
    return export_csv(film_sample(load("film")), columns)


def film_doc():
    film = load("film")
    rows = film_cases(film)
    sample = film_sample(film)
    stats = film["sample"]
    lines = [
        "[Awesome One Second](../README.md#fields) / [Timing guide](method.md#clock)", "",
        "# What fits in one second?", "",
        f'[Watch the film]({SITE}#film=1) · {film["duration"]} seconds · {pretty(film["edition"])}', "",
        f"[![Watch the project film](../assets/film-cover.jpg)]({SITE}#film=1)", "",
        f'[All {len(rows)} fields]({SITE}#film=overview) · [Time to try again]({SITE}#film=reflection) · '
        f'[Closing question]({SITE}#film=question) · [Download the comparisons](../data/film-comparisons.csv)', "",
        "## From 13 minutes to less than a second", "",
        "With camera poses supplied, the original 3D Gaussian Splatting method takes 820 seconds to fit a scene. "
        "InstantGS takes 600 milliseconds on its fast preset. These are means over nine scenes. "
        "The [benchmark](fields/space.md#p-29510) also reports a small drop in image quality. "
        "The cottage is a point-cloud illustration.", "",
        f"## {len(rows)} fields, one example each", "",
        "An open circle marks the baseline. A blue dot moves to the new time. The orange line marks one second "
        "on a logarithmic scale. Select a timestamp to pause on a result. Choose a chapter in the player "
        "to see the full movement. Each project links to its setup and trade-offs, each result to the original measurement.", "",
        "| Cue | Field | Project | Scope | Baseline → Result |", "|:---|:---|:---|:---|---:|",
    ]
    for seconds, r in rows:
        stamp = f"{int(seconds)//60}:{seconds%60:06.3f}"
        lines.append(f'| [{stamp}]({SITE}#film={r["id"]}) | {FIELDS[r["field"]]["label"]} | '
                     f'[{r["name"]}]({ref(r)}) | {SCOPES[r["scope"]]} | {clock_md(r)} |')
    lines += [
        "", '<a id="paired"></a>', "", "## How many fit in a second?", "",
        f'The [overview]({SITE}#film=overview) includes **{stats["paired"]} of {stats["catalog"]} projects** '
        "with directly reported times for both methods. Each dot represents one project. "
        "The same dots stay in place as the comparison moves from baseline to result.", "",
        f'**{stats["before"]} → {stats["after"]}** timings at or below one second across {len(rows)} fields. '
        "This selection includes full tasks, individual steps, pipeline stages and first outputs. "
        "The catalog seeks speedups, so these counts describe the selected work. "
        "Hardware, inputs and quality can differ across comparisons.", "",
        "| Field | Paired projects | Baseline ≤ 1 s | Result ≤ 1 s |",
        "|:---|---:|---:|---:|",
    ]
    for _, row in rows:
        field = row["field"]
        group = [x for x in sample if x["field"] == field]
        lines.append(f'| [{FIELDS[field]["label"]}](fields/{field}.md) | {len(group)} | '
                     f'{sum(x["before_ms"] <= 1000 for x in group)} | {sum(x["ms"] <= 1000 for x in group)} |')
    lines += [
              f'| **Total** | **{len(sample)}** | **{stats["before"]}** | **{stats["after"]}** |', "",
              "The [comparison data](../data/film-comparisons.csv) follows the order of the dots, row by row. "
              "The count excludes approximations, ranges, budgets, estimates, amortized costs and missing baselines.", "",
              "## What would you try if it took one second?", "",
              "At 13 minutes and 40 seconds, you have time to step away. At 0.6 seconds, you can adjust a setting "
              "and try again while the idea is still fresh.", "",
              "## Downloads", "",
              f"[Landscape MP4]({SITE}assets/one-second.mp4) · "
              f"[Portrait MP4]({SITE}assets/one-second-vertical.mp4) · "
              "[English captions](../assets/one-second.en.vtt)", "",
              "Original instrumental score and sound effects created with Sound."]
    return "\n".join(lines) + "\n"


def index_page():
    film = load("film")
    # Edits can share the same date and runtime. Only refresh the assets that changed.
    media = ("one-second.mp4", "one-second-vertical.mp4", "one-second.en.vtt",
             "film-cover.jpg", "film-cover-vertical.jpg")
    film["versions"] = {name: sha256((ROOT / "assets" / name).read_bytes()).hexdigest()[:12]
                        for name in media}
    runtime = f'{film["duration"] // 60}:{film["duration"] % 60:02d}'
    added, batch = next(iter(by_intake().items()))
    payload = {"film": film, "edition": BOOK, "fields": FIELDS, "scopes": SCOPES, "routes": list(ROUTES),
               "items": [item(r) for r in RECORDS], "columns": CSV_KEYS}
    web = ROOT / "web"
    def get(name):
        return (web / name).read_text(encoding="utf-8").strip()
    # Escape HTML-sensitive characters in inline JSON even if a future source title
    # includes literal markup. Website text is inserted with textContent.
    blob = json.dumps(payload,ensure_ascii=False,separators=(",",":")).replace("<","\\u003c").replace(">","\\u003e").replace("&","\\u0026")
    code = "\n\n".join(get(filename) for filename in ("dial.js","map.js","compare.js","film.js","app.js"))
    styles = get("style.css")+"\n"+get("studio.css")
    parts={"STYLES":styles, "CODE":code, "DATA":blob, "SITE":SITE, "FILM_DATE":pretty(film["edition"]),
           "REPO":REPO,"COUNT":str(len(RECORDS)), "FIELD_COUNT":str(len(FIELDS)),
           "LATEST_DATE":pretty(added), "LATEST_COUNT":str(len(batch)), "RUNTIME":runtime,
           "AS_OF":pretty(BOOK["through"]), "SNAPSHOT":pretty(SNAPSHOT), "CROSSING":str(len(crossing()))}
    result = get("template.html")
    for key,value in parts.items():
        result=result.replace("[["+key+"]]",value)
    return result+"\n"


def check_links(outputs):
    docs = {p.resolve(): p.read_text(encoding="utf-8") for p in ROOT.rglob("*.md") if not {".git", ".venv", "node_modules"}.intersection(p.parts)}
    docs.update({(ROOT/k).resolve():v for k,v in outputs.items() if k.endswith(".md")})
    for doc,body in docs.items():
        ids=re.findall(r'<a id="([^"]+)"',body)
        require(len(ids)==len(set(ids)), f"Duplicate anchors in {doc.name}")
        for link in re.findall(r"\]\(([^)]+)\)",body):
            u=urlsplit(link)
            if u.scheme:
                require(u.scheme == "https", f"Unexpected URL {link}")
                continue
            path=(doc.parent/u.path).resolve() if u.path else doc
            require(path.is_relative_to(ROOT) and (path.exists() or str(path.relative_to(ROOT)) in outputs), f"{doc.name} → {link}")
            if u.fragment and path in docs:
                text=docs[path]
                require((f'id="{u.fragment}"' in text) or re.search(r"^#+ "+re.escape(u.fragment)+r" *$",text,re.M), f"Broken anchor {doc.name} → {link}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check",action="store_true",help="Fail on missing, stale or invalid generated files")
    args = parser.parse_args()
    matched = verify(BOOK, FIELDS, TOPICS, RECORDS)
    print(f"{len(RECORDS)} projects · {len(FIELDS)} categories · {len(TOPICS)} topics · {matched} matching papers")
    outputs = {"README.md":readme(),"docs/crossing.md":crossing_doc(),
               "docs/film.md":film_doc(),"docs/recent.md":recent_doc(),"docs/methods.md":methods_doc(),"docs/topics.md":topics_doc(),
               "data/projects.csv":export_csv(), "data/film-comparisons.csv":film_csv(), "index.html":index_page(),
               "assets/mark.svg":art.logo(), "assets/cover.svg":art.cover(RECORDS,FIELDS),"assets/span.svg":art.sceneplot(),
               "assets/pen.svg":art.penplot()}
    outputs.update({f"docs/fields/{k}.md":field_doc(k,d) for k,d in FIELDS.items()})
    check_links(outputs)
    for name, body in outputs.items():
        if name.endswith(".svg"):
            ET.fromstring(body)
        p=ROOT/name
        if args.check:
            require(p.is_file() and p.read_bytes()==body.encode(), f"Stale or missing {name}")
        else:
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(body.encode())
    print("Verified" if args.check else "Built",len(outputs),"files · local links OK")


if __name__ == "__main__":
    try:
        main()
    except ValueError as e:
        sys.exit(str(e))
