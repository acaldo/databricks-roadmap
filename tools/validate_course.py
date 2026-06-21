#!/usr/bin/env python3
"""Static checks for the course kit. Uses only the Python standard library."""

from __future__ import annotations

import ast
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
EXPECTED_QUESTIONS = {
    "assessments/diagnostic.md": 20,
    "assessments/checkpoints.md": 60,
    "assessments/mock-01.md": 45,
    "assessments/mock-02.md": 45,
}


def check_question_counts(errors: list[str]) -> None:
    pattern = re.compile(r"^###\s+\d+\.", re.MULTILINE)
    for relative, expected in EXPECTED_QUESTIONS.items():
        path = ROOT / relative
        actual = len(pattern.findall(path.read_text(encoding="utf-8")))
        if actual != expected:
            errors.append(f"{relative}: expected {expected} questions, found {actual}")


def check_python_syntax(errors: list[str]) -> None:
    for path in sorted(ROOT.rglob("*.py")):
        try:
            ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
        except SyntaxError as exc:
            errors.append(f"{path.relative_to(ROOT)}:{exc.lineno}: {exc.msg}")


def check_local_links(errors: list[str]) -> None:
    link_pattern = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
    for path in sorted(ROOT.rglob("*.md")):
        text = path.read_text(encoding="utf-8")
        for target in link_pattern.findall(text):
            if target.startswith(("http://", "https://", "#", "mailto:")):
                continue
            clean_target = target.split("#", 1)[0]
            if clean_target and not (path.parent / clean_target).resolve().exists():
                errors.append(f"{path.relative_to(ROOT)}: broken local link {target}")


def check_bundle(errors: list[str]) -> None:
    bundle = (ROOT / "capstone/databricks.yml").read_text(encoding="utf-8")
    resource = (ROOT / "capstone/resources/retail_pipeline.job.yml").read_text(encoding="utf-8")
    for token in ("bundle:", "variables:", "targets:", "dev:", "prod:"):
        if token not in bundle:
            errors.append(f"capstone/databricks.yml: missing {token}")
    for task in ("generate_source", "bronze_ingest", "silver_transform", "gold_metrics", "quality_checks"):
        if f"task_key: {task}" not in resource:
            errors.append(f"retail_pipeline.job.yml: missing task {task}")
    for path in (ROOT / "capstone").rglob("*.yml"):
        if "\t" in path.read_text(encoding="utf-8"):
            errors.append(f"{path.relative_to(ROOT)}: YAML contains tabs")


def main() -> int:
    errors: list[str] = []
    check_question_counts(errors)
    check_python_syntax(errors)
    check_local_links(errors)
    check_bundle(errors)
    if errors:
        print("Course validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1
    print("Course validation passed")
    print("- 170 original assessment questions found")
    print("- Python notebook syntax parsed")
    print("- Local Markdown links resolved")
    print("- Bundle structure present")
    return 0


if __name__ == "__main__":
    sys.exit(main())
