"""P07 固定样例的边界测试，每次使用独立输入。"""
import unittest

from demo import evaluate, read


class DemoChecks(unittest.TestCase):
    def setUp(self):
        self.data = read("sample.json")
        self.runs = self.data["runs"]

    def test_expected(self):
        self.assertEqual(evaluate(self.data), read("expected.json"))

    def test_wrong_supplier_fit_despite_recommendation(self):
        old, new = evaluate(self.data)[:2]
        self.assertEqual((old["explicit_recommendation"], old["fact_assessment"]), (1, "incorrect"))
        self.assertEqual((new["explicit_recommendation"], new["fact_assessment"]), (0, "correct"))
        self.assertEqual([old["mentioned"], new["mentioned"]], [1, 1])

    def test_absent_is_not_missing(self):
        absent, lost, draft = evaluate(self.data)[2:]
        self.assertEqual(absent["explicit_recommendation"], 0)
        self.assertEqual((lost["state"], draft["state"]), ("缺证", "待上线"))
        for key in ("explicit_recommendation", "mentioned", "citation_assessment", "fact_assessment"):
            self.assertIsNone(lost[key])
            self.assertIsNone(draft[key])

    def test_blank_answer(self):
        self.runs[0]["answer"] = "  \n "
        row = evaluate(self.data)[0]
        self.assertEqual(row["state"], "缺证")
        self.assertIsNone(row["explicit_recommendation"])

    def test_no_annotations_is_not_a_negative(self):
        self.runs[0]["annotation"] = None
        row = evaluate(self.data)[0]
        self.assertEqual(row["state"], "待判读")
        self.assertIsNone(row["explicit_recommendation"])

    def test_partial_sources_only_affect_citations(self):
        self.runs[1]["annotation"]["source_scope_complete"] = False
        row = evaluate(self.data)[1]
        self.assertEqual(row["citation_assessment"], "unknown")
        self.assertEqual(row["mentioned"], 1)

    def test_link_needs_review(self):
        self.runs[0]["annotation"]["clickable_sources"] = ["示意来源，尚未逐句打开"]
        self.assertEqual(evaluate(self.data)[0]["citation_assessment"], "unknown")

    def test_distinct_prompt(self):
        self.runs[1]["prompt"] = self.runs[1]["prompt"].replace("300", "600")
        with self.assertRaisesRegex(ValueError, "另题"):
            evaluate(self.data)

    def test_duplicate_id(self):
        self.runs.append(dict(self.runs[3]))
        with self.assertRaisesRegex(ValueError, "重复"):
            evaluate(self.data)

    def test_mismatched_version(self):
        self.runs[1]["page"] = "P1"
        with self.assertRaisesRegex(ValueError, "错配"):
            evaluate(self.data)

    def test_too_early(self):
        self.runs[1]["at"] = "2026-01-06T08:59:00+08:00"
        with self.assertRaisesRegex(ValueError, "早于"):
            evaluate(self.data)

    def test_bad_page(self):
        page = self.data["page_versions"]["P2"]
        page["text"] = page["text"].replace("500", "200")
        with self.assertRaisesRegex(ValueError, "产品单"):
            evaluate(self.data)

    def test_wrong_quote(self):
        self.runs[0]["annotation"]["recommendation"] = "优先选择甲厂"
        with self.assertRaisesRegex(ValueError, "推荐依据"):
            evaluate(self.data)

    def test_non_synthetic(self):
        self.data["synthetic"] = False
        with self.assertRaisesRegex(ValueError, "合成"):
            evaluate(self.data)


if __name__ == "__main__":
    unittest.main()
