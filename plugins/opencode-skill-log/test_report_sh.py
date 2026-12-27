#!/usr/bin/env python3
"""Pruebas de report.sh: genera el informe y abre el navegador.

Uso: python3 plugins/opencode-skill-log/test_report_sh.py
Sale 0 si todo pasa; imprime el caso fallido y sale 1 si no.
"""

import json
import os
import stat
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
SCRIPT = REPO_ROOT / "report.sh"


def sample_event() -> str:
    return json.dumps(
        {
            "ts": "2026-12-27T12:00:00.000Z",
            "skill": "opencode",
            "sessionID": "ses_a",
            "agent": "orchestrator",
            "directory": "/home/persona/proyecto",
            "status": "completed",
        }
    )


@unittest.skipIf(sys.platform == "win32", "report.sh es un script bash POSIX")
class ReportShTest(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.bin = self.root / "bin"
        self.bin.mkdir()
        self.opened = self.root / "opened.txt"
        opener = self.bin / "xdg-open"
        opener.write_text(
            f'#!/usr/bin/env bash\nprintf "%s" "$1" > "{self.opened}"\n',
            encoding="utf-8",
        )
        opener.chmod(opener.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)
        self.env = {**os.environ, "PATH": f"{self.bin}:{os.environ.get('PATH', '')}"}

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def write_log(self) -> Path:
        log = self.root / "skill-usage.jsonl"
        log.write_text(sample_event() + "\n", encoding="utf-8")
        return log

    def run_script(self, *args: str) -> subprocess.CompletedProcess:
        return subprocess.run(
            ["bash", str(SCRIPT), *args],
            capture_output=True,
            text=True,
            env=self.env,
        )

    def test_generates_report_and_opens_browser(self) -> None:
        log = self.write_log()
        output = self.root / "out" / "report.html"
        result = self.run_script("--input", str(log), "--output", str(output))
        self.assertEqual(result.returncode, 0, result.stderr)
        resolved = output.resolve()
        self.assertTrue(output.is_file())
        self.assertEqual((output.parent / "skill-usage.jsonl").read_bytes(), log.read_bytes())
        self.assertIn(f"Informe: {resolved}", result.stdout)
        self.assertEqual(self.opened.read_text(encoding="utf-8"), str(resolved))

    def test_help_does_not_open_browser(self) -> None:
        result = self.run_script("--help")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("usage:", result.stdout)
        self.assertFalse(self.opened.exists())

    def test_missing_log_with_existing_report_fails_without_opening(self) -> None:
        output = self.root / "out" / "report.html"
        output.parent.mkdir(parents=True)
        output.write_text("informe previo", encoding="utf-8")
        result = self.run_script("--input", str(self.root / "no-existe.jsonl"), "--output", str(output))
        self.assertEqual(result.returncode, 1)
        self.assertEqual(output.read_text(encoding="utf-8"), "informe previo")
        self.assertFalse(self.opened.exists())

    def test_generator_failure_does_not_open_browser(self) -> None:
        log = self.write_log()
        blocker = self.root / "bloqueo"
        blocker.write_text("x", encoding="utf-8")
        result = self.run_script("--input", str(log), "--output", str(blocker / "report.html"))
        self.assertEqual(result.returncode, 1)
        self.assertFalse(self.opened.exists())


if __name__ == "__main__":
    unittest.main()
