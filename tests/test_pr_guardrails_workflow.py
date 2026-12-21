"""Protect the distinction between required tests and advisory checks in CI."""
from pathlib import Path
import unittest


WORKFLOW = Path(__file__).resolve().parents[1] / ".github" / "workflows" / "pr-guardrails.yml"


def step_block(text: str, name: str, next_name: str | None = None) -> str:
    marker = f"- name: {name}"
    start = text.index(marker)
    if next_name is None:
        return text[start:]
    end = text.index(f"- name: {next_name}", start + len(marker))
    return text[start:end]


class WorkflowContractTests(unittest.TestCase):
    def test_unit_tests_are_required(self):
        text = WORKFLOW.read_text(encoding="utf-8")
        block = step_block(text, "Unit tests", "Frozen historical-pattern benchmark")
        self.assertNotIn("continue-on-error: true", block)

    def test_frozen_benchmark_is_required(self):
        text = WORKFLOW.read_text(encoding="utf-8")
        block = step_block(text, "Frozen historical-pattern benchmark", "Advisory repository validator")
        self.assertNotIn("continue-on-error: true", block)

    def test_repository_scan_remains_advisory(self):
        text = WORKFLOW.read_text(encoding="utf-8")
        block = step_block(text, "Advisory repository validator", "Read-only dry-run calibration")
        self.assertIn("continue-on-error: true", block)

    def test_workflow_has_read_only_permissions(self):
        text = WORKFLOW.read_text(encoding="utf-8")
        self.assertIn("permissions:\n  contents: read", text)


if __name__ == "__main__":
    unittest.main()
