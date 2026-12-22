#!/usr/bin/env python3
"""Pruebas de scripts/criterios.py con resultados conocidos.

Uso:
    python3 scripts/test-criterios.py
"""

from __future__ import annotations

import json
import subprocess
import sys
import unittest
from fractions import Fraction
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent / "criterios.py"
sys.path.insert(0, str(Path(__file__).resolve().parent))
import criterios  # noqa: E402

# Ejemplo resuelto de Ramos, Sánchez y Wogrin, "Decision Theory" (Comillas ICAI), p. 9-10.
COMILLAS = {
    "tipo": "beneficio",
    "alternativas": ["A1", "A2", "A3", "A4"],
    "estados": ["D1", "D2", "D3", "D4"],
    "valores": [[1500, 1500, 1500, 1500],
                [500, 3000, 3000, 3000],
                [-500, 2000, 4500, 4500],
                [-1500, 1000, 3500, 6000]],
    "probabilidades": ["0.1", "0.3", "0.4", "0.2"],
}


def run(data):
    return criterios.analyse(criterios.parse(data))


def crit(res, prefix):
    return next(v for k, v in res["criterios"].items() if k.startswith(prefix))


class KnownResults(unittest.TestCase):
    def test_comillas_example(self):
        r = run(COMILLAS)
        self.assertEqual(crit(r, "optimista")["elige"], ["A4"])
        self.assertEqual(crit(r, "pesimista")["elige"], ["A1"])
        savage = crit(r, "arrepentimiento")
        self.assertEqual(savage["elige"], ["A3"])
        self.assertEqual(savage["puntuaciones"], {"A1": "4500", "A2": "3000", "A3": "2000", "A4": "3000"})
        ev = crit(r, "valor esperado")
        self.assertEqual(ev["puntuaciones"], {"A1": "1500", "A2": "2750", "A3": "3250", "A4": "2750"})
        self.assertEqual(ev["elige"], ["A3"])
        self.assertEqual(r["evpi"], "800")
        self.assertTrue(r["discrepancia"])

    def test_comillas_hurwicz_breakpoint_04(self):
        sweep = run(COMILLAS)["hurwicz_barrido"]
        self.assertEqual(sweep, [
            {"alfa": "[0, 2/5 (~0.4))", "ganan": ["A1"]},
            {"alfa": "2/5 (~0.4)", "ganan": ["A1", "A2", "A3", "A4"]},  # las cuatro valen 1500 en 0.4
            {"alfa": "(2/5 (~0.4), 1]", "ganan": ["A4"]},
        ])

    def test_sweep_merges_cuts_without_winner_change(self):
        # Cortes en 1/4 y 9/20 entre alternativas que no ganan: no deben fragmentar el tramo de A.
        r = run({"tipo": "beneficio", "alternativas": ["A", "B", "C", "D"], "estados": ["s1", "s2", "s3"],
                 "valores": [[10, 10, 10], [12, 8, 10], [9, 9, 9], [20, 0, 5]]})
        self.assertEqual(r["hurwicz_barrido"], [
            {"alfa": "[0, 1/2 (~0.5))", "ganan": ["A"]},
            {"alfa": "1/2 (~0.5)", "ganan": ["A", "B", "D"]},
            {"alfa": "(1/2 (~0.5), 1]", "ganan": ["D"]},
        ])
        self.assertEqual(r["dominadas"], {"C": "A"})
        self.assertEqual(crit(r, "arrepentimiento")["elige"], ["B"])

    def test_loss_matrix_minimax_and_regret(self):
        r = run({"tipo": "perdida", "alternativas": ["X", "Y", "Z"], "estados": ["s1", "s2"],
                 "valores": [[10, 2], [6, 6], [1, 12]]})
        pes = crit(r, "pesimista")
        self.assertEqual(pes["elige"], ["Y"])          # minimax de pérdidas: max 10, 6, 12
        self.assertEqual(pes["puntuaciones"]["Y"], "6")
        self.assertEqual(crit(r, "optimista")["elige"], ["Z"])  # minimin: 1
        # Arrepentimiento: s1 min 1, s2 min 2 -> X:(9,0) Y:(5,4) Z:(0,10)
        self.assertEqual(r["matriz_arrepentimiento"]["Y"], ["5", "4"])
        self.assertEqual(crit(r, "arrepentimiento")["elige"], ["Y"])

    def test_tie_is_reported(self):
        r = run({"tipo": "beneficio", "alternativas": ["A", "B"], "estados": ["s1", "s2"],
                 "valores": [[0, 10], [10, 0]]})
        self.assertEqual(crit(r, "Laplace")["elige"], ["A", "B"])
        self.assertEqual(crit(r, "pesimista")["elige"], ["A", "B"])

    def test_dominance(self):
        r = run({"tipo": "beneficio", "alternativas": ["A", "B", "C"], "estados": ["s1", "s2"],
                 "valores": [[5, 5], [5, 4], [1, 9]]})
        self.assertEqual(r["dominadas"], {"B": "A"})

    def test_exact_decimals_no_float_drift(self):
        r = run({"tipo": "beneficio", "alternativas": ["A", "B"], "estados": ["s1", "s2", "s3"],
                 "valores": [["0.1", "0.2", "0.3"], [0.1, 0.2, 0.3]],
                 "probabilidades": ["0.1", "0.2", "0.7"], "alfa": "0.5"})
        ev = crit(r, "valor esperado")
        self.assertEqual(ev["elige"], ["A", "B"])  # floats y cadenas iguales tras conversión exacta
        self.assertEqual(criterios.to_fraction(0.1, "x"), Fraction(1, 10))


class InvalidInput(unittest.TestCase):
    def assert_rejects(self, data, fragment):
        with self.assertRaises(criterios.InputError) as cm:
            criterios.parse(data)
        self.assertIn(fragment, str(cm.exception))

    def test_probabilities_must_sum_one(self):
        d = dict(COMILLAS, probabilidades=["0.1", "0.3", "0.4", "0.3"])
        self.assert_rejects(d, "no 1")

    def test_missing_type(self):
        d = {k: v for k, v in COMILLAS.items() if k != "tipo"}
        self.assert_rejects(d, "tipo")

    def test_ragged_row(self):
        d = dict(COMILLAS, valores=[[1, 2, 3, 4]] * 3 + [[1, 2]])
        self.assert_rejects(d, "4 valores")

    def test_alpha_range(self):
        self.assert_rejects(dict(COMILLAS, alfa=2), "[0, 1]")

    def test_non_numeric(self):
        self.assert_rejects(dict(COMILLAS, valores=[["x", 1, 1, 1]] * 4), "no es un número")


class Cli(unittest.TestCase):
    def test_cli_stdin_and_exit_codes(self):
        ok = subprocess.run([sys.executable, str(SCRIPT), "-"], input=json.dumps(COMILLAS),
                            capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(ok.returncode, 0, ok.stderr)
        self.assertIn("EVPI", ok.stdout)
        self.assertIn("DISCREPAN", ok.stdout)
        bad = subprocess.run([sys.executable, str(SCRIPT), "-"], input="{", capture_output=True,
                             text=True, encoding="utf-8")
        self.assertEqual(bad.returncode, 2)
        self.assertIn("JSON inválido", bad.stderr)


if __name__ == "__main__":
    unittest.main(verbosity=1)
