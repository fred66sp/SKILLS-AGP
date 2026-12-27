#!/usr/bin/env python3
"""Pruebas de plugins/opencode-skill-log/report.py.

Uso: python3 plugins/opencode-skill-log/test_report.py
Sale 0 si todo pasa; imprime el caso fallido y sale 1 si no.
"""

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

PLUGIN_DIR = Path(__file__).resolve().parent
SCRIPT = PLUGIN_DIR / "report.py"
sys.path.insert(0, str(PLUGIN_DIR))
import report  # noqa: E402


def run_script(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(SCRIPT), *args],
        capture_output=True,
        text=True,
    )


def event(
    ts: str,
    skill: str,
    *,
    session: str = "ses_a",
    agent: str = "orchestrator",
    directory: str = "/home/persona/proyecto",
    status: str = "completed",
) -> str:
    return json.dumps(
        {
            "ts": ts,
            "skill": skill,
            "sessionID": session,
            "agent": agent,
            "directory": directory,
            "status": status,
        },
        ensure_ascii=False,
    )


class ReportTest(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def write_log(self, lines: list[str]) -> Path:
        path = self.root / "skill-usage.jsonl"
        path.write_text("\n".join(lines) + "\n", encoding="utf-8")
        return path

    def generate(self, input_path: Path) -> tuple[subprocess.CompletedProcess, str, Path]:
        output = self.root / "out" / "report.html"
        result = run_script("--input", str(input_path), "--output", str(output))
        html = output.read_text(encoding="utf-8") if output.is_file() else ""
        return result, html, output

    def test_sample_report_has_real_totals(self) -> None:
        log = self.write_log(
            [
                event("2026-12-25T09:00:00.000Z", "opencode", session="ses_a", agent="orchestrator"),
                event("2026-12-25T10:00:00.000Z", "ponytail", session="ses_a", agent="orchestrator"),
                event("2026-12-26T11:30:00.000Z", "opencode", session="ses_b", agent="general", status="error"),
                event("2026-12-27T12:00:00.000Z", "document-redactor", session="ses_b", agent="general"),
                "{ línea corrupta",
                json.dumps({"ts": "2026-12-27T12:10:00.000Z", "agent": "general"}),
            ]
        )
        result, html, _ = self.generate(log)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual((self.root / "out" / "skill-usage.jsonl").read_bytes(), log.read_bytes())
        self.assertIn("<!DOCTYPE html>", html)
        self.assertIn('<span class="card-value" data-stat="total">4</span>', html)
        self.assertIn('<span class="card-value" data-stat="skills">3</span>', html)
        self.assertIn('<span class="card-value" data-stat="sessions">2</span>', html)
        self.assertIn('<span class="card-value" data-stat="agents">2</span>', html)
        self.assertIn('<span class="card-value" data-stat="error-rate">25,0 %</span>', html)
        self.assertIn('<span class="card-hint" data-stat="error-count">1 de 4 usos</span>', html)
        self.assertIn("Se ignoraron 2 líneas no válidas del registro.", html)
        self.assertIn("<code>opencode</code>", html)
        self.assertIn("<code>ponytail</code>", html)
        self.assertIn("<code>document-redactor</code>", html)
        self.assertIn("Mostrando 4 de 4 usos", html)
        # Autocontenido: sin hojas, scripts ni estilos remotos.
        self.assertNotIn('src="http', html)
        self.assertNotIn('href="http', html)
        self.assertNotIn('<link rel="stylesheet"', html)
        self.assertNotIn("<script src=", html)
        self.assertNotIn("@import", html)

    def test_empty_log_shows_explicit_empty_state(self) -> None:
        log = self.write_log([])
        result, html, _ = self.generate(log)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('<span class="card-value" data-stat="total">0</span>', html)
        self.assertIn("no tiene usos todavía", html)
        self.assertIn('<div id="empty-state" class="empty">', html)
        self.assertIn('class="panel table-panel" id="table-panel" hidden>', html)

    def test_missing_log_is_not_an_error(self) -> None:
        missing = self.root / "no-existe.jsonl"
        result, html, _ = self.generate(missing)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("No se encontró el registro en", html)
        self.assertIn('<span class="card-value" data-stat="total">0</span>', html)
        self.assertIn("No se copió el registro", result.stderr)
        self.assertFalse((self.root / "out" / "skill-usage.jsonl").exists())

    def test_missing_log_does_not_overwrite_existing_report(self) -> None:
        missing = self.root / "no-existe.jsonl"
        output = self.root / "out" / "report.html"
        output.parent.mkdir(parents=True)
        output.write_text("informe previo", encoding="utf-8")
        result = run_script("--input", str(missing), "--output", str(output))
        self.assertEqual(result.returncode, 1)
        self.assertIn("No se genera el informe", result.stderr)
        self.assertEqual(output.read_text(encoding="utf-8"), "informe previo")
        self.assertFalse((output.parent / "skill-usage.jsonl").exists())

    def test_log_copy_can_be_chosen_and_is_exact(self) -> None:
        log = self.write_log([event("2026-12-27T12:00:00.000Z", "opencode"), "{ línea corrupta"])
        output = self.root / "informe" / "report.html"
        copy = self.root / "datos" / "copia.jsonl"
        result = run_script("--input", str(log), "--output", str(output), "--log-copy", str(copy))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(copy.read_bytes(), log.read_bytes())

    def test_log_copy_equal_to_input_is_skipped(self) -> None:
        log = self.write_log([event("2026-12-27T12:00:00.000Z", "opencode")])
        before = log.read_bytes()
        output = self.root / "report.html"
        result = run_script("--input", str(log), "--output", str(output), "--log-copy", str(log))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(log.read_bytes(), before)

    def test_skill_names_are_escaped_and_data_cannot_close_script(self) -> None:
        log = self.write_log(
            [
                event("2026-12-27T12:00:00.000Z", '<img src=x onerror="alert(1)">'),
                event("2026-12-27T12:01:00.000Z", "</script><script>alert(1)</script>"),
            ]
        )
        result, html, _ = self.generate(log)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertNotIn('<img src=x onerror="alert(1)">', html)
        self.assertIn("&lt;img src=x onerror=&quot;alert(1)&quot;&gt;", html)
        self.assertNotIn("</script><script>alert(1)</script>", html)

    def test_period_filter_options_and_generated_reference(self) -> None:
        log = self.write_log([event("2026-12-27T12:00:00.000Z", "opencode")])
        _, html, _ = self.generate(log)
        self.assertIn('<option value="7d">Últimos 7 días</option>', html)
        self.assertIn('<option value="30d">Últimos 30 días</option>', html)
        self.assertIn('data-generated-at="', html)

    def test_load_events_tolerates_bad_lines_and_keeps_valid_ones(self) -> None:
        log = self.write_log(
            [
                event("2026-12-27T12:00:00.000Z", "opencode"),
                "no es json",
                json.dumps(["no", "es", "objeto"]),
                json.dumps({"skill": "  "}),
            ]
        )
        loaded = report.load_events(log)
        self.assertTrue(loaded.exists)
        self.assertEqual(len(loaded.events), 1)
        self.assertEqual(loaded.invalid, 3)

    def test_summarize_counts_only_known_values(self) -> None:
        events = [
            report.normalize_event({"ts": "2026-12-27T12:00:00Z", "skill": "a", "sessionID": "s1", "agent": "x"}),
            report.normalize_event({"ts": "2026-12-27T12:01:00Z", "skill": "a", "sessionID": "s2", "agent": "y", "status": "error"}),
            report.normalize_event({"ts": "", "skill": "b"}),
        ]
        summary = report.summarize(events)
        self.assertEqual(summary["total"], 3)
        self.assertEqual(summary["skills"], 2)
        self.assertEqual(summary["sessions"], 2)
        self.assertEqual(summary["agents"], 2)
        self.assertEqual(summary["errors"], 1)
        self.assertAlmostEqual(summary["error_rate"], 100 / 3)
        self.assertEqual(summary["first"], "2026-12-27T12:00:00+00:00")
        self.assertEqual(summary["last"], "2026-12-27T12:01:00+00:00")

    def test_default_paths(self) -> None:
        with mock.patch.dict(os.environ, {"XDG_DATA_HOME": "/datos/prueba"}):
            self.assertEqual(report.default_input(), Path("/datos/prueba/opencode/skill-usage.jsonl"))
        expected = report.REPO_ROOT / "reports" / "skill-usage" / "report.html"
        self.assertEqual(report.default_output(), expected)
        self.assertTrue(report.default_output().is_relative_to(report.REPO_ROOT))
        self.assertEqual(
            report.default_log_copy(report.default_output()),
            report.REPO_ROOT / "reports" / "skill-usage" / "skill-usage.jsonl",
        )

    def test_title_is_configurable_and_escaped(self) -> None:
        log = self.write_log([event("2026-12-27T12:00:00.000Z", "opencode")])
        output = self.root / "t.html"
        result = run_script("--input", str(log), "--output", str(output), "--title", "<Uso & registro>")
        self.assertEqual(result.returncode, 0, result.stderr)
        html = output.read_text(encoding="utf-8")
        self.assertIn("<title>&lt;Uso &amp; registro&gt;</title>", html)
        self.assertNotIn("<title><Uso", html)


if __name__ == "__main__":
    unittest.main()
