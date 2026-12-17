# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Johnny Lemarquis (JOHLEM) — see NOTICE
"""Tests for scripts/grc.py. Run: python3 -m unittest discover -s scripts/tests"""
import csv
import os
import shutil
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import grc  # noqa: E402


class Normalise(unittest.TestCase):
    def test_hyphens_and_soft_hyphens_compare_equal(self):
        self.assertEqual(grc.normalise("ICT- related"), grc.normalise("ICT-\nrelated"))
        self.assertEqual(grc.normalise("representa­\ntive"), "representative")

    def test_quotes_and_case(self):
        self.assertEqual(grc.normalise("‘Major’ Incident"), "'major' incident")


class CheckLibrary(unittest.TestCase):
    LIB = {"requirement_nodes": [
        {"ref_id": "1", "assessable": True, "description": "the financial entity shall notify the competent authority without undue delay"},
        {"ref_id": "2", "assessable": True, "description": "this sentence does not exist anywhere in the official text at all"},
        {"ref_id": "3", "assessable": True, "description": "too short"},
        {"ref_id": "4", "assessable": False, "description": "not assessable so it is ignored by the check entirely"},
    ]}

    def test_counts(self):
        text = grc.normalise("Article 1. The financial entity shall notify the competent authority without undue delay.")
        counts, misses = grc.check_library(self.LIB, text)
        self.assertEqual(counts, {"exact": 1, "partial": 0, "missing": 1, "skipped": 1})
        self.assertEqual(misses, [("2", "missing")])


class Labels(unittest.TestCase):
    def test_status_label(self):
        self.assertEqual(grc.status_label({"status": "verified", "corrected": "no"}), "✅")
        self.assertEqual(grc.status_label({"status": "official", "corrected": "yes"}), "🟡 ❌")

    def test_reference_format(self):
        self.assertTrue(grc.RE_REF.match("nis2:23.4.a"))
        self.assertTrue(grc.RE_REF.match("ai-act:5.1.h.i"))
        self.assertFalse(grc.RE_REF.match("NIS2:23"))
        self.assertFalse(grc.RE_REF.match("nis2-23"))


class DataChecks(unittest.TestCase):
    """Run the checks on a copy of the real data with deliberate mistakes."""

    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        shutil.copytree(os.path.join(grc.ROOT, "data", "claims"), os.path.join(self.tmp, "claims"))
        self.saved = dict(grc.P)
        for key in ("claims", "sections", "corrections", "open_items"):
            grc.P[key] = os.path.join(self.tmp, "claims", os.path.basename(self.saved[key]))

    def tearDown(self):
        grc.P.clear()
        grc.P.update(self.saved)
        shutil.rmtree(self.tmp)

    def _edit_first_claim(self, **changes):
        path = grc.P["claims"]
        with open(path, encoding="utf-8", newline="") as fh:
            rows = list(csv.DictReader(fh))
        rows[0].update(changes)
        with open(path, "w", encoding="utf-8", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=grc.COLUMNS["claims"], lineterminator="\n")
            w.writeheader()
            w.writerows(rows)

    def _errors(self):
        rep = grc.Report()
        d = {k: grc.read_csv(k) for k in ("claims", "sections", "corrections", "open_items")}
        grc.check_data(d, rep, max_age=100000)
        return rep.errors

    def test_real_data_is_valid(self):
        self.assertEqual(self._errors(), [])

    def test_unknown_status(self):
        self._edit_first_claim(status="sure")
        self.assertTrue(any("unknown status" in e for e in self._errors()))

    def test_verified_needs_date(self):
        self._edit_first_claim(status="verified", checked="")
        self.assertTrue(any("need a checked date" in e for e in self._errors()))

    def test_missing_evidence_file(self):
        self._edit_first_claim(evidence="Art. 1 — `texts/eu/does-not-exist/`")
        self.assertTrue(any("does not exist" in e for e in self._errors()))


class Generated(unittest.TestCase):
    def test_generated_files_up_to_date(self):
        d = grc.load_all()
        with open(grc.P["verification_md"], encoding="utf-8") as fh:
            self.assertEqual(fh.read(), grc.render_verification(d), "run: python3 scripts/grc.py build")


class OfficialArticles(unittest.TestCase):
    """A link outside an imported library falls back to the article headings of the official text."""

    def setUp(self):
        self.saved = grc.official_text
        grc._ARTICLES.clear()
        grc.official_text = lambda folder: "Article 21\nMeasures\n  Article 23\nReporting obligations\n"

    def tearDown(self):
        grc.official_text = self.saved
        grc._ARTICLES.clear()

    def test_heading_found_and_missing(self):
        cat = {"id": "x", "official_text": "texts/eu/x"}
        self.assertTrue(grc.article_in_official_text(cat, "23"))
        self.assertFalse(grc.article_in_official_text(cat, "99"))

    def test_unreadable_text(self):
        def boom(folder):
            raise FileNotFoundError("no text")
        grc.official_text = boom
        self.assertIsNone(grc.article_in_official_text({"id": "y", "official_text": "texts/eu/y"}, "23"))


class Texts(unittest.TestCase):
    TEXT = "Preamble\nArticle 1\nSubject\ntext one\nArticle 2\nScope\ntext two\nArt. 3.\nFrench style\nArt. 1er.\n"

    def test_index_and_article(self):
        idx = grc.index_articles(self.TEXT)
        self.assertEqual(idx["1"], [2, 10])
        self.assertEqual(idx["3"], [8])
        self.assertEqual(grc.article_text(self.TEXT, "2"), "Article 2\nScope\ntext two\n")
        self.assertIsNone(grc.article_text(self.TEXT, "9"))

    def test_source_url_from_celex(self):
        tmp = tempfile.mkdtemp()
        try:
            with open(os.path.join(tmp, "SOURCE.md"), "w", encoding="utf-8") as fh:
                fh.write("- CELEX: `32022R2554`\n")
            open(os.path.join(tmp, "dora.pdf"), "wb").close()
            self.assertEqual(grc.source_url(os.path.join(tmp, "dora.pdf")),
                             "https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32022R2554")
        finally:
            shutil.rmtree(tmp)


class Calendar(unittest.TestCase):
    def test_ics_lines_are_folded(self):
        line = grc.ics_fold("DESCRIPTION:" + "é" * 100)
        for part in line.split("\r\n"):
            self.assertLessEqual(len(part.encode("utf-8")), 75)

    def test_real_calendar_is_valid(self):
        d = grc.load_all()
        rep = grc.Report()
        grc.check_data(d, rep, max_age=100000)
        self.assertFalse([e for e in rep.errors if e.startswith("deadlines")])
        ics = grc.render_ics(d)
        self.assertTrue(ics.startswith("BEGIN:VCALENDAR\r\n") and ics.endswith("END:VCALENDAR\r\n"))
        self.assertEqual(ics.count("BEGIN:VEVENT"), len(d["deadlines"]))


if __name__ == "__main__":
    unittest.main()
