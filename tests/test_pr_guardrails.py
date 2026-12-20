import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.validate_pr_guardrails import analyze  # noqa: E402


class GuardrailTests(unittest.TestCase):
    def rule(self, files, changed, rule, **kwargs):
        findings = analyze(files, changed, **kwargs)
        self.assertIn(rule, {item.rule for item in findings}, findings)

    def no_rule(self, files, changed, rule, **kwargs):
        findings = analyze(files, changed, **kwargs)
        self.assertNotIn(rule, {item.rule for item in findings}, findings)

    def test_unqualified_segmentwhale_identity(self):
        self.rule({"x.md": "SegmentWhale identifies the same caller."}, ["x.md"], "M01")

    def test_qualified_segmentwhale_is_not_flagged(self):
        self.no_rule({"x.md": "SegmentWhale is an overlap index, not caller continuity."}, ["x.md"], "M01")

    def test_rule_summary_qualification_is_not_flagged(self):
        text = "| M01 | Unqualified S05 caller-identity claim; the annotation is not evidence of caller continuity |"
        self.no_rule({"x.md": text}, ["x.md"], "M01")

    def test_explicit_correction_wording_is_not_flagged(self):
        text = "PR #159 reconstructed SegmentWhale from row order; it cannot independently establish caller identity."
        self.no_rule({"x.md": text}, ["x.md"], "M01")

    def test_negative_gap_bound(self):
        self.rule({"x.py": "return after < w"}, ["x.py"], "M02")

    def test_nonnegative_gap_bound(self):
        self.no_rule({"x.py": "return 0 <= after < w"}, ["x.py"], "M02")

    def test_right_censored_not_positive(self):
        self.rule({"x.py": "if next_start is None:\n    positive_intervals += 1\n"}, ["x.py"], "M02")

    def test_shape_only_dedup(self):
        self.rule({"x.py": "def dedup_cross_window(rows):\n    return shape_filter(rows)"}, ["x.py"], "M03")

    def test_absolute_time_dedup(self):
        self.no_rule({"x.py": "def dedup_cross_window(rows):\n    return [r for r in rows if absolute_time_overlap(r)]"}, ["x.py"], "M03")

    def test_gap_vector_dedupe_without_absolute_time_is_flagged(self):
        text = (
            "def dedupe(events):\n"
            "    if any(max(abs(x-y) for x,y in zip(e.gaps,o.gaps)) < .002 for o in seen):\n"
            "        drop(e)\n"
        )
        self.rule({"experiments/tail_voice.py": text}, ["experiments/tail_voice.py"], "M03")

    def test_gap_vector_dedupe_with_absolute_click_times_is_not_flagged(self):
        text = (
            "def dedupe(events):\n"
            "    if abs(e.times[0] - o.times[0]) < .02 and max(abs(x-y) for x,y in zip(e.gaps,o.gaps)) < .002:\n"
            "        drop(e)\n"
        )
        self.no_rule({"experiments/tail_voice.py": text}, ["experiments/tail_voice.py"], "M03")

    def test_row_bootstrap(self):
        self.rule({"x.py": "def bootstrap_ci(ratios):\n    return random.choices(ratios)"}, ["x.py"], "M04")

    def test_group_bootstrap(self):
        self.no_rule({"x.py": "def bootstrap_ci(groups):\n    return random.choices(groups)"}, ["x.py"], "M04")

    def test_overlapping_groups(self):
        self.rule({"x.py": "after_hit = hits\nbase_after = all_transitions"}, ["x.py"], "M05")

    def test_reconciled_count(self):
        self.no_rule({"x.md": "Expected 10 rows; observed 12. The discrepancy remains unexplained."}, ["x.md"], "M06")

    def test_count_drift(self):
        self.rule({"x.md": "Expected 10 rows; observed 12 rows."}, ["x.md"], "M06")

    def test_readme_unchanged_review(self):
        files = {"README.md": "# Discoveries\n", "DISCOVERY_REVIEWS.md": "No discovery changed."}
        added = {"README.md": ["# Discoveries"], "DISCOVERY_REVIEWS.md": ["No discovery changed."]}
        self.rule(files, files, "P01", added_lines=added)

    def test_no_change_review_without_readme_edit(self):
        files = {"DISCOVERY_REVIEWS.md": "No discovery changed."}
        self.no_rule(files, files, "P01", added_lines={"DISCOVERY_REVIEWS.md": ["No discovery changed."]})

    def test_restricted_raw_filename(self):
        self.rule({}, [], "P02", all_paths=["data/Haifa_annotations.csv"])

    def test_hash_and_replay_documentation_control(self):
        files = {
            "experiments/demo.py": "# input from data.csv\n",
            "SOURCES.md": "## Demo source\n[data.csv](https://example.org/data.csv). SHA-256 " + "b" * 64 + "\n",
            "experiments/README.md": "python -I experiments/demo.py data.csv\n",
        }
        self.no_rule(files, ["experiments/demo.py"], "P03")
        self.no_rule(files, ["experiments/demo.py"], "P04")

    def test_missing_source_hash(self):
        files = {"experiments/demo.py": "# input from new-data.csv\n", "SOURCES.md": "## New data\nNo checksum yet.\n"}
        self.rule(files, ["experiments/demo.py"], "P03")

    def test_missing_cli_command(self):
        files = {"experiments/demo.py": "if __name__ == '__main__':\n    print('analysis')\n", "experiments/README.md": "No command yet.\n"}
        self.rule(files, ["experiments/demo.py"], "P04")

    def test_adjacent_plan_replay_command_is_accepted(self):
        files = {
            "experiments/buzz-gap/score.py": "print('score')\n",
            "experiments/buzz-gap/README.md": '"$PY" -I experiments/buzz-gap/score.py "$D"\n',
            "experiments/README.md": "Other experiments.\n",
        }
        self.no_rule(files, ["experiments/buzz-gap/score.py"], "P04")

    def test_experiment_test_script_is_not_a_replay_target(self):
        files = {"experiments/test_review_window_roles.py": "import unittest\n"}
        self.no_rule(files, ["experiments/test_review_window_roles.py"], "P04")

    def test_malformed_markdown_table(self):
        text = "| A | B |\n| --- | --- |\n| one | two | three |\n"
        self.rule({"LOG.md": text}, ["LOG.md"], "P05")

    def test_preexisting_malformed_table_row_is_not_reported(self):
        text = (
            "| A | B |\n| --- | --- |\n"
            "| preexisting | malformed | extra |\n"
            "| new | valid |\n"
        )
        self.no_rule(
            {"LOG.md": text}, ["LOG.md"], "P05",
            added_lines={"LOG.md": ["| new | valid |"]},
            added_line_numbers={"LOG.md": [4]},
        )

    def test_new_malformed_table_row_is_reported_with_base_context(self):
        text = (
            "| A | B |\n| --- | --- |\n"
            "| existing | row |\n"
            "| new | row | extra |\n"
        )
        self.rule(
            {"LOG.md": text}, ["LOG.md"], "P05",
            added_lines={"LOG.md": ["| new | row | extra |"]},
            added_line_numbers={"LOG.md": [4]},
        )

    def test_haifa_source_alias_and_record_hash(self):
        files = {
            "experiments/demo.py": "# external input: Haifa_annotations.csv\n",
            "SOURCES.md": "## S05\nHaifa annotation CSV from the source archive. SHA-256 " + "d" * 64 + "\n",
        }
        self.no_rule(files, ["experiments/demo.py"], "P03")


    def test_hash_on_following_line_in_source_ledger_is_accepted(self):
        digest = "a" * 64
        files = {
            "experiments/demo.py": "# reads spermwhale_sonar_state_series.csv\n",
            "SOURCES.md": "spermwhale_sonar_state_series.csv SHA-256\n" + digest + "\n",
        }
        self.no_rule(files, ["experiments/demo.py"], "P03")

    def test_hash_match_allows_renamed_verified_source(self):
        digest = "b" * 64
        files = {
            "experiments/demo.py": "# input retag.csv\nEXPECTED = \"" + digest + "\"\n",
            "SOURCES.md": "dswp-2014-2016-retagged-maor-2025.csv SHA-256 " + digest + "\n",
        }
        self.no_rule(files, ["experiments/demo.py"], "P03")

    def test_tracked_generated_csv_is_not_external_source(self):
        files = {"experiments/demo.py": 'open("paired-starts.csv")\n'}
        self.no_rule(files, ["experiments/demo.py"], "P03", all_paths=["experiments/paired-starts.csv"])

    def test_generated_replay_and_transfer_outputs_are_not_external_sources(self):
        text = 'run("--details", "$D/replay.csv")\nrun("--details", "$D/transfer.csv")\n'
        files = {"experiments/demo.py": text, "SOURCES.md": ""}
        self.no_rule(files, ["experiments/demo.py"], "P03")

    def test_s06_transport_archive_uses_extracted_file_hash_manifest(self):
        manifest = "".join(
            ("a" * 64) + "  S06/file_%02d.mat\n" % index
            for index in range(8)
        )
        files = {
            "experiments/README.md": 'curl -o "$D/s06-v2.zip" archive-url\nunzip "$D/s06-v2.zip"\n',
            "SOURCES.md": "## S06 depth and posture\nMendeley data release S06\n",
            "experiments/inputs.sha256": manifest,
        }
        self.no_rule(files, ["experiments/README.md"], "P03")

    def test_quoted_environment_runner_is_recognized(self):
        files = {
            "experiments/demo.py": 'if __name__ == "__main__": pass\n',
            "experiments/README.md": '"$P" -I experiments/demo.py "$D/input.csv"\n',
        }
        self.no_rule(files, ["experiments/demo.py"], "P04")

    def test_module_runner_is_recognized(self):
        files = {
            "experiments/demo.py": 'if __name__ == "__main__": pass\n',
            "experiments/README.md": '"$P" -m experiments.demo "$D"\n',
        }
        self.no_rule(files, ["experiments/demo.py"], "P04")

    def test_source_use_log_mention_does_not_hide_later_hash(self):
        filename = "data.csv"
        sources = (
            f"Use log: reused {filename} for one sensitivity check.\n"
            f"## Source S123\n{filename} from a pinned archive. SHA-256 {'c' * 64}\n"
        )
        files = {"experiments/demo.py": f"# read {filename}\n", "SOURCES.md": sources}
        self.no_rule(files, ["experiments/demo.py"], "P03")

    def test_tooling_fixtures_are_not_mistaken_for_analysis_inputs(self):
        files = {
            "scripts/validate_pr_guardrails.py": "# right-censored rows must not count as positive\n",
            "tests/fixture.py": "# reads Haifa_annotations.csv; expected 10, observed 12\n",
        }
        self.assertEqual([], analyze(files, files))

    def test_broken_relative_link(self):
        from tempfile import TemporaryDirectory
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "LOG.md").write_text("[missing](nope.md)\n", encoding="utf-8")
            self.rule(
                {"LOG.md": "[missing](nope.md)\n"}, ["LOG.md"], "P05",
                root=root, added_lines={"LOG.md": ["[missing](nope.md)"]},
            )


if __name__ == "__main__":
    unittest.main()
