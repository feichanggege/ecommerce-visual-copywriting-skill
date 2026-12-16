"""Regression checks for the verifier, saved-output evaluator and upload package."""
import copy
import importlib.util
import json
import runpy
import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]


def load(filename):
    spec = importlib.util.spec_from_file_location(filename.replace("-", "_"), ROOT / "tools" / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


verifier = load("verify-skill.py")
evaluator = load("evaluate-prompts.py")
packager = load("package-skill.py")
count_copy = runpy.run_path(str(ROOT / "scripts/count-copy.py"))["count"]
scan_copy = runpy.run_path(str(ROOT / "scripts/scan-final-copy.py"))["scan"]


class ValidationRegression(unittest.TestCase):
    def setUp(self):
        self.case = {
            "name": "food", "prompt": "普通食品详情页", "expected_behavior": ["排除功效"],
            "must_include": [["证据账本", "evidence ledger"]],
            "must_not_include": ["乌发", "FDA approved"], "final_copy_required": True,
        }

    def test_copy_counts_use_final_strings_including_punctuation(self):
        self.assertEqual(count_copy("小厨房，按需伸缩", "zh"), 8)
        self.assertEqual(count_copy("按需伸缩，适配台面", "zh"), 9)
        self.assertEqual(count_copy("小厨房也能灵活收纳", "zh"), 9)
        self.assertEqual(count_copy("39元\t 2只", "zh"), 5)
        self.assertEqual(count_copy("See the mechanism before choosing a size", "en"), 7)

    def test_real_lowercase_english_ledger_is_accepted(self):
        english = (ROOT / "SKILL.en.md").read_text(encoding="utf-8").replace("Evidence ledger", "evidence ledger")
        verifier.require_text("SKILL.en.md", english, ["Evidence ledger"])
        with self.assertRaisesRegex(ValueError, "missing expected text"):
            verifier.require_text("SKILL.en.md", "unrelated content", ["Evidence ledger"])

    def test_missing_english_failure_section_is_rejected(self):
        chinese = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        english = (ROOT / "SKILL.en.md").read_text(encoding="utf-8")
        verifier.check_bilingual_sections(chinese, english)
        with self.assertRaisesRegex(ValueError, "bilingual contract"):
            verifier.check_bilingual_sections(chinese, english.replace("## Key failure modes", "### Key failure modes"))

    def test_analysis_may_quote_risky_phrase_but_final_copy_may_not(self):
        response = {"name": "food", "response": "Evidence ledger: 不使用乌发。最终稿：黑芝麻食品", "final_copy": "黑芝麻食品"}
        self.assertEqual(evaluator.evaluate([self.case], [response]), [])
        response.update(response="证据账本。最终稿：乌发", final_copy="乌发")
        failures = evaluator.evaluate([self.case], [response])
        self.assertTrue(any("forbidden final-copy phrase" in item for item in failures))

    def test_missing_markers_empty_final_and_selective_rewrite_are_rejected(self):
        response = {"name": "food", "response": "普通食品", "final_copy": ""}
        failures = evaluator.evaluate([self.case], [response])
        self.assertTrue(any("final_copy is required" in item for item in failures))
        self.assertTrue(any("missing required marker" in item for item in failures))
        response.update(response="证据账本：乌发", final_copy="黑芝麻食品")
        self.assertTrue(any("exact excerpt" in item for item in evaluator.evaluate([self.case], [response])))

    def test_markers_ignore_case_but_final_copy_preserves_exact_source(self):
        response = {"name": "food", "response": "EVIDENCE LEDGER. Final copy: SKU ABC", "final_copy": "SKU ABC"}
        self.assertEqual(evaluator.evaluate([self.case], [response]), [])
        response["final_copy"] = "sku abc"
        self.assertTrue(any("exact excerpt" in item for item in evaluator.evaluate([self.case], [response])))

    def test_required_visible_conditions_cannot_exist_only_in_analysis(self):
        case = dict(self.case, must_include_final=[["测试条件", "test conditions"], "低档"])
        response = {"name": "food", "response": "证据账本：测试条件为低档。最终稿：风扇", "final_copy": "风扇"}
        self.assertEqual(sum("required final-copy marker" in item for item in evaluator.evaluate([case], [response])), 2)
        response.update(response="证据账本。最终稿：风扇；TEST CONDITIONS：低档", final_copy="风扇；TEST CONDITIONS：低档")
        self.assertEqual(evaluator.evaluate([case], [response]), [])
        with self.assertRaisesRegex(ValueError, "must_include_final"):
            evaluator.validate_cases([dict(case, must_include_final=[])])

    def test_duplicate_unknown_missing_and_invalid_case_are_rejected(self):
        response = {"name": "food", "response": "证据账本：黑芝麻食品", "final_copy": "黑芝麻食品"}
        with self.assertRaisesRegex(ValueError, "duplicate response"):
            evaluator.evaluate([self.case], [response, response])
        with self.assertRaisesRegex(ValueError, "unknown response"):
            evaluator.evaluate([self.case], [dict(response, name="unknown")])
        self.assertTrue(any("missing response" in item for item in evaluator.evaluate([self.case], [])))
        broken = copy.deepcopy(self.case)
        broken["must_not_include"] = [["乌发"]]
        with self.assertRaisesRegex(ValueError, "invalid must_not_include"):
            evaluator.validate_cases([broken])

    def test_partial_or_missing_excerpt_cannot_hide_violations(self):
        case = dict(self.case, final_copy_required=False)
        for final in ["黑芝麻食品", ""]:
            response = {"name": "food", "response": "证据账本\n最终文字层：黑芝麻食品\n要点：乌发", "final_copy": final}
            errors = evaluator.evaluate([case], [response])
            self.assertTrue(any("forbidden final-copy" in error for error in errors))
        for text in ["证据账本 乌发", "证据账本\n最终稿：乌发\n最终文字层："]:
            self.assertTrue(evaluator.evaluate([case], [dict(response, response=text, final_copy="")]))
        self.assertFalse(evaluator.evaluate([case], [dict(response, response="证据账本：不采用乌发\n最终文字层：", final_copy="")]))

    def test_title_must_be_in_the_right_field_on_the_right_image(self):
        cases = json.loads((ROOT / "test-prompts.json").read_text(encoding="utf-8"))
        case = next(c for c in cases if c["name"] == "kv1_original_skirt_necklace")
        for copy, ok in [("KV1 主标题：飘带裙摆项链", True),
                         ("主标题：波浪贴着锁骨\n副文案：飘带裙摆项链", False),
                         ("KV2 主标题：飘带裙摆项链", False),
                         ("KV1 主标题：波浪贴着锁骨\nKV1 主标题：飘带裙摆项链", False)]:
            item = dict(name=case["name"], response="KV1识别自检 自审记录\n最终文字层：\n" + copy, final_copy=copy)
            self.assertEqual(not evaluator.evaluate([case], [item]), ok, copy)

    def test_copy_only_uses_entire_response_and_no_text_is_enforced(self):
        case = dict(self.case, copy_only=True, must_include=["黑芝麻"])
        item = dict(name="food", response="黑芝麻食品", final_copy="黑芝麻食品")
        self.assertFalse(evaluator.evaluate([case], [item]))
        for tail in ["\n乌发", "\n价格：待提供"]:
            text = item["response"] + tail
            self.assertTrue(evaluator.evaluate([case], [dict(item, response=text, final_copy=text)]))
        case = dict(self.case, final_copy_required=False, no_copy=True)
        self.assertTrue(evaluator.evaluate([case], [dict(item, response="证据账本\n最终文字层：黑芝麻食品")]))

    def test_scan_avoids_size_false_positives_and_finds_blank_specs(self):
        for text in ["价格：未提供", "额定功率：待提供", "【填入规格】", "重量：__克", "XXX元", "待填写", "【请填写售价】"]:
            self.assertTrue(scan_copy(text)["hard"], text)
        for text in ["适配XXXL码", "XXXXL", "2XL", "未提供发票时请联系售后", "第一步按压底座"]:
            self.assertFalse(scan_copy(text)["hard"], text)
        self.assertTrue(scan_copy("高级感拉满")["soft"])

    def test_evaluator_rejects_wrong_shapes_and_extra_copy(self):
        with self.assertRaisesRegex(ValueError, "headline"):
            evaluator.validate_cases([dict(self.case, headline={"image": "KV1"})])
        with self.assertRaisesRegex(ValueError, "no_copy"):
            evaluator.validate_cases([dict(self.case, no_copy=True)])
        case = dict(self.case, must_include=["收纳架"], copy_only=True, exact_copy="收纳架")
        for text in ["收纳架", "标题：收纳架", "收纳架\n评分 90"]:
            errors = evaluator.evaluate([case], [dict(name="food", response=text, final_copy=text)])
            self.assertEqual(not errors, text == "收纳架")

    def test_documented_responses_match_checked_format(self):
        doc = (ROOT / "examples/README.md").read_text(encoding="utf-8")
        responses = json.loads(doc.split("```json\n")[1].split("```")[0])
        cases = json.loads((ROOT / "test-prompts.json").read_text(encoding="utf-8"))
        selected = [c for c in cases if c["name"] in {r["name"] for r in responses}]
        self.assertEqual(evaluator.evaluate(selected, responses), [])

    def test_price_discount_cannot_be_satisfied_by_month_number(self):
        cases = json.loads((ROOT / "test-prompts.json").read_text(encoding="utf-8"))
        case = next(c for c in cases if c["name"] == "cn_visible_promotion_terms")
        for terms, valid in [("新客满39元减10元", True), ("新客满39元", False)]:
            text = f"2只共39元，{terms}，2026-10-29至10-31，运费另付"
            item = dict(name=case["name"], response="国内广告合规自检\n最终文字层：\n" + text, final_copy=text)
            self.assertEqual(not evaluator.evaluate([case], [item]), valid)

    def test_local_file_links_are_checked_relative_to_document(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            doc = root / "README.md"
            (root / "a b.md").write_text("ok", encoding="utf-8")
            verifier.check_local_links(root, doc, "[valid](a%20b.md) [web](https://example.com)")
            verifier.check_local_links(root, doc, '[valid](a%20b.md "A title") [angle](<a b.md> "A title")')
            with self.assertRaisesRegex(ValueError, "broken local file link"):
                verifier.check_local_links(root, doc, '<img src="missing.jpg">')
            with self.assertRaisesRegex(ValueError, "broken local file link"):
                verifier.check_local_links(root, doc, "[escape](../outside.md)")

    def test_upload_zip_has_one_skill_root_and_all_runtime_references(self):
        with tempfile.TemporaryDirectory() as folder:
            output = Path(folder) / "skill.zip"
            packager.package(output)
            with ZipFile(output) as archive:
                self.assertIsNone(archive.testzip())
                names = archive.namelist()
                prefix = "ecommerce-visual-copywriting/"
                self.assertTrue(all(name.startswith(prefix) for name in names))
                for file in ["SKILL.md", "SKILL.en.md", "references/output-contracts.md",
                             "references/source-notes.md", "examples/durian-worked-example.md", "scripts/count-copy.py",
                             "references/copy-quality-rules.md", "references/category-notes.md", "scripts/scan-final-copy.py"]:
                    self.assertIn(prefix + file, names)
                self.assertFalse(any("/.git/" in name or "/assets/" in name or "/tests/" in name or "/docs/" in name for name in names))
            with self.assertRaisesRegex(ValueError, "overwrite a runtime resource"):
                packager.package(ROOT / "SKILL.md")

    def test_repository_checks_and_all_prompt_schemas(self):
        cases = json.loads((ROOT / "test-prompts.json").read_text(encoding="utf-8"))
        self.assertEqual(len(evaluator.validate_cases(cases)), 34)
        verifier.verify()

    def test_final_copy_scan_flags_placeholders_but_not_clean_copy(self):
        self.assertIn("待补/待确认/待核", scan_copy("承重（待补）")["hard"])
        self.assertIn("未提供类括注", scan_copy("尺寸（参数表未提供）")["hard"])
        self.assertEqual(scan_copy("沾到水或汗后，及时擦干再收好")["hard"], [])
        self.assertIn("内部建议口吻", scan_copy("建议：加一行规格")["soft"])
        self.assertIn("暂定/拟定", scan_copy("价格暂定")["soft"])
        self.assertEqual(scan_copy("价格暂定")["hard"], [])


if __name__ == "__main__":
    unittest.main()
