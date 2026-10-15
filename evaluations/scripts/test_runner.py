import hashlib
import json
from contextlib import redirect_stdout
from datetime import datetime, timedelta, timezone
from io import StringIO
from pathlib import Path
import tempfile
import unittest

import runner


class RunnerTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.base = Path(self.temp.name)
        self.case = self.base / "case"
        (self.case / "public").mkdir(parents=True)
        (self.case / "private/reference/par").mkdir(parents=True)
        (self.case / "public/request.md").write_text("request\n")
        (self.case / "private/rubric.md").write_text("judge only\n")
        (self.case / "private/reference/par/REQUEST.md").write_text("request\n")
        (self.case / "case.json").write_text(json.dumps({
            "case_id": "synthetic-case", "public_files": ["public/request.md"],
            "private_files": ["private/rubric.md", "private/reference/par/REQUEST.md"]}))
        self.freeze = self.base / "freeze.json"
        files = []
        for path in sorted(p for p in self.case.rglob("*") if p.is_file()):
            data = path.read_bytes()
            files.append({"path": path.relative_to(self.case).as_posix(),
                          "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()})
        aggregate = hashlib.sha256()
        for record in files:
            aggregate.update(record["path"].encode() + b"\0" +
                             (self.case / record["path"]).read_bytes() + b"\0")
        self.freeze.write_text(json.dumps({"files": files, "case_sha256": aggregate.hexdigest()}))
        self.methods = self.base / "methods"
        (self.methods / "to-spec").mkdir(parents=True)
        (self.methods / "to-spec/SKILL.md").write_text("method\n")
        self.context = self.base / "context"
        self.context.mkdir()
        (self.context / "syntax.md").write_text("shared format\n")
        self.runs = self.base / "evaluation-runs"
        self.run_id = "synthetic-001"

    def tearDown(self):
        self.temp.cleanup()

    def prepare(self, budget=250_000):
        args = type("Args", (), {
            "run_id": self.run_id, "case": str(self.case), "freeze": str(self.freeze),
            "arm": [("control", None), ("guided", self.methods)],
            "shared_dir": str(self.context), "budget_bytes": budget,
            "runs_root": str(self.runs),
        })()
        with redirect_stdout(StringIO()):
            runner.prepare(args)
        return self.runs / self.run_id

    def start(self, run, label, ack):
        args = type("Args", (), {"run_id": self.run_id, "arm": label,
                                  "ack_at": runner.iso(ack), "runs_root": str(self.runs)})()
        with redirect_stdout(StringIO()):
            runner.start(args)

    def freeze_arm(self, run, label, stopped, status="complete"):
        args = type("Args", (), {
            "run_id": self.run_id, "arm": label, "stopped_at": runner.iso(stopped),
            "status": status, "reason": "test", "parent_thread_id": None,
            "agent_path": None, "sessions_root": str(self.base / "sessions"),
            "runs_root": str(self.runs),
        })()
        with redirect_stdout(StringIO()):
            runner.freeze(args)
        return json.loads((run / "arms" / label / "freeze.json").read_text())

    def judge_arm(self, run, label, frozen, status="complete"):
        criteria = self.base / f"{label}-criteria.json"
        if status == "complete":
            criteria.write_text(json.dumps({f"criterion-{i}": {"score": 1, "evidence": "ok"}
                                            for i in range(5)}))
        args = type("Args", (), {
            "run_id": self.run_id, "arm": label, "output_sha256": frozen["output_sha256"],
            "rating": "pass" if status == "complete" else "inconclusive",
            "notes": "test judgment", "runs_root": str(self.runs),
            "judge_ack_at": runner.iso(datetime.now(timezone.utc) - timedelta(minutes=1)),
            "judge_cutoff_at": runner.iso(datetime.now(timezone.utc) + timedelta(minutes=3)),
            "judge_status": status,
            "criteria_json": str(criteria) if status == "complete" else None,
        })()
        with redirect_stdout(StringIO()):
            runner.judge(args)
        return json.loads((run / "judgments" / f"{label}.json").read_text())

    def test_fresh_public_workspaces_and_run_id_collision(self):
        run = self.prepare()
        for label in ("control", "guided"):
            workspace = run / "arms" / label / "workspace"
            self.assertTrue((workspace / "public/request.md").is_file())
            self.assertTrue((workspace / "context/syntax.md").is_file())
            self.assertFalse((workspace / "private").exists())
            self.assertFalse(any("reference" in p.parts for p in workspace.rglob("*")))
        manifest = json.loads((run / "manifest.json").read_text())
        self.assertEqual(manifest["arms"]["guided"]["method"]["files"][0]["path"],
                         "to-spec/SKILL.md")
        with self.assertRaisesRegex(ValueError, "already exists"):
            self.prepare()

    def test_input_mutation_blocks_start(self):
        run = self.prepare()
        (run / "snapshot/case/public/request.md").chmod(0o644)
        (run / "snapshot/case/public/request.md").write_text("changed\n")
        ack = datetime.now(timezone.utc)
        with self.assertRaisesRegex(ValueError, "input changed"):
            self.start(run, "control", ack)

    def test_future_timestamps_are_rejected_without_moving_workspace(self):
        run = self.prepare()
        now = datetime.now(timezone.utc)
        with self.assertRaisesRegex(ValueError, "cannot be in the future"):
            self.start(run, "control", now + timedelta(minutes=1))
        self.start(run, "control", now - timedelta(seconds=1))
        with self.assertRaisesRegex(ValueError, "cannot be in the future"):
            self.freeze_arm(run, "control", now + timedelta(minutes=1))
        self.assertTrue((run / "arms/control/workspace").is_dir())

    def test_timeout_is_judgeable_but_never_comparison_eligible(self):
        run = self.prepare()
        now = datetime.now(timezone.utc)
        ack = now - timedelta(minutes=12)
        for label in ("control", "guided"):
            self.start(run, label, ack)
            out = run / "arms" / label / "workspace/output/result.md"
            out.write_text(f"partial {label}\n")
            frozen = self.freeze_arm(run, label, now - timedelta(minutes=3), "timeout")
            self.assertTrue(frozen["late"])
            self.assertEqual(frozen["status"], "timeout")
        for label in ("control", "guided"):
            frozen = json.loads((run / "arms" / label / "freeze.json").read_text())
            with self.assertRaisesRegex(ValueError, "does not match"):
                runner.judge(type("Args", (), {
                    "run_id": self.run_id, "arm": label, "output_sha256": "0" * 64,
                    "rating": "pass", "notes": "", "runs_root": str(self.runs),
                    "judge_ack_at": runner.iso(now - timedelta(minutes=1)),
                    "judge_cutoff_at": runner.iso(now + timedelta(minutes=3)),
                    "judge_status": "complete", "criteria_json": None})())
            verdict = self.judge_arm(run, label, frozen, status="incomplete")
            self.assertFalse(json.loads((run / "judgments" / f"{label}.json").read_text())
                             ["eligible_for_comparison"])
            with self.assertRaises(FileExistsError):
                self.judge_arm(run, label, frozen, status="incomplete")

    def test_budget_is_checked_after_outputs_are_frozen(self):
        run = self.prepare(budget=250_000)
        now = datetime.now(timezone.utc)
        frozen_records = {}
        for label in ("control", "guided"):
            self.start(run, label, now - timedelta(minutes=1))
            (run / "arms" / label / "workspace/output/large.bin").write_bytes(b"x" * 130_000)
            record = self.freeze_arm(run, label, now - timedelta(seconds=20))
            frozen_records[label] = record
            if label == "guided":
                self.assertTrue(record["budget_exceeded"])
        for label, record in frozen_records.items():
            verdict = self.judge_arm(run, label, record)
            self.assertFalse(verdict["eligible_for_comparison"])
            self.assertTrue((run / "judgments" / f"{label}-criteria.json").is_file())

    def test_candidate_input_mutation_is_preserved_but_ineligible(self):
        run = self.prepare()
        now = datetime.now(timezone.utc)
        for label in ("control", "guided"):
            self.start(run, label, now - timedelta(minutes=1))
            workspace = run / "arms" / label / "workspace"
            targets = [workspace / "public/request.md", workspace / "context/syntax.md"]
            if label == "guided":
                targets.append(workspace / "method/to-spec/SKILL.md")
            for path in targets:
                path.chmod(0o644)
                path.write_text("candidate changed input\n")
            (workspace / "output/result.md").write_text("partial result\n")
            frozen = self.freeze_arm(run, label, now)
            if label == "guided":
                self.assertCountEqual(frozen["workspace_input_mutations"], ["public", "context", "method"])
                verdict = self.judge_arm(run, label, frozen)
                self.assertFalse(verdict["eligible_for_comparison"])
                self.assertIn("workspace_input_mutation", verdict["reason_ineligible"])
            else:
                self.assertCountEqual(frozen["workspace_input_mutations"], ["public", "context"])

    def test_native_session_lookup_uses_spawn_path_and_keeps_compact_refs(self):
        sessions = self.base / "sessions/2026/10/15"
        sessions.mkdir(parents=True)
        session_id = "abc-123"
        path = sessions / f"rollout-2026-10-15T00-00-00-{session_id}.jsonl"
        start = datetime.now(timezone.utc) - timedelta(minutes=1)
        stop = datetime.now(timezone.utc) + timedelta(minutes=1)
        events = [
            {"type": "session_meta", "payload": {"id": session_id, "source": {
                "subagent": {"thread_spawn": {"parent_thread_id": "parent-id",
                                                "agent_path": "/root/control"}}}}},
            {"ordinal": 2, "timestamp": runner.iso(start), "type": "response_item",
             "payload": {"type": "custom_tool_call", "name": "exec_command",
                         "call_id": "call-1", "input": {"cmd": "cat public/request.md"}}},
            {"ordinal": 3, "timestamp": runner.iso(stop), "type": "response_item",
             "payload": {"type": "custom_tool_call_output", "call_id": "call-1",
                         "output": "read ok"}},
        ]
        path.write_text("".join(json.dumps(event) + "\n" for event in events))
        found, found_id, spawn = runner.find_session(self.base / "sessions", "parent-id", "/root/control")
        self.assertEqual(found, path.resolve())
        self.assertEqual(found_id, session_id)
        summary = runner.activity(found, found_id, spawn, runner.iso(start), runner.iso(stop))
        self.assertEqual(summary["calls"][0]["call_id"], "call-1")
        self.assertEqual(summary["calls"][0]["command"], "cat public/request.md")
        self.assertNotIn('"input"', json.dumps(summary))
        self.assertIn("input_sha256", summary["calls"][0])


if __name__ == "__main__":
    unittest.main()
