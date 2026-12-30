"""Offline regression tests for the manual intake and generated GitHub index."""
import csv
from copy import deepcopy
from datetime import date, timedelta
import io
import json
from pathlib import Path
import re
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import build
import catalog
import intake


class IntakeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.original = tuple(map(catalog.load, catalog.DATASETS))
        last = catalog.day(cls.original[0]["through"])
        cls.review = last + timedelta(days=7 - last.weekday())

    def candidate(self):
        row = deepcopy(self.original[3][0])
        row.update(id="test-record", name="Test record", date=self.review.isoformat(),
                   field={"label": "New Domain", "group": "Engineering", "description": "Test only"},
                   topic={"label": "New workload", "signal": "Published benchmark",
                          "evidence": "https://example.org/workload"},
                   source={"type": "Article", "title": "Test article",
                           "url": "https://example.org/test", "location": "Results",
                           "evidence": "https://example.org/test#results"})
        for key in ("resource", "note", "updated", "added", "previous_field"):
            row.pop(key, None)
        return row

    def check(self, rows):
        data = intake.merge(self.original, rows, self.review)
        catalog.verify(*data)
        return data

    def test_window_across_new_year(self):
        monday = date(2027, 1, 4)
        self.assertEqual(monday.weekday(), 0)
        self.assertEqual(monday - timedelta(days=29), date(2026, 12, 6))
        for age in (0, 29):
            row = self.candidate()
            row["date"] = (self.review - timedelta(days=age)).isoformat()
            data = self.check([row])
            self.assertEqual(data[3][-1]["added"], self.review.isoformat())
        for age in (30, -1):
            row = self.candidate()
            row["date"] = (self.review - timedelta(days=age)).isoformat()
            with self.assertRaisesRegex(ValueError, "window"):
                self.check([row])

    def test_new_category_and_topic_do_not_relabel_archived_entries(self):
        original = deepcopy(self.original)
        row = self.candidate()
        edition, fields, topics, entries = self.check([row])
        self.assertEqual(original, self.original)
        self.assertEqual(entries[:-1], original[3])
        self.assertEqual(edition["through"], self.review.isoformat())
        self.assertEqual(fields["new-domain"]["label"], "New Domain")
        self.assertEqual(entries[-1]["field"], "new-domain")
        self.assertNotIn("count", topics["new-workload"])
        self.assertEqual(len(fields), len(original[1]) + 1)

    def test_existing_category_is_reused(self):
        row = self.candidate()
        row["field"] = {"label": self.original[1]["space"]["label"].lower()}
        row["topic"] = "gs"
        _, fields, topics, rows = self.check([row])
        self.assertEqual(fields, self.original[1])
        self.assertEqual(topics, self.original[2])
        self.assertEqual(rows[-1]["field"], "space")

    def test_duplicates_and_colliding_slug(self):
        row = self.candidate()
        with self.assertRaisesRegex(ValueError, "Duplicate source"):
            self.check([row, row])
        row["field"]["key"] = "space"
        with self.assertRaisesRegex(ValueError, "Duplicate field"):
            self.check([row])
        with self.assertRaisesRegex(ValueError, "Duplicate source"):
            self.check([self.original[3][0]])

    def test_arxiv_id_namespace_and_version(self):
        row = self.candidate()
        row["id"] = "2701-45186"
        row["source"].update(type="Paper", url="https://arxiv.org/abs/2701.45186v1",
                             evidence="https://arxiv.org/html/2701.45186v1#S4")
        self.check([row])
        row["source"]["url"] = "https://arxiv.org/abs/2612.45186v2"
        with self.assertRaisesRegex(ValueError, "Duplicate source"):
            self.check([row])

    def test_missing_evidence_and_impossible_times(self):
        for changes in ({"ms": 0}, {"ms": float("nan")}, {"before_ms": 0.1},
                        {"timing": "Range"}, {"scope": "Amortized"}, {"field": "undefined-category"}):
            with self.subTest(changes=changes):
                row = self.candidate()
                row.update(changes)
                with self.assertRaises(ValueError):
                    self.check([row])
        row = self.candidate()
        row["source"]["evidence"] = ""
        with self.assertRaises(ValueError):
            self.check([row])


class ExportTests(unittest.TestCase):
    def test_every_project_in_readme_exactly_once(self):
        text = build.readme()
        rows = re.findall(r"\]\(docs/fields/[a-z0-9-]+\.md#p-([a-z0-9-]+)\)", text)
        self.assertCountEqual(rows, [r["id"] for r in build.RECORDS])
        for r in build.RECORDS:
            self.assertIn(r["source"]["evidence"], text)
        for field in build.FIELDS:
            self.assertIn(f"](#cat-{field})", text)
            self.assertIn(f'id="cat-{field}"', text)

    def test_site_csv_and_data_agree(self):
        site = build.index_page()
        self.assertNotRegex(site, r"\[\[[A-Z_]+\]\]")
        blob = site.split('id="data">', 1)[1].split("</script>", 1)[0]
        api = json.loads(blob)
        rows = list(csv.DictReader(io.StringIO(build.export_csv().lstrip("\ufeff"))))
        self.assertEqual(len(api["items"]), len(rows))
        for item, row in zip(api["items"], rows):
            self.assertEqual(row["id"], item["id"])
            self.assertEqual(row["evidence"], item["source"]["evidence"])
            self.assertEqual(row["reading"], item["after"])
            self.assertEqual(row["before_reading"], item["prior"])
        self.assertEqual(len(rows), len(build.RECORDS))

    def test_crossings_are_whole_tasks(self):
        for row in build.crossing():
            self.assertGreater(row["before_ms"], 1000)
            self.assertLessEqual(row["ms"], 1000)
            self.assertEqual(row["scope"], "Task")
            self.assertNotIn(row["timing"], ("Budget", "Estimate"))

    def test_timing_rendering(self):
        self.assertEqual(build.fmt(0.0197), "19.7 µs")
        self.assertEqual(build.fmt(600), "600 ms")
        self.assertEqual(build.fmt(1000), "1 s")
        self.assertEqual(build.range_text(2000, 3000), "2–3 s")
        self.assertEqual(build.range_text(30000, 60000), "30 s–1 min")
        self.assertEqual(build.before({"before_ms": None}), "—")
        self.assertEqual(build.now({"ms": 1000, "timing": "Upper bound"}), "< 1 s")

    def test_markdown_has_no_unexpanded_newline_escapes(self):
        for path in ROOT.glob("docs/fields/*.md"):
            self.assertNotIn("\\n", path.read_text(encoding="utf-8"), str(path))


if __name__ == "__main__":
    unittest.main()
