"""Offline checks for the film index, evidence and cross-source identity rules."""
from copy import deepcopy
from html.parser import HTMLParser
from pathlib import Path
import csv
import io
import re
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import build
import catalog


class IdentityTests(unittest.TestCase):
    def test_alt_paper_formats_and_repository_aliases(self):
        source = "https://arxiv.org/abs/2612.29510"
        for alt in ("https://export.arxiv.org/pdf/2612.29510v2.pdf",
                    "https://arxiv.org/html/2612.29510v1#S4.T1",
                    source + "v3?ref=home"):
            self.assertEqual(catalog.source_key(alt), source)
        repo = "https://github.com/leng-mx/spansfm"
        for alt in (repo + "/tree/main", "https://github.com/Leng-mx/SpanSfM.git",
                    repo + "/?tab=readme-ov-file#benchmark"):
            self.assertEqual(catalog.source_key(alt), repo)

    def test_same_method_with_different_spelling(self):
        rows = [
            {"id": str(i), "name": name, "source": {"url": f"https://example.org/paper/{i}"}}
            for i, name in enumerate(("InstantGS", "Instant-GS"))
        ]
        with self.assertRaisesRegex(ValueError, "Duplicate name"):
            catalog.check_identities(rows)

    def test_repository_cannot_duplicate_its_paper(self):
        repo = "https://github.com/org/research"
        paper = {"id": "one", "name": "One", "source": {"url": "https://example.org/a"},
                 "resource": repo + "/tree/main/"}
        code = {"id": "two", "name": "Library", "source": {"url": repo + ".git"}}
        with self.assertRaisesRegex(ValueError, "Duplicate repository"):
            catalog.check_identities([paper, code])
        # Separate methods in a single research library remain eligible.
        code["source"]["url"] = "https://example.org/b"
        code["resource"] = repo
        catalog.check_identities([paper, code])


class Page(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.ids = []
        self.media = []
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        item = dict(attrs)
        if "id" in item:
            self.ids.append(item["id"])
        if tag in {"script", "img", "video", "source", "audio", "track"} and "src" in item:
            self.media.append(item["src"])


class ExplorerTests(unittest.TestCase):
    def test_no_duplicate_ids_or_required_network_requests(self):
        page = Page(build.index_page())
        self.assertEqual(len(page.ids), len(set(page.ids)))
        self.assertTrue({"dial", "plot", "comparison", "cinema", "items"} <= set(page.ids))
        self.assertEqual(page.media, [])

    def test_dated_film_matches_the_benchmarks(self):
        film = catalog.load("film")
        captions = (ROOT / "assets/one-second.en.vtt").read_text()
        guide = build.film_doc()
        fields = set()
        for t, row in build.film_cases(film):
            fields.add(row["field"])
            self.assertIn(f"00:00:{t:06.3f} -->", captions)
            self.assertIn(build.now(row), captions)
            self.assertIn(build.before(row), captions)
            self.assertIn(row["name"], captions)
            self.assertIn(f'#film={row["id"]}', guide)
            self.assertIn(row["source"]["evidence"], guide)
        self.assertEqual(len(fields), 19)
        self.assertEqual(len(re.findall(r"(?m)^00:[^\n]+ --> ", captions)), 30)
        self.assertIn(" --> 00:00:50.000", captions)
        self.assertEqual(film["duration"], 50)
        for key, link in (("outro", "overview"), ("reflection", "reflection"), ("question", "question")):
            seconds = film[key]
            self.assertIn(f"00:{int(seconds)//60:02d}:{seconds%60:06.3f} -->", captions)
            self.assertIn(f"#film={link}", guide)
        for variant in ("", "-vertical"):
            path = ROOT / "assets" / f"one-second{variant}.mp4"
            with path.open("rb") as f:
                self.assertEqual(f.read(8)[4:], b"ftyp")
            self.assertTrue((path.parent / f"film-cover{variant}.jpg").exists())

    def test_film_overview_matches_export(self):
        film = catalog.load("film")
        rows = list(csv.DictReader(io.StringIO(build.film_csv().lstrip("\ufeff"))))
        self.assertEqual(len(rows), 124)
        self.assertEqual(len({r["id"] for r in rows}), len(rows))
        self.assertEqual(list(dict.fromkeys(r["field"] for r in rows)),
                         [build.FIELDS[r["field"]]["label"] for _, r in build.film_cases(film)])
        self.assertTrue(all(float(r["before_ms"]) > float(r["ms"]) for r in rows))
        self.assertEqual(sum(float(r["before_ms"]) <= 1000 for r in rows), 36)
        self.assertEqual(sum(float(r["ms"]) <= 1000 for r in rows), 109)
        self.assertEqual({r["scope"] for r in rows}, {"Task", "Step", "Stage", "First output"})
        film["sample"]["after"] += 1
        with self.assertRaisesRegex(ValueError, "Film totals"):
            build.film_sample(film)

    def test_invalid_cue_order_and_repeated_fields(self):
        film = catalog.load("film")
        invalid = deepcopy(film)
        invalid["chapters"][1]["start"] = film["chapters"][0]["at"]
        with self.assertRaisesRegex(ValueError, "Invalid film times"):
            build.film_cases(invalid)
        invalid = deepcopy(film)
        invalid["question"] = invalid["reflection"]
        with self.assertRaisesRegex(ValueError, "closing sequence"):
            build.film_cases(invalid)
        for key in ("at", "id"):
            with self.subTest(key=key):
                invalid = deepcopy(film)
                invalid["chapters"][1][key] = film["chapters"][0][key]
                with self.assertRaises(ValueError):
                    build.film_cases(invalid)


if __name__ == "__main__":
    unittest.main()
