import json
import os
import shlex
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from typing import Literal
from unittest.mock import patch

SKILL_DIR = Path(__file__).resolve().parents[1]
GATE = SKILL_DIR / "scripts" / "scan-gate.py"


class _ScanFixture(unittest.TestCase):
    def setUp(self) -> None:
        self.temporary = tempfile.TemporaryDirectory(
            prefix="scan-gate-test-", dir=Path.home()
        )
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        self.scan = self.root / "scan"
        shutil.copytree(SKILL_DIR / "examples" / "scan", self.scan)
        self.target = self.scan / "target"
        self._inventory()
        self._attest()

    def _gate(self, *arguments: str, code: int = 0) -> subprocess.CompletedProcess[str]:
        result = subprocess.run(
            [sys.executable, "-B", str(GATE), *arguments],
            capture_output=True,
            text=True,
            timeout=20,
            check=False,
        )
        self.assertEqual(result.returncode, code, result.stdout + result.stderr)
        return result

    def _inventory(
        self, *arguments: str, code: int = 0
    ) -> subprocess.CompletedProcess[str]:
        return self._gate(
            "inventory", str(self.target), str(self.scan), *arguments, code=code
        )

    def _attest(self) -> None:
        inventory = json.loads((self.scan / "inventory.json").read_text())
        coverage_path = self.scan / "coverage.json"
        coverage = json.loads(coverage_path.read_text())
        if "snapshot_digest" in inventory:
            coverage["snapshot_digest"] = inventory["snapshot_digest"]
        coverage["reviewed_files"] = [
            receipt
            for receipt in coverage["reviewed_files"]
            if receipt["path"] in inventory["files"]
        ]
        coverage_path.write_text(json.dumps(coverage))


class ScanGateTests(_ScanFixture):
    def test_example_passes(self) -> None:
        self._gate("check", str(self.scan))

    def test_bundled_example_passes_without_rebuilding_inventory(self) -> None:
        bundled = self.root / "bundled-scan"
        shutil.copytree(SKILL_DIR / "examples" / "scan", bundled)
        self._gate("check", str(bundled))

    def test_same_path_content_change_invalidates_receipts(self) -> None:
        (self.target / "app.py").write_text(
            "def handle_upload(body: bytes) -> bytes:\n    return body\n"
        )
        self._gate("check", str(self.scan), code=1)

    def test_inventory_rebuild_does_not_reattest_coverage(self) -> None:
        with (self.target / "app.py").open("a") as source:
            source.write("\nchanged = True\n")
        self._inventory()
        self._gate("check", str(self.scan), code=1)

        self._attest()
        self._gate("check", str(self.scan))

    def test_unchanged_inventory_rebuild_preserves_identity(self) -> None:
        before = (self.scan / "inventory.json").read_bytes()
        self._inventory()
        self.assertEqual((self.scan / "inventory.json").read_bytes(), before)
        self._gate("check", str(self.scan))

    def test_executable_bit_change_invalidates_receipts(self) -> None:
        source = self.target / "app.py"
        source.chmod(source.stat().st_mode ^ 0o100)
        self._gate("check", str(self.scan), code=1)

    def test_moving_scan_and_target_together_preserves_identity(self) -> None:
        moved = self.root / "moved"
        self.scan.rename(moved)
        self._gate("check", str(moved))

    def test_new_file_invalidates_inventory(self) -> None:
        (self.target / "new.py").write_text("value = 1\n")
        self._gate("check", str(self.scan), code=1)

    def test_deleted_file_invalidates_inventory(self) -> None:
        (self.target / "app.py").unlink()
        self._gate("check", str(self.scan), code=1)

    def test_symlink_identity_uses_link_text_not_referent_bytes(self) -> None:
        outside = self.root / "outside.txt"
        outside.write_text("not part of the target")
        link = self.target / "link"
        link.symlink_to(outside)
        self._inventory()

        coverage_path = self.scan / "coverage.json"
        coverage = json.loads(coverage_path.read_text())
        coverage["reviewed_files"].append(
            {
                "path": "link",
                "disposition": "reviewed",
                "read_full": True,
                "items": ["path"],
                "note": "The absolute link is reviewed without following it.",
            }
        )
        coverage_path.write_text(json.dumps(coverage))
        self._attest()
        self._gate("check", str(self.scan))

        outside.write_text("changed outside the scope")
        self._gate("check", str(self.scan))
        link.unlink()
        link.symlink_to(self.root / "missing.txt")
        self._gate("check", str(self.scan), code=1)

    def test_scope_cannot_read_through_a_symlink_parent(self) -> None:
        outside = self.root / "outside"
        outside.mkdir()
        (outside / "app.py").write_text("outside = True\n")
        (self.target / "linked").symlink_to(outside, target_is_directory=True)
        self._inventory("--scope", "linked/app.py", code=2)

    def test_empty_scoped_directory_cannot_bypass_symlink_parent_check(self) -> None:
        outside = self.root / "outside"
        (outside / "empty").mkdir(parents=True)
        (self.target / "linked").symlink_to(outside, target_is_directory=True)
        self._inventory("--scope", "linked/empty", code=2)

    @unittest.skipUnless(hasattr(os, "mkfifo"), "requires POSIX named pipes")
    def test_special_file_is_refused_without_reading_it(self) -> None:
        os.mkfifo(self.target / "pipe")
        self._inventory(code=2)

    def test_inventory_without_content_identity_is_not_accepted(self) -> None:
        path = self.scan / "inventory.json"
        inventory = json.loads(path.read_text())
        inventory.pop("snapshot_digest", None)
        path.write_text(json.dumps(inventory))
        self._gate("check", str(self.scan), code=1)

    def test_every_pass_opening_questions_is_not_quiescence(self) -> None:
        path = self.scan / "scan-state.json"
        state = json.loads(path.read_text())
        for record in state["history"]:
            record["new_questions"] = 1
        path.write_text(json.dumps(state))
        self._gate("check", str(self.scan), code=1)

    def test_an_earlier_quiet_pass_does_not_close_later_questions(self) -> None:
        path = self.scan / "scan-state.json"
        state = json.loads(path.read_text())
        state["history"][-1]["new_questions"] = 1
        path.write_text(json.dumps(state))
        self._gate("check", str(self.scan), code=1)

    def test_a_new_quiet_pass_can_complete_after_questions_close(self) -> None:
        path = self.scan / "scan-state.json"
        state = json.loads(path.read_text())
        state["history"][-1]["new_questions"] = 1
        state["history"].append(
            {
                "pass": 4,
                "lens": "backward",
                "new_findings": 0,
                "new_rejections": 0,
                "new_questions": 0,
                "consumed_gaps": [],
                "note": "No new work after closing the previous questions.",
            }
        )
        path.write_text(json.dumps(state))

        path = self.scan / "findings.json"
        findings = json.loads(path.read_text())
        findings["passes"] = 4
        path.write_text(json.dumps(findings))
        self._gate("check", str(self.scan))

    def test_a_new_finding_resets_required_lenses(self) -> None:
        path = self.scan / "scan-state.json"
        state = json.loads(path.read_text())
        state["history"][-1]["new_findings"] = 1
        path.write_text(json.dumps(state))
        self._gate("check", str(self.scan), code=1)

    def test_missing_file_receipt_fails(self) -> None:
        path = self.scan / "coverage.json"
        coverage = json.loads(path.read_text())
        coverage["reviewed_files"] = coverage["reviewed_files"][1:]
        path.write_text(json.dumps(coverage))
        self._gate("check", str(self.scan), code=1)

    def test_wrong_severity_fails(self) -> None:
        path = self.scan / "findings.json"
        findings = json.loads(path.read_text())
        findings["findings"][0]["severity"] = "critical"
        path.write_text(json.dumps(findings))
        self._gate("check", str(self.scan), code=1)

    def test_missing_candidate_receipts_fail(self) -> None:
        (self.scan / "candidates.json").write_text("[]")
        self._gate("check", str(self.scan), code=1)

    def test_open_gaps_fail_even_with_a_quiet_pass(self) -> None:
        path = self.scan / "scan-state.json"
        state = json.loads(path.read_text())
        state["gaps"] = [
            {
                "id": "q-002",
                "kind": "question",
                "what": "An unresolved boundary",
                "closes_when": "The boundary is established",
                "owner_pass": 4,
            }
        ]
        path.write_text(json.dumps(state))
        self._gate("check", str(self.scan), code=1)


class AuditRecordTests(_ScanFixture):
    def setUp(self) -> None:
        super().setUp()
        self.report = self.scan / "report.md"
        self.model = self.scan / "threatmodel.md"
        self.model.write_text("Illustrative model for the fixture only.\n")
        self.state = json.loads((self.scan / "scan-state.json").read_text())
        self.coverage = json.loads((self.scan / "coverage.json").read_text())
        self.candidates = json.loads((self.scan / "candidates.json").read_text())
        self.findings = json.loads((self.scan / "findings.json").read_text())

        self.state.update(depth="standard", execution="static", snapshot_digest=self.coverage["snapshot_digest"])
        self.state["history"] = self.state["history"][:1]
        self.first = self.state["history"][0]
        self.first.update(finding_ids=[self.candidates[0]["id"]], new_questions=0, new_rejections=1)
        self.findings["passes"] = 1
        self.finding = self.findings["findings"][0]
        self.finding["validation"].update(method="static", summary="Source reviewed without running the fixture.")
        self.validation = self.candidates[0]["validation"]
        self.validation.update(method="static", confidence_rationale="Verified by source reading only.")
        self.coverage["reviewed_files"] = []
        self.coverage["surfaces"] = [
            {"name": "Sample workflow", "paths": ["app.py"], "note": "Checked the entry contract."}
        ]

    def _save(self) -> None:
        for name, data in (("scan-state", self.state), ("coverage", self.coverage),
                           ("candidates", self.candidates), ("findings", self.findings)):
            (self.scan / f"{name}.json").write_text(json.dumps(data))

    def _check(self, code: int = 0) -> str:
        self._save()
        return self._gate("check", str(self.scan), code=code).stdout

    def _finish(self, code: int = 0) -> None:
        self._save()
        self._gate("finalize", str(self.scan), code=code)

    def _runtime(self, outcome: str) -> None:
        self.state["checks"] = [{
            "id": "round-trip", "test": "Local round-trip assertion", "outcome": outcome,
            "observation": "Synthetic result", "approval": "Explicitly requested for fixture",
            "preflight": "Isolated disposable test environment verified", "cleanup": "Copy discarded",
            "snapshot_digest": self.coverage["snapshot_digest"],
        }]
        self.validation.update(method="test", check_ids=["round-trip"])
        self.finding["validation"]["method"] = "test"

    def test_preflight_does_not_finalize_and_legacy_state_cannot_finalize(self) -> None:
        self._gate("check", str(self.scan))
        self._gate("finalize", str(self.scan), code=1)
        self.assertFalse(self.report.exists())
        self._check()
        self.assertFalse(self.report.exists())
        self._finish()
        self.assertIn("No target execution recorded", self.report.read_text())

    def test_same_zero_findings_different_coverage_and_status(self) -> None:
        self.candidates.clear()
        self.findings.update(findings=[], non_findings=[])
        self.first.update(new_findings=0, finding_ids=[], new_rejections=0)
        surfaces = self.coverage.pop("surfaces")
        self._finish(code=1)
        self.coverage["surfaces"] = surfaces
        for status in ("running", "interrupted", "failed", "canceled"):
            with self.subTest(status=status):
                self.state["status"] = status
                self._finish(code=1)
                self.assertFalse(self.report.exists())
        self.state["status"] = "completed"
        self._finish()
        self.assertIn("No reportable findings in the reviewed evidence", self.report.read_text())

    def test_exhaustive_needs_file_receipts_and_both_later_passes(self) -> None:
        files = json.loads((self.scan / "coverage.json").read_text())["reviewed_files"]
        later = json.loads((self.scan / "scan-state.json").read_text())["history"][1:]
        self.state["depth"] = "exhaustive"
        self.assertIn("no receipt", self._check(code=1))
        self.coverage["reviewed_files"] = files
        self.assertIn("no data-representation", self._check(code=1))

        later[0].update(consumed_gaps=[], new_rejections=0)
        self.state["history"].extend(later)
        self.findings["passes"] = 3
        self._finish()

    def test_runtime_requires_authority_receipts_and_local_observation(self) -> None:
        self._runtime("passed")
        self.assertIn("static review", self._check(code=1))
        self.state["execution"] = "isolated"
        for outcome in ("blocked", "inconclusive"):
            self._runtime(outcome)
            self.assertIn("observed check_ids", self._check(code=1))
        for field in ("preflight", "approval", "cleanup", "snapshot_digest"):
            self._runtime("passed")
            del self.state["checks"][0][field]
            self.assertIn(field, self._check(code=1))
        self._runtime("passed")
        self.state["checks"][0]["snapshot_digest"] = "sha256:" + "0" * 64
        self.assertIn("different snapshot", self._check(code=1))
        self._runtime("failed")
        self._finish()
        report = self.report.read_text()
        self.assertIn("round-trip [failed]", report)
        self.assertIn(self.finding["id"], report)

    def test_permission_is_not_execution_and_missing_proof_is_not_a_pass(self) -> None:
        self.state.update(execution="isolated", checks=[
            {"id": "round-trip", "test": "Round trip", "outcome": "blocked", "observation": "No isolation"}
        ])
        self._finish()
        report = self.report.read_text()
        self.assertIn("No target execution recorded", report)
        self.assertIn("round-trip [blocked]", report)
        self.assertIn(self.coverage["unresolvable"][0]["would_close"], report)

    def test_required_check_is_independent_of_candidate_evidence(self) -> None:
        self.state.update(execution="isolated", required_checks=["round-trip"])
        self._save()
        progress = json.loads(self._gate("progress", str(self.scan)).stdout)
        self.assertEqual(progress["outstanding_checks"], ["round-trip"])
        self._finish(code=1)
        self.state["checks"] = [
            {"id": "round-trip", "test": "Round trip", "outcome": "blocked", "observation": "No isolation"}
        ]
        self.assertIn("required checks", self._check(code=1))
        self._finish(code=1)
        self.assertFalse(self.report.exists())

        self._runtime("passed")
        self.state["required_checks"].append("control")
        self._finish(code=1)
        self.state["checks"].append(dict(self.state["checks"][0], id="control", outcome="inconclusive"))
        self._finish(code=1)
        self.state["checks"][1]["outcome"] = "failed"
        self._save()
        progress = json.loads(self._gate("progress", str(self.scan)).stdout)
        self.assertEqual(progress["outstanding_checks"], [])
        self._finish()
        self.assertIn("control [failed]", self.report.read_text())

    def test_cited_symlink_is_not_opened_as_source(self) -> None:
        outside = self.root / "outside"
        outside.write_text("fixture\n" * 20)
        (self.target / "alias").symlink_to(outside)
        self._inventory()
        digest = json.loads((self.scan / "inventory.json").read_text())["snapshot_digest"]
        self.coverage["snapshot_digest"] = self.state["snapshot_digest"] = digest
        self.coverage["surfaces"][0]["paths"].append("alias")
        self.finding["codeEvidence"][0]["path"] = "alias"
        self.assertIn("expected regular source file", self._check(code=1))

    def test_manual_context_is_not_primary_coverage(self) -> None:
        self.coverage["supporting_files"] = [{"path": "context.txt", "note": "Manual supporting check"}]
        self.finding["codeEvidence"][0]["path"] = "context.txt"
        self._finish()
        self.assertIn("supporting (manual)", self.report.read_text())
        for item in self.finding["codeEvidence"]:
            item["path"] = "context.txt"
        self.assertIn("no reviewed primary", self._check(code=1))

    def test_pending_candidate_survives_resume_until_receipted(self) -> None:
        self.state.update(status="interrupted", history=[], time_allowance_minutes=0,
                          started_at="2020-01-01T00:00:00Z")
        gap = {"id": "candidate:example-case", "kind": "candidate", "what": "Pending evidence",
               "closes_when": "Check the saved observation", "owner_pass": 1}
        self.state["gaps"] = [gap]
        self._save()
        (self.scan / "candidates.json").unlink()
        progress = json.loads(self._gate("progress", str(self.scan)).stdout)
        self.assertEqual(progress["gaps"], [gap])
        self.assertEqual(progress["deadline_utc"], "2020-01-01T00:00:00+00:00")
        self.assertTrue(progress["allowance_elapsed"])
        self.assertFalse(self.report.exists())

        self.state.update(status="completed", history=[self.first], gaps=[])
        self.first.update(new_questions=1, opened_gaps=[gap["id"]])
        self.assertIn("missing or already closed", self._check(code=1))
        self.first["consumed_gaps"] = [gap["id"]]
        self.assertIn("missing candidate receipts", self._check(code=1))
        known = "candidate:" + self.candidates[0]["id"]
        self.first.update(opened_gaps=[known], consumed_gaps=[known])
        self._finish()

    def test_checkpoint_does_not_reset_missing_time_or_accept_drift(self) -> None:
        self.state["time_allowance_minutes"] = 30
        self._save()
        self._gate("progress", str(self.scan), code=1)
        self.state["started_at"] = "2020-02-30T00:00:00Z"
        self._save()
        self._gate("progress", str(self.scan), code=1)
        self.state["started_at"] = "2020-01-01T00:00:00Z"
        self._save()
        self._gate("progress", str(self.scan))
        (self.target / "app.py").write_text("changed\n")
        self._gate("progress", str(self.scan), code=1)
        self._inventory()
        result = self._gate("progress", str(self.scan), code=1)
        self.assertIn("checkpoint belongs to another", result.stdout)

    def test_findings_cannot_change_method_confidence_or_pass_identity(self) -> None:
        self.finding["validation"]["method"] = "test"
        self._check(code=1)
        self.finding["validation"]["method"] = "static"
        self.finding["confidence"] = "low"
        self._check(code=1)
        self.finding["confidence"] = self.validation["confidence"]
        self.first["finding_ids"] = [self.candidates[1]["id"]]
        self._check(code=1)

    def test_uncovered_and_invalid_source_ranges_do_not_finalize(self) -> None:
        item = self.finding["codeEvidence"][0]
        for path, start, end in (("../other", 1, 1), ("README.md", 1, 1),
                                 ("app.py", 12, 11), ("app.py", 14, 500)):
            with self.subTest(path=path, end=end):
                item.update(path=path, startLine=start, endLine=end)
                self._finish(code=1)
                self.assertFalse(self.report.exists())
        item.update(path="app.py", startLine=10, endLine=10)
        self._finish()

    def test_out_of_scope_surface_and_unreviewed_explicit_scope_fail(self) -> None:
        self.coverage["surfaces"][0]["paths"].append("absent.py")
        self._check(code=1)
        self.coverage["surfaces"][0]["paths"].pop()
        self._inventory("--scope", "app.py", "--scope", "README.md")
        self.coverage["snapshot_digest"] = json.loads((self.scan / "inventory.json").read_text())["snapshot_digest"]
        self.state["snapshot_digest"] = self.coverage["snapshot_digest"]
        self.assertIn("no receipt for explicit scope", self._check(code=1))
        self.coverage["surfaces"][0]["paths"].append("README.md")
        self._check()

    def test_output_is_derived_safe_to_repeat_and_does_not_overwrite(self) -> None:
        self.finding["title"] = "A title\n# spoofed heading\n<script>alert()</script>"
        self.finding["codeEvidence"][0]["code"] = "OMIT_RAW_SNIPPET"
        self._finish()
        report = self.report.read_bytes()
        self.assertNotIn(b"OMIT_RAW_SNIPPET", report)
        self.assertNotIn(b"\n# spoofed", report)
        self.assertNotIn(b"\n<script>", report)
        self.assertIn(b"app.py:11-12", report)
        self._finish()
        self.assertEqual(report, self.report.read_bytes())
        self.model.write_text("New evidence")
        self._finish(code=2)
        self.assertEqual(report, self.report.read_bytes())

    def test_threat_model_is_required_and_must_not_be_a_link(self) -> None:
        self.model.unlink()
        self._finish(code=2)
        self.model.write_text(" \n")
        self._finish(code=2)
        self.model.unlink()
        self.model.symlink_to(self.target / "app.py")
        self._finish(code=2)
        self.assertFalse(self.report.exists())

    def test_artifact_writes_never_follow_links_into_target(self) -> None:
        original = self.target / "app.py"
        before = original.read_bytes()
        (self.scan / "inventory.json.partial").symlink_to(original)
        self._inventory()
        self.assertEqual(original.read_bytes(), before)
        self.report.symlink_to(original)
        self._finish(code=2)
        self.assertEqual(original.read_bytes(), before)


@unittest.skipUnless(shutil.which("git"), "requires the git CLI")
class GitInventoryTests(_ScanFixture):
    def _git(self, *arguments: str, accept: tuple[int, ...] = (0,)) -> str:
        environment = {
            key: value
            for key, value in os.environ.items()
            if not key.startswith("GIT_")
        }
        environment.update(GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_SYSTEM=os.devnull)
        result = subprocess.run(
            [
                "git",
                "-C",
                str(self.target),
                "-c",
                "user.name=Scan tests",
                "-c",
                "user.email=scan-tests@example.invalid",
                "-c",
                "commit.gpgsign=false",
                "-c",
                "core.hooksPath=/dev/null",
                *arguments,
            ],
            capture_output=True,
            text=True,
            timeout=20,
            check=False,
            env=environment,
        )
        self.assertIn(result.returncode, accept, result.stdout + result.stderr)
        return result.stdout.strip()

    def _committed_change(self, *, delete: bool = False) -> tuple[str, str]:
        self._git("init", "-q")
        self._git("add", ".")
        self._git("commit", "-qm", "test: base")
        base = self._git("rev-parse", "HEAD")
        if delete:
            (self.target / "app.py").unlink()
        else:
            with (self.target / "app.py").open("a") as source:
                source.write("\nchanged = True\n")
        self._git("add", ".")
        self._git("commit", "-qm", "test: change")
        return base, self._git("rev-parse", "HEAD")

    def _create_child_repository(self, directory: Path) -> None:
        directory.mkdir()
        self._git("-C", str(directory), "init", "-q")
        (directory / "child.py").write_text("child = True\n")
        self._git("-C", str(directory), "add", ".")
        self._git("-C", str(directory), "commit", "-qm", "test: child source")

    def _add_submodule(self) -> Path:
        source = self.root / "module-source"
        self._create_child_repository(source)
        self._git("-c", "protocol.file.allow=always", "submodule", "add", str(source), "module")
        self._git("commit", "-qm", "test: registered submodule")
        return self.target / "module"

    def _assert_submodule_filter_confined(self, kind: Literal["clean", "process"]) -> None:
        base, _ = self._committed_change()
        module = self._add_submodule()
        (module / ".gitattributes").write_text("*.py filter=child-only\n")
        self._git("-C", str(module), "add", ".")
        self._git("-C", str(module), "commit", "-qm", "test: child attributes")
        self._git("add", "module")
        self._git("commit", "-qm", "test: record child attributes")
        head = self._git("rev-parse", "HEAD")
        self._git("config", "diff.submodule", "diff")
        self._git("config", "submodule.module.ignore", "none")

        marker = self.root / "child-filter-ran"
        command = f"printf touched > {shlex.quote(str(marker))}"
        if kind == "clean":
            command = "cat; " + command
        self._git("-C", str(module), "config", f"filter.child-only.{kind}", command)
        self._git("-C", str(module), "config", "filter.child-only.required", "true")
        source = module / "child.py"
        metadata = source.stat()
        source.write_text("child = None\n")
        os.utime(source, ns=(metadata.st_atime_ns, metadata.st_mtime_ns + 2_000_000_000))
        self._git("-C", str(module), "diff", "--exit-code", "--no-ext-diff", "--no-textconv", "HEAD",
                  "--", "child.py", accept=(1, 128))
        self.assertTrue(marker.exists(), "the child filter canary must be active")
        marker.unlink()

        child_git = Path(self._git("-C", str(module), "rev-parse", "--absolute-git-dir"))
        index = child_git / "index"
        before = index.read_bytes()
        original = (self.target / "app.py").read_bytes()
        for arguments in ((), ("--working-tree",), ("--diff", base, head)):
            with self.subTest(mode=arguments):
                marker.unlink(missing_ok=True)
                if arguments == ("--working-tree",):
                    (self.target / "app.py").write_text("parent_dirty = True\n")
                else:
                    (self.target / "app.py").write_bytes(original)
                self._inventory(*arguments, "--exclude", "module")
                self.assertFalse(marker.exists(), "parent inventory must not execute child filters")
                self.assertEqual(index.read_bytes(), before)

        marker.unlink(missing_ok=True)
        self._gate("inventory", str(module), str(self.root / "child-scan"), "--working-tree")
        self.assertFalse(marker.exists(), "a separate child scan must neutralize its own filters")

    def test_deleted_working_tree_paths_remain_valid_explicit_scopes(self) -> None:
        self._committed_change()
        directory = self.target / "removed[1]"
        directory.mkdir()
        (directory / "old.py").write_text("old = True\n")
        self._git("add", ".")
        self._git("commit", "-qm", "test: removable directory")
        head = self._git("rev-parse", "HEAD")
        for staged in (False, True):
            for scope in ("app.py", "removed[1]"):
                with self.subTest(staged=staged, scope=scope):
                    self._git("reset", "--hard", head)
                    if staged:
                        self._git("rm", "-r", "--", scope)
                    elif scope == "app.py":
                        (self.target / scope).unlink()
                    else:
                        shutil.rmtree(self.target / scope)
                    self._inventory("--working-tree", "--scope", scope)
                    inventory = json.loads((self.scan / "inventory.json").read_text())
                    deleted = "app.py" if scope == "app.py" else "removed[1]/old.py"
                    self.assertEqual(inventory["files"], [deleted])
                    self.assertEqual(inventory["deleted"], [deleted])

    def test_unknown_missing_working_tree_scopes_are_rejected(self) -> None:
        self._committed_change()
        for arguments in ((), ("--working-tree",)):
            with self.subTest(mode=arguments):
                self._inventory(*arguments, "--scope", "never-existed.py", code=2)

    def test_nested_repository_boundaries_require_separate_inventory(self) -> None:
        self._committed_change()
        nested = self.target / "nested"
        self._create_child_repository(nested)
        for arguments in ((), ("--working-tree",)):
            for scope in ((), ("--scope", "nested"), ("--scope", "nested/child.py")):
                with self.subTest(mode=arguments, scope=scope):
                    self._inventory(*arguments, *scope, code=2)
            self._inventory(*arguments, "--scope", "app.py")
            self._inventory(*arguments, "--exclude", "nested")
        self._gate("inventory", str(nested), str(self.root / "nested-scan"))
        inventory = json.loads((self.root / "nested-scan" / "inventory.json").read_text())
        self.assertEqual(inventory["files"], ["child.py"])

    def test_new_nested_repository_invalidates_existing_inventory(self) -> None:
        self._committed_change()
        self._inventory()
        self._attest()
        self._gate("check", str(self.scan))
        before = (self.scan / "inventory.json").read_bytes()
        self._create_child_repository(self.target / "nested")
        self._inventory(code=2)
        self.assertEqual((self.scan / "inventory.json").read_bytes(), before)
        self._gate("check", str(self.scan), code=1)

    @unittest.skipUnless(os.name == "posix", "requires POSIX directory permissions")
    def test_unreadable_untracked_source_never_becomes_coverage(self) -> None:
        self._committed_change()
        self._inventory()
        self._attest()
        self._gate("check", str(self.scan))
        before = (self.scan / "inventory.json").read_bytes()
        denied = self.target / "denied"
        denied.mkdir()
        (denied / "hidden.py").write_text("hidden = True\n")
        denied.chmod(0)
        try:
            if os.access(denied, os.R_OK | os.X_OK):
                self.skipTest("environment bypasses directory permissions")
            self._inventory(code=2)
            self.assertEqual((self.scan / "inventory.json").read_bytes(), before)
            self._gate("check", str(self.scan), code=1)
        finally:
            denied.chmod(0o700)

    def test_uninitialized_gitlink_source_is_not_silently_omitted(self) -> None:
        self._committed_change()
        module = self._add_submodule()
        (module / ".git").unlink()
        for scope in ((), ("--scope", "module"), ("--scope", "module/child.py")):
            with self.subTest(scope=scope):
                self._inventory(*scope, code=2)
        self._gate("inventory", str(module), str(self.root / "module-scan"), code=2)
        self._inventory("--exclude", "module")

    def test_parent_inventory_never_executes_submodule_clean_filters(self) -> None:
        self._assert_submodule_filter_confined("clean")

    def test_parent_inventory_never_executes_submodule_process_filters(self) -> None:
        self._assert_submodule_filter_confined("process")

    def test_submodule_head_drift_prevents_committed_diff(self) -> None:
        base, _ = self._committed_change()
        module = self._add_submodule()
        head = self._git("rev-parse", "HEAD")
        (module / "child.py").write_text("child_changed = True\n")
        self._git("-C", str(module), "add", ".")
        self._git("-C", str(module), "commit", "-qm", "test: child HEAD drift")
        self._inventory("--diff", base, head, "--exclude", "module", code=2)

    def test_deleted_gitlink_remains_in_parent_working_tree_scope(self) -> None:
        self._committed_change()
        self._add_submodule()
        self._git("rm", "-f", "module")
        self._inventory("--working-tree", "--scope", "module")
        inventory = json.loads((self.scan / "inventory.json").read_text())
        self.assertEqual(inventory["files"], ["module"])
        self.assertEqual(inventory["deleted"], ["module"])

    @unittest.skipUnless(hasattr(os, "symlink"), "requires symlinks")
    def test_scoped_symlink_to_nested_repository_is_not_followed(self) -> None:
        self._committed_change()
        self._create_child_repository(self.target / "nested")
        (self.target / "link").symlink_to("nested", target_is_directory=True)
        self._inventory("--scope", "link")
        inventory = json.loads((self.scan / "inventory.json").read_text())
        self.assertEqual(inventory["files"], ["link"])
        before = inventory["snapshot_digest"]
        (self.target / "nested" / "child.py").write_text("out_of_scope_change = True\n")
        self._inventory("--scope", "link")
        after = json.loads((self.scan / "inventory.json").read_text())
        self.assertEqual(after["snapshot_digest"], before)

    def test_committed_diff_and_deleted_file_can_be_reviewed(self) -> None:
        base, head = self._committed_change(delete=True)
        self._inventory("--diff", base, head)
        self._attest()
        inventory = json.loads((self.scan / "inventory.json").read_text())
        self.assertEqual(inventory["files"], ["app.py"])
        self.assertEqual(inventory["deleted"], ["app.py"])
        self._gate("check", str(self.scan))

    def test_committed_diff_refuses_a_different_checkout(self) -> None:
        base, head = self._committed_change()
        self._git("checkout", "-q", base)
        self._inventory("--diff", base, head, code=2)

    def test_committed_diff_refuses_dirty_supporting_code(self) -> None:
        base, head = self._committed_change()
        (self.target / "README.md").write_text("dirty supporting context\n")
        self._inventory("--diff", base, head, code=2)

    def test_committed_diff_refuses_untracked_context(self) -> None:
        base, head = self._committed_change()
        (self.target / "new.py").write_text("new = True\n")
        self._inventory("--diff", base, head, code=2)

    def test_working_tree_content_drift_fails_without_path_changes(self) -> None:
        self._committed_change()
        source = self.target / "app.py"
        source.write_text("changed = 1\n")
        self._inventory("--working-tree")
        self._attest()
        self._gate("check", str(self.scan))

        source.write_text("changed = 2\n")
        self._gate("check", str(self.scan), code=1)

    def test_working_tree_base_change_invalidates_unchanged_dirty_bytes(self) -> None:
        self._committed_change()
        (self.target / "app.py").write_text("changed = 1\n")
        self._inventory("--working-tree")
        self._attest()
        self._gate("check", str(self.scan))

        self._git("commit", "--allow-empty", "-qm", "test: new diff base")
        self._gate("check", str(self.scan), code=1)

    def test_working_tree_removal_hashes_reintroduced_source(self) -> None:
        _, head = self._committed_change()
        source = self.target / "app.py"
        for removal in ("index-only", "removed-and-recreated"):
            with self.subTest(removal=removal):
                self._git("reset", "--hard", head)
                self._git("rm", *(["--cached"] if removal == "index-only" else []), "app.py")
                source.write_text("changed = 1\n")
                self._inventory("--working-tree")
                inventory = json.loads((self.scan / "inventory.json").read_text())
                self.assertEqual(inventory["files"], ["app.py"])
                self.assertEqual(inventory["deleted"], [])
                self._attest()
                self._gate("check", str(self.scan))

                source.write_text("changed = 2\n")
                self._gate("check", str(self.scan), code=1)

    @unittest.skipUnless(hasattr(os, "symlink"), "requires symlinks")
    def test_working_tree_removal_hashes_reintroduced_dangling_link(self) -> None:
        self._committed_change()
        self._git("rm", "app.py")
        source = self.target / "app.py"
        source.symlink_to("missing-a.py")
        self._inventory("--working-tree")
        inventory = json.loads((self.scan / "inventory.json").read_text())
        self.assertEqual(inventory["deleted"], [])
        self._attest()
        self._gate("check", str(self.scan))

        source.unlink()
        source.symlink_to("missing-b.py")
        self._gate("check", str(self.scan), code=1)

    def test_working_tree_absent_source_is_recorded_as_deleted(self) -> None:
        self._committed_change()
        self._git("rm", "app.py")
        self._inventory("--working-tree")
        inventory = json.loads((self.scan / "inventory.json").read_text())
        self.assertEqual(inventory["files"], ["app.py"])
        self.assertEqual(inventory["deleted"], ["app.py"])
        self._attest()
        self._gate("check", str(self.scan))

    def test_committed_diff_refuses_unchecked_index_entries(self) -> None:
        base, head = self._committed_change()
        self._inventory("--diff", base, head, "--scope", "app.py")
        for flag in ("assume-unchanged", "skip-worktree"):
            for name in ("app.py", "README.md"):
                with self.subTest(flag=flag, path=name):
                    source = self.target / name
                    original = source.read_bytes()
                    self._git("update-index", f"--{flag}", "--", name)
                    try:
                        source.write_text("unchecked source\n")
                        index = self.target / ".git" / "index"
                        before = index.read_bytes()
                        self._inventory("--diff", base, head, "--scope", "app.py", code=2)
                        self.assertEqual(index.read_bytes(), before)
                    finally:
                        source.write_bytes(original)
                        self._git("update-index", f"--no-{flag}", "--", name)

    def test_git_scope_is_a_literal_filename_in_every_inventory_mode(self) -> None:
        base, _ = self._committed_change()
        names = ("data[1].py", "data1.py")
        for name in names:
            (self.target / name).write_text("value = 1\n")
        self._git("add", ".")
        self._git("commit", "-qm", "test: literal filenames")
        head = self._git("rev-parse", "HEAD")
        for arguments in ((), ("--working-tree",), ("--diff", base, head)):
            with self.subTest(mode=arguments):
                self._git("reset", "--hard", head)
                if arguments == ("--working-tree",):
                    for name in names:
                        (self.target / name).write_text("value = 2\n")
                self._inventory(*arguments, "--scope", "data[1].py")
                inventory = json.loads((self.scan / "inventory.json").read_text())
                self.assertEqual(inventory["files"], ["data[1].py"])

    def test_working_tree_refuses_unchecked_index_entries(self) -> None:
        self._committed_change()
        source = self.target / "app.py"
        original = source.read_bytes()
        source.write_text("changed = 1\n")
        self._inventory("--working-tree", "--scope", "app.py")
        for flag in ("assume-unchanged", "skip-worktree"):
            with self.subTest(flag=flag):
                self._git("update-index", f"--{flag}", "--", "app.py")
                try:
                    source.write_text("changed = 1\n")
                    self._inventory("--working-tree", "--scope", "app.py", code=2)
                    self._inventory("--scope", "app.py")
                    self._attest()
                    self._gate("check", str(self.scan))

                    source.write_text("changed = 2\n")
                    self._gate("check", str(self.scan), code=1)
                finally:
                    source.write_bytes(original)
                    self._git("update-index", f"--no-{flag}", "--", "app.py")

    @unittest.skipUnless(os.name == "posix", "requires POSIX transport canaries")
    def test_git_inventory_never_starts_a_lazy_fetch_transport(self) -> None:
        base, head = self._committed_change()
        remote = self.root / "origin.git"
        self._git("clone", "--bare", "--no-hardlinks", str(self.target), str(remote))
        tree = self._git("rev-parse", "HEAD^{tree}")
        self._git("config", "core.repositoryformatversion", "1")
        self._git("config", "extensions.partialclone", "origin")
        self._git("config", "remote.origin.promisor", "true")

        marker = self.root / "transport-ran"
        binary = self.root / "bin"
        binary.mkdir()
        upload_pack = binary / "upload-pack"
        remote_helper = binary / "git-remote-audit-fixture"
        for executable in (upload_pack, remote_helper):
            executable.write_text(f"#!/bin/sh\nprintf touched > {shlex.quote(str(marker))}\nexit 1\n")
            executable.chmod(0o700)
        self._git("config", "remote.origin.uploadpack", str(upload_pack))
        objects = self.target / ".git" / "objects"
        (objects / tree[:2] / tree[2:]).unlink()

        path = str(binary) + os.pathsep + os.environ.get("PATH", "")
        for protocol, url in (("file", str(remote)), ("audit-fixture", "audit-fixture::opaque")):
            with self.subTest(protocol=protocol), patch.dict(os.environ, {"PATH": path}):
                marker.unlink(missing_ok=True)
                self._git("config", "remote.origin.url", url)
                self._git("config", f"protocol.{protocol}.allow", "always")
                self._inventory()
                for arguments in (("--working-tree",), ("--diff", base, head)):
                    git_directory = self.target / ".git"
                    before = {path.relative_to(git_directory): path.read_bytes()
                              for path in git_directory.rglob("*") if path.is_file()}
                    self._inventory(*arguments, code=2)
                    self.assertFalse(marker.exists(), "inventory must not launch a Git transport")
                    self.assertEqual({path.relative_to(git_directory): path.read_bytes()
                                      for path in git_directory.rglob("*") if path.is_file()}, before)

    def test_git_scope_is_a_literal_path_not_a_glob(self) -> None:
        self._committed_change()
        for name in ("[id]", "i"):
            directory = self.target / "pages" / name
            directory.mkdir(parents=True)
            (directory / "route.py").write_text("route = True\n")
        self._git("add", ".")
        self._git("commit", "-qm", "test: literal route directories")

        self._inventory("--scope", "pages/[id]")
        inventory = json.loads((self.scan / "inventory.json").read_text())
        self.assertEqual(inventory["files"], ["pages/[id]/route.py"])

    def test_git_inventory_does_not_execute_configured_clean_filters(self) -> None:
        self._committed_change()
        marker = self.root / "filter-ran"
        (self.target / ".gitattributes").write_text("*.py filter=scan-fixture\n")
        self._git(
            "config",
            "filter.scan-fixture.clean",
            f"cat; printf touched > {shlex.quote(str(marker))}",
        )
        self._git("config", "filter.scan-fixture.required", "true")
        (self.target / "app.py").write_text("filter_fixture = True\n")
        self._git("add", ".")
        self._git("commit", "-qm", "test: configured filter")
        marker.unlink()

        (self.target / "app.py").write_text("changed = True\n")
        self._inventory("--working-tree")
        self.assertFalse(
            marker.exists(), "inventory must not invoke target-configured commands"
        )

    def test_git_inventory_does_not_start_configured_process_filters(self) -> None:
        self._committed_change()
        marker = self.root / "process-filter-ran"
        (self.target / ".gitattributes").write_text("*.py filter=scan-fixture\n")
        self._git("add", ".")
        self._git("commit", "-qm", "test: filter attributes")
        self._git(
            "config",
            "filter.scan-fixture.process",
            f"printf touched > {shlex.quote(str(marker))}",
        )
        self._git("config", "filter.scan-fixture.required", "true")

        (self.target / "app.py").write_text("changed = True\n")
        self._inventory("--working-tree")
        self.assertFalse(
            marker.exists(), "inventory must not start target-configured processes"
        )


if __name__ == "__main__":
    unittest.main()
