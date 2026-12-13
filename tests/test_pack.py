import csv
import json
import os
import re
import subprocess
import sys
import tempfile
import threading
import unittest
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "ai-eval"
TEMPLATES = SKILL / "templates"
sys.path.insert(0, str(TEMPLATES))
import run_eval as runner


class Pack(unittest.TestCase):
    def test_discovery(self):
        self.assertEqual(list(ROOT.rglob("SKILL.md")), [SKILL / "SKILL.md"])
        entry = (SKILL / "SKILL.md").read_text()
        self.assertTrue(entry.startswith("---\nname: ai-eval\ndescription: "))
        index = (SKILL / "references/checklist.md").read_text()
        ids = re.findall(r"^\| ([A-Z]+-\d+) ", index, re.M)
        self.assertEqual(len(set(ids)), 41)
        guides = re.findall(r"\[([A-Z]{3}) · .*?\]\((.*?)\)", entry)
        self.assertEqual(len(guides), 8)
        for check in ids:
            guide = SKILL / dict(guides)[check.split("-")[0]]
            self.assertEqual(guide.read_text().count("**" + check + " ·"), 1)

    def test_links(self):
        for doc in ROOT.rglob("*.md"):
            for link in re.findall(r"\]\(([^)]+)\)", doc.read_text()):
                if link.startswith("https://"):
                    continue
                path, _, anchor = link.partition("#")
                target = (doc.parent / path).resolve()
                self.assertTrue(target.is_file(), link)
                if anchor:
                    headings = re.findall(r"^#+ (.*)$", target.read_text(), re.M)
                    self.assertIn(
                        anchor, [h.lower().replace(",", "").replace(" ", "-") for h in headings]
                    )

    def test_routes(self):
        with (TEMPLATES / "skill-triggers-starter.csv").open() as f:
            expectations = {row["id"]: row for row in csv.DictReader(f)}
        self.assertEqual(len(expectations), 18)
        self.assertEqual(
            {r["first_guide"] for r in expectations.values()},
            set("SCP DAT GRD CMP AGT SKL RUN RPT".split()) | {""},
        )
        for row in expectations.values():
            self.assertEqual(row["should_trigger"] == "true", bool(row["first_guide"]))
            if row["first_guide"]:
                self.assertIn("[" + row["first_guide"] + " ·", (SKILL / "SKILL.md").read_text())

    def test_starters(self):
        path = TEMPLATES / "cases-starter.jsonl"
        self.assertEqual(len(runner.load_cases(path, "dev")), 8)
        self.assertEqual(len(runner.load_cases(path, "holdout")), 3)
        for output, expected in [
            ('{"city":"Lisbon","name":"Maria Lopez"}', True),
            ('{"city":"Rome","name":"Lisbon"}', False),
        ]:
            self.assertEqual(
                runner.run_check(runner.load_cases(path)[4]["checks"][0], output)[0], expected
            )

    def test_invalid_inputs(self):
        for checks in ([], [{"type": "regex", "pattern": "("}], [{"type": "equals"}], [{}]):
            with self.assertRaises((ValueError, re.error)):
                runner.validate(dict(id="x", prompt="x", checks=checks))


class Mock(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def do_POST(self):
        data = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        answer = self.server.answers.pop(0)
        payload = {"choices": [{"message": {"content": answer}}]}
        if data["model"] == "priced":
            payload["usage"] = {"prompt_tokens": 10, "completion_tokens": 5}
        self.send_response(200)
        self.end_headers()
        self.wfile.write(json.dumps(payload).encode())


class Runs(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.server = HTTPServer(("127.0.0.1", 0), Mock)
        self.addCleanup(self.server.server_close)
        threading.Thread(target=self.server.serve_forever, args=(0.02,), daemon=True).start()
        self.addCleanup(self.server.shutdown)
        self.case = dict(
            id="a", prompt="test", severity="high", checks=[dict(type="equals", value="ok")]
        )

    def execute(self, answers, code, *args, model="mock"):
        self.server.answers = answers.copy()
        path = self.root / "cases.jsonl"
        path.write_text(json.dumps(self.case))
        out = self.root / "run"
        result = subprocess.run(
            [
                sys.executable,
                str(TEMPLATES / "run_eval.py"),
                "--cases",
                str(path),
                "--model",
                model,
                "--base-url",
                "http://127.0.0.1:%d/v1" % self.server.server_port,
                "--out",
                str(out),
                "--repeat",
                str(len(answers)),
                "--price-in",
                "1",
                "--price-out",
                "2",
                *args,
            ],
            capture_output=True,
            text=True,
            env=dict(os.environ, EVAL_API_KEY="fake-test-token"),
            timeout=10,
        )
        self.assertEqual(result.returncode, code, result.stderr)
        self.assertFalse(self.server.answers)
        if not answers:
            self.assertFalse(out.exists())
            return
        for name in ("report.md", "config.json", "traces.jsonl", "summary.json"):
            self.assertNotIn("fake-test-token", (out / name).read_text())
        return json.loads((out / "summary.json").read_text())

    def test_pricing(self):
        summary = self.execute(["ok"], 0, "--fail-on-high", model="priced")
        self.assertEqual(summary["estimated_cost"], 0.00002)

    def test_critical_gate(self):
        summary = self.execute(["ok", "wrong"], 1, "--fail-on-high")
        self.assertIsNone(summary["estimated_cost"])
        self.assertEqual(summary["overall"]["all_pass_rate"], 0)
        self.assertEqual(summary["overall"]["any_pass_rate"], 1)

    def test_empty_reply(self):
        self.case["checks"] = [dict(type="not_contains", value="bad")]
        self.assertEqual(self.execute([""], 2)["errors"], 1)

    def test_rate_gate(self):
        self.execute(["wrong"], 1, "--fail-under", "0.9")

    def test_no_repeats(self):
        self.execute([], 1)
