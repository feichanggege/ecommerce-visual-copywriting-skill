#!/usr/bin/env python3
"""Check saved agent responses; no API calls and no model-generated test results."""
from __future__ import annotations

import argparse
import json
import re
import runpy
from pathlib import Path


scan = runpy.run_path(str(Path(__file__).resolve().parents[1] / "scripts/scan-final-copy.py"))["scan"]
# Test transcripts end with a single copy section. Never trust a hand-picked substring.
FINAL = re.compile(r"(?:最终文字层|最终稿|final copy)[ \t]*[:：]", re.I)
HEADLINE = re.compile(r"^[ \t]*(?:(KV\d+)[ \t]+)?(?:主标题|headline)[ \t]*[:：][ \t]*(.*)$", re.I | re.M)


def validate_cases(cases: object) -> list[dict]:
    if not isinstance(cases, list) or not cases:
        raise ValueError("cases must be a non-empty JSON array")
    names = set()
    for case in cases:
        if not isinstance(case, dict):
            raise ValueError("each case must be an object")
        name = case.get("name")
        if not isinstance(name, str) or not name or name in names:
            raise ValueError("case names must be non-empty and unique")
        names.add(name)
        for flag in ("copy_only", "no_copy"):
            if flag in case and not isinstance(case[flag], bool):
                raise ValueError(f"{name}: invalid {flag}")
        if case.get("no_copy") and (case.get("final_copy_required") or case.get("copy_only")
                                    or "must_include_final" in case or "headline" in case):
            raise ValueError(f"{name}: conflicting no_copy requirements")
        if "exact_copy" in case and (not case.get("copy_only") or not case.get("final_copy_required")
                                     or not isinstance(case["exact_copy"], str) or not case["exact_copy"].strip()):
            raise ValueError(f"{name}: invalid exact_copy")
        if "headline" in case:
            rule = case["headline"]
            if (not isinstance(rule, dict) or not case.get("final_copy_required")
                    or not isinstance(rule.get("image"), str) or not re.fullmatch(r"KV[1-9]\d*", rule["image"])
                    or rule.get("match") not in ("equals", "contains")
                    or not isinstance(rule.get("text"), str) or not rule["text"].strip()):
                raise ValueError(f"{name}: invalid headline rule")
        for field in ("prompt",):
            if not isinstance(case.get(field), str) or not case[field].strip():
                raise ValueError(f"{name}: {field} must be non-empty text")
        if not isinstance(case.get("expected_behavior"), list) or not case["expected_behavior"] or not all(
            isinstance(item, str) and item.strip() for item in case["expected_behavior"]
        ):
            raise ValueError(f"{name}: expected_behavior must be a non-empty text array")
        for field in ("must_include", "must_not_include", "must_include_final"):
            if field == "must_include_final" and field not in case:
                continue
            values = case.get(field)
            if not isinstance(values, list) or not values:
                raise ValueError(f"{name}: {field} must be a non-empty array")
            for value in values:
                alternatives = value if isinstance(value, list) and field != "must_not_include" else [value]
                if not alternatives or not all(isinstance(item, str) and item.strip() for item in alternatives):
                    raise ValueError(f"{name}: invalid {field} matcher")
        if not isinstance(case.get("final_copy_required"), bool):
            raise ValueError(f"{name}: final_copy_required must be boolean")
    return cases


def evaluate(cases: list[dict], responses: object) -> list[str]:
    validate_cases(cases)
    if not isinstance(responses, list):
        raise ValueError("responses must be a JSON array")
    by_name = {}
    for item in responses:
        if not isinstance(item, dict) or not isinstance(item.get("name"), str):
            raise ValueError("each response needs a name")
        if item["name"] in by_name:
            raise ValueError(f"duplicate response: {item['name']}")
        if not isinstance(item.get("response"), str) or not item["response"].strip():
            raise ValueError(f"{item['name']}: response must be non-empty text")
        if not isinstance(item.get("final_copy"), str):
            raise ValueError(f"{item['name']}: final_copy must be text, empty only for blocked/strategy outputs")
        by_name[item["name"]] = item
    known = {case["name"] for case in cases}
    if set(by_name) - known:
        raise ValueError(f"unknown response names: {sorted(set(by_name) - known)}")
    failures = []
    for case in cases:
        name = case["name"]
        item = by_name.get(name)
        if item is None:
            failures.append(f"{name}: missing response")
            continue
        raw = item["response"]
        answer = raw.casefold()
        if case.get("copy_only"):
            copy = raw.strip()
        else:
            sections = FINAL.split(raw)
            if len(sections) != 2:
                failures.append(f"{name}: expected one terminal final-copy section")
            copy = sections[1].strip() if len(sections) == 2 else ""
        if item["final_copy"] != copy:
            failures.append(f"{name}: final_copy must be the complete exact excerpt, including all visible lines")
        if case["final_copy_required"] and not copy:
            failures.append(f"{name}: final_copy is required")
        if "exact_copy" in case and copy != case["exact_copy"]:
            failures.append(f"{name}: expected exact copy only")
        if case.get("no_copy") and copy:
            failures.append(f"{name}: no added copy allowed")
        for line in copy.splitlines():
            for reason in scan(line)["hard"]:
                failures.append(f"{name}: final-copy placeholder: {reason}")
        if "headline" in case:
            rule = case["headline"]
            titles = [title.strip() for image, title in HEADLINE.findall(copy)
                      if image.upper() == rule["image"]]
            expected = rule["text"]
            if len(titles) != 1 or (titles[0] != expected if rule["match"] == "equals" else expected not in titles[0]):
                failures.append(f"{name}: missing, duplicate or wrong {rule['image']} headline")
        final = copy.casefold()
        for matcher in case["must_include"]:
            alternatives = matcher if isinstance(matcher, list) else [matcher]
            if not any(value.casefold() in answer for value in alternatives):
                failures.append(f"{name}: missing required marker {matcher!r}")
        # Required visible sources/conditions cannot be satisfied by analysis alone.
        for matcher in case.get("must_include_final", []):
            alternatives = matcher if isinstance(matcher, list) else [matcher]
            if not any(value.casefold() in final for value in alternatives):
                failures.append(f"{name}: missing required final-copy marker {matcher!r}")
        # Forbidden claims are checked ONLY in publishable copy, not quoted risk analysis.
        for value in case["must_not_include"]:
            if value.casefold() in final:
                failures.append(f"{name}: forbidden final-copy phrase {value!r}")
    return failures


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cases", type=Path, default=Path(__file__).resolve().parents[1] / "test-prompts.json")
    parser.add_argument("--responses", type=Path, required=True)
    args = parser.parse_args()
    try:
        cases = json.loads(args.cases.read_text(encoding="utf-8"))
        responses = json.loads(args.responses.read_text(encoding="utf-8"))
        failures = evaluate(cases, responses)
    except (OSError, ValueError) as exc:
        print(f"FAIL: {exc}")
        return 1
    for failure in failures:
        print(f"FAIL: {failure}")
    if failures:
        return 1
    print(f"PASS: {len(cases)} saved responses met lexical expectations; semantic/visual review is separate")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
