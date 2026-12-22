#!/usr/bin/env python3
"""Aplica los criterios clásicos de decisión a una matriz de resultados.

Aritmética exacta con fractions.Fraction: nunca coma flotante binaria.

Uso:
    python3 scripts/criterios.py matriz.json
    python3 scripts/criterios.py - < matriz.json
    python3 scripts/criterios.py matriz.json --json

Entrada (JSON):
{
  "tipo": "beneficio" | "perdida",          # obligatorio
  "alternativas": ["A1", "A2"],             # obligatorio
  "estados": ["E1", "E2"],                  # obligatorio
  "valores": [["1500", "1500"], ...],       # obligatorio; números o cadenas decimales
  "probabilidades": ["0.1", "0.9"],         # opcional; deben sumar 1 exactamente
  "alfa": "0.5"                             # opcional; índice de optimismo de Hurwicz
}

Salida: puntuación y alternativa(s) elegida(s) por cada criterio, con empates
explícitos, alternativas dominadas, matriz de arrepentimiento, barrido de Hurwicz
en [0, 1] y, si hay probabilidades, valor esperado y EVPI.
Código de salida 0 si todo va bien; 2 si la entrada es inválida (mensaje en stderr).
"""

from __future__ import annotations

import argparse
import json
import sys
from fractions import Fraction


class InputError(ValueError):
    pass


def to_fraction(value, where: str) -> Fraction:
    if isinstance(value, bool) or not isinstance(value, (int, float, str)):
        raise InputError(f"{where}: '{value}' no es un número.")
    if isinstance(value, float):
        # repr da el decimal más corto que representa el float; evita arrastrar el error binario.
        value = repr(value)
    try:
        return Fraction(str(value).strip())
    except (ValueError, ZeroDivisionError):
        raise InputError(f"{where}: '{value}' no es un número válido (usa punto decimal, p. ej. \"0.25\").")


def parse(data: dict) -> dict:
    if not isinstance(data, dict):
        raise InputError("La entrada debe ser un objeto JSON.")
    kind = data.get("tipo")
    if kind not in ("beneficio", "perdida"):
        raise InputError("Falta 'tipo' o no es 'beneficio' ni 'perdida'. Indica si los valores son ganancias o pérdidas.")
    alts, states, rows = data.get("alternativas"), data.get("estados"), data.get("valores")
    if not isinstance(alts, list) or len(alts) < 2:
        raise InputError("'alternativas' debe ser una lista con al menos 2 elementos.")
    if not isinstance(states, list) or len(states) < 1:
        raise InputError("'estados' debe ser una lista con al menos 1 elemento.")
    if len(set(map(str, alts))) != len(alts) or len(set(map(str, states))) != len(states):
        raise InputError("Hay nombres repetidos en 'alternativas' o en 'estados'.")
    if not isinstance(rows, list) or len(rows) != len(alts):
        raise InputError(f"'valores' debe tener una fila por alternativa ({len(alts)}).")
    matrix = []
    for i, row in enumerate(rows):
        if not isinstance(row, list) or len(row) != len(states):
            raise InputError(f"La fila de '{alts[i]}' debe tener {len(states)} valores, uno por estado.")
        matrix.append([to_fraction(v, f"valores[{alts[i]}][{states[j]}]") for j, v in enumerate(row)])

    probs = None
    if data.get("probabilidades") is not None:
        raw = data["probabilidades"]
        if not isinstance(raw, list) or len(raw) != len(states):
            raise InputError(f"'probabilidades' debe tener {len(states)} valores, uno por estado.")
        probs = [to_fraction(p, f"probabilidades[{states[j]}]") for j, p in enumerate(raw)]
        if any(p < 0 for p in probs):
            raise InputError("Ninguna probabilidad puede ser negativa.")
        if sum(probs) != 1:
            raise InputError(f"Las probabilidades suman {fmt(sum(probs))}, no 1. Corrígelas; no se normalizan en silencio.")

    alpha = None
    if data.get("alfa") is not None:
        alpha = to_fraction(data["alfa"], "alfa")
        if not 0 <= alpha <= 1:
            raise InputError("'alfa' debe estar en [0, 1].")

    # Internamente se trabaja siempre con utilidades (más es mejor).
    util = matrix if kind == "beneficio" else [[-v for v in row] for row in matrix]
    return {"kind": kind, "alts": [str(a) for a in alts], "states": [str(s) for s in states],
            "matrix": matrix, "util": util, "probs": probs, "alpha": alpha}


def fmt(x: Fraction) -> str:
    if x.denominator == 1:
        return str(x.numerator)
    s = f"{float(x):.6g}"
    return f"{x.numerator}/{x.denominator} (~{s})"


def best(alts: list[str], scores: list[Fraction], maximize: bool = True) -> list[str]:
    target = max(scores) if maximize else min(scores)
    return [a for a, s in zip(alts, scores) if s == target]


def dominated(alts, util):
    """Alternativas débilmente dominadas: otra es >= en todo estado y > en alguno."""
    out = {}
    for i, a in enumerate(alts):
        for k, b in enumerate(alts):
            if i != k and all(x >= y for x, y in zip(util[k], util[i])) and any(x > y for x, y in zip(util[k], util[i])):
                out[a] = b
                break
    return out


def hurwicz_sweep(alts, util):
    """Intervalos de alfa en [0, 1] donde gana cada alternativa (puntuación lineal en alfa)."""
    lines = [(min(r), max(r) - min(r)) for r in util]  # H(a) = min + a*(max-min)
    cuts = {Fraction(0), Fraction(1)}
    for i in range(len(lines)):
        for k in range(i + 1, len(lines)):
            (b1, m1), (b2, m2) = lines[i], lines[k]
            if m1 != m2:
                x = (b2 - b1) / (m1 - m2)
                if 0 < x < 1:
                    cuts.add(x)
    pts = sorted(cuts)

    def winners(a):
        return best(alts, [b + a * m for b, m in lines])

    # Piezas alternas: punto [p, p] e intervalo abierto (p, q). Se fusionan las contiguas con los mismos ganadores.
    pieces = []
    for idx, p in enumerate(pts):
        pieces.append([p, True, p, True, winners(p)])
        if idx + 1 < len(pts):
            q = pts[idx + 1]
            pieces.append([p, False, q, False, winners((p + q) / 2)])
    merged = []
    for lo, lo_in, hi, hi_in, win in pieces:
        if merged and merged[-1][4] == win:
            merged[-1][2], merged[-1][3] = hi, hi_in
        else:
            merged.append([lo, lo_in, hi, hi_in, win])
    out = []
    for lo, lo_in, hi, hi_in, win in merged:
        label = fmt(lo) if lo == hi else f"{'[' if lo_in else '('}{fmt(lo)}, {fmt(hi)}{']' if hi_in else ')'}"
        out.append({"alfa": label, "ganan": win})
    return out


def analyse(m: dict) -> dict:
    alts, util, kind = m["alts"], m["util"], m["kind"]
    loss = kind == "perdida"
    sign = -1 if loss else 1  # para mostrar puntuaciones en las unidades originales
    res = {"tipo": kind, "criterios": {}}

    worst = [min(r) for r in util]
    best_case = [max(r) for r in util]
    res["criterios"]["optimista (maximax / minimin)"] = {
        "puntuaciones": {a: fmt(sign * s) for a, s in zip(alts, best_case)},
        "elige": best(alts, best_case)}
    res["criterios"]["pesimista (maximin de Wald / minimax de pérdidas)"] = {
        "puntuaciones": {a: fmt(sign * s) for a, s in zip(alts, worst)},
        "elige": best(alts, worst)}

    col_best = [max(util[i][j] for i in range(len(alts))) for j in range(len(m["states"]))]
    regret = [[col_best[j] - row[j] for j in range(len(row))] for row in util]
    max_regret = [max(r) for r in regret]
    res["criterios"]["arrepentimiento minimax (Savage)"] = {
        "puntuaciones": {a: fmt(s) for a, s in zip(alts, max_regret)},
        "elige": best(alts, max_regret, maximize=False)}
    res["matriz_arrepentimiento"] = {a: [fmt(x) for x in r] for a, r in zip(alts, regret)}

    n = len(m["states"])
    lap = [sum(r) / n for r in util]
    res["criterios"]["Laplace (equiprobabilidad supuesta)"] = {
        "puntuaciones": {a: fmt(sign * s) for a, s in zip(alts, lap)},
        "elige": best(alts, lap),
        "aviso": "Supone estados equiprobables: justifica ese supuesto antes de usarlo."}

    if m["alpha"] is not None:
        a_ = m["alpha"]
        h = [mn + a_ * (mx - mn) for mn, mx in zip(worst, best_case)]
        res["criterios"][f"Hurwicz (alfa={fmt(a_)})"] = {
            "puntuaciones": {a: fmt(sign * s) for a, s in zip(alts, h)},
            "elige": best(alts, h)}
    res["hurwicz_barrido"] = hurwicz_sweep(alts, util)

    if m["probs"] is not None:
        p = m["probs"]
        ev = [sum(x * q for x, q in zip(r, p)) for r in util]
        chosen = best(alts, ev)
        ewpi = sum(c * q for c, q in zip(col_best, p))
        res["criterios"]["valor esperado"] = {
            "puntuaciones": {a: fmt(sign * s) for a, s in zip(alts, ev)},
            "elige": chosen}
        res["evpi"] = fmt(ewpi - max(ev))

    res["dominadas"] = dominated(alts, util)
    elections = {tuple(v["elige"]) for v in res["criterios"].values()}
    res["discrepancia"] = len(elections) > 1
    return res


def render(res: dict) -> str:
    out = [f"Tipo de matriz: {res['tipo']}"]
    for name, c in res["criterios"].items():
        tie = " (EMPATE)" if len(c["elige"]) > 1 else ""
        scores = ", ".join(f"{a}={s}" for a, s in c["puntuaciones"].items())
        out.append(f"- {name}: elige {', '.join(c['elige'])}{tie} | {scores}")
        if "aviso" in c:
            out.append(f"    aviso: {c['aviso']}")
    out.append("Matriz de arrepentimiento:")
    for a, r in res["matriz_arrepentimiento"].items():
        out.append(f"    {a}: {', '.join(r)}")
    out.append("Hurwicz según alfa (0 = pesimista, 1 = optimista):")
    for s in res["hurwicz_barrido"]:
        out.append(f"    alfa {s['alfa']}: {', '.join(s['ganan'])}")
    if "evpi" in res:
        out.append(f"EVPI (valor de la información perfecta): {res['evpi']}")
    if res["dominadas"]:
        out.append("Dominadas: " + ", ".join(f"{a} (por {b})" for a, b in res["dominadas"].items()))
    else:
        out.append("Dominadas: ninguna")
    out.append("Los criterios DISCREPAN: explica qué supuesto decide." if res["discrepancia"]
               else "Todos los criterios coinciden.")
    return "\n".join(out)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Criterios de decisión sobre una matriz de resultados.")
    ap.add_argument("entrada", help="Fichero JSON o '-' para stdin.")
    ap.add_argument("--json", action="store_true", help="Salida en JSON.")
    args = ap.parse_args(argv)
    try:
        raw = sys.stdin.read() if args.entrada == "-" else open(args.entrada, encoding="utf-8").read()
        data = json.loads(raw)
        res = analyse(parse(data))
    except FileNotFoundError:
        print(f"ERROR: no existe el fichero '{args.entrada}'.", file=sys.stderr)
        return 2
    except json.JSONDecodeError as e:
        print(f"ERROR: JSON inválido ({e}).", file=sys.stderr)
        return 2
    except InputError as e:
        print(f"ERROR: {e}", file=sys.stderr)
        return 2
    print(json.dumps(res, ensure_ascii=False, indent=2) if args.json else render(res))
    return 0


if __name__ == "__main__":
    sys.exit(main())
