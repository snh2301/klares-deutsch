import json
import shutil
import tempfile
import unittest
from pathlib import Path

from benchmark import load_data, make_prompts, score
from build import ROOT, build, query, search, serialize, validate


def copy_sources(root):
    shutil.copytree(ROOT / "regeln", root / "regeln")
    for name in ("VERSION", "rules.schema.json"):
        shutil.copyfile(ROOT / name, root / name)


class ExportTests(unittest.TestCase):
    def setUp(self):
        self.export = build()
        self.schema = json.loads((ROOT / "rules.schema.json").read_text(encoding="utf-8"))

    def test_committed_export_is_reproducible(self):
        self.assertEqual((ROOT / "rules.json").read_bytes(),
                         serialize(self.export).encode("utf-8"))
        self.assertEqual(serialize(build()), serialize(self.export))

    def test_schema_rejects_bad_status(self):
        self.export["rules"]["zei-01"]["status"] = "immer"
        with self.assertRaisesRegex(ValueError, "status"):
            validate(self.export, self.schema, self.schema)

    def test_schema_rejects_unknown_key(self):
        self.export["rules"]["zei-01"]["remark"] = "unused"
        with self.assertRaisesRegex(ValueError, "remark"):
            validate(self.export, self.schema, self.schema)

    def test_schema_rejects_missing_sources(self):
        del self.export["rules"]["zei-01"]["sources"]
        with self.assertRaisesRegex(ValueError, "sources"):
            validate(self.export, self.schema, self.schema)

    def test_invalid_markdown_fails_build(self):
        with tempfile.TemporaryDirectory() as work:
            root = Path(work)
            copy_sources(root)
            path = root / "regeln" / "zei-01.md"
            path.write_text(path.read_text(encoding="utf-8").replace("## Grenzfall", "## Ausnahme"),
                            encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "zei-01.md"):
                build(root)

    def test_same_id_cannot_be_defined_under_another_filename(self):
        with tempfile.TemporaryDirectory() as work:
            root = Path(work)
            copy_sources(root)
            shutil.copyfile(root / "regeln" / "zei-01.md", root / "regeln" / "zei-09.md")
            with self.assertRaisesRegex(ValueError, "Dateiname, ID und Thema"):
                build(root)

    def test_locale_filter_includes_general_rules(self):
        selected = query(self.export, ("zei-01", "var-01", "var-02"), locale="de-CH")
        self.assertEqual(set(selected), {"zei-01", "var-01"})
        self.assertEqual(set(query(self.export, topic="sprachvarianten", locale="de-AT")),
                         {"var-02", "var-03"})
        self.assertEqual(query(self.export, topic="sprachvarianten", locale="de"), {})

    def test_compact_query_excludes_examples(self):
        selected = query(self.export, ("zei-01",), compact=True)
        self.assertEqual(set(selected["zei-01"]), {"status", "scope", "decision", "boundary"})
        with self.assertRaisesRegex(ValueError, "xyz-01"):
            query(self.export, ("xyz-01",))


class BenchmarkTests(unittest.TestCase):
    def setUp(self):
        self.cases, self.export = load_data()

    def test_cases_are_separate_from_rule_examples(self):
        cases = {case["id"]: case for case in self.cases}
        self.assertEqual(len(cases), len(self.cases))
        for case in self.cases:
            selected = query(self.export, case["rules"], locale=case["locale"])
            self.assertEqual(set(selected), set(case["rules"]))
            self.assertTrue(all(case["input"] not in rule["example"] for rule in selected.values()))

    def test_prompt_only_changes_rule_context(self):
        base = list(make_prompts(self.cases, self.export, "ohne"))
        enriched = list(make_prompts(self.cases, self.export, "mit"))
        for left, right in zip(base, enriched):
            self.assertEqual(left["id"], right["id"])
            self.assertTrue(right["prompt"].startswith(left["prompt"] + "\nRelevante Regeln: "))
            case = next(case for case in self.cases if case["id"] == left["id"])
            extra = right["prompt"].split("\nRelevante Regeln: ", 1)[1]
            self.assertTrue(all(answer not in extra for answer in case["accepted"]))

    def test_all_rules_have_a_language_case(self):
        actual = {rule for case in self.cases for rule in case["rules"]}
        self.assertEqual(actual, set(self.export["rules"]))

    def test_search_queries_place_expected_rule_in_top_three(self):
        searches = json.loads((ROOT / "tests" / "suchfaelle.json").read_text(encoding="utf-8"))
        for case in searches:
            with self.subTest(query=case["query"]):
                result = search(self.export, case["query"], locale=case["locale"])
                if case["expected"] is None:
                    self.assertFalse(result)
                else:
                    self.assertIn(case["expected"], result)

    def test_model_search_prompt_works_without_answer_ids(self):
        records = list(make_prompts([dict(self.cases[0], rules=["unavailable"])], self.export, "suche"))
        self.assertIn("Relevante Regeln: ", records[0]["prompt"])
        self.assertNotIn("unavailable", records[0]["prompt"])

    def test_scoring_detects_injected_failures(self):
        replies = {}
        for case in self.cases:
            replies[case["id"]] = {
                "action": case["expected"],
                "text": case["accepted"][0] if case["accepted"] else case["input"],
                "question": "Wen meint der Text?",
                "input_tokens": 1,
            }
        result = score(self.cases, replies)
        self.assertEqual(result["richtige_entscheidungen"], len(self.cases))
        self.assertEqual(result["korrekturen"], sum(c["expected"] == "korrigieren" for c in self.cases))
        self.assertEqual(result["input_tokens"], len(self.cases))
        self.assertEqual(result["bedeutung_bewertet"], 0)
        replies["v01"] = {"action": "korrigieren", "text": "Die Kinder haben versucht, einzuschlafen."}
        replies["s03"] = {"action": "vorschlagen", "text": "Laden Sie drei Dateien hoch.",
                          "bedeutung_geaendert": True}
        result = score(self.cases, replies)
        self.assertEqual(result["fehlkorrekturen"], 1)
        self.assertEqual(result["bestaetigte_bedeutungsaenderungen"], 1)
        self.assertIsNone(result["input_tokens"])


if __name__ == "__main__":
    unittest.main()
