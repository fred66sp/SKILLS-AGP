#!/usr/bin/env python3
"""Genera un informe HTML estático del uso de skills registrado por opencode-skill-log.

Lee el registro JSONL que escribe el plugin `opencode-skill-log` y escribe un
único HTML autocontenido (CSS, JS y SVG en línea, sin peticiones externas)
que funciona abierto por `file://`.

Uso:
    python3 plugins/opencode-skill-log/report.py [--input RUTA]
        [--output RUTA] [--log-copy RUTA] [--open] [--title TEXTO]

Por defecto escribe `reports/skill-usage/report.html` y copia el registro leído
en `reports/skill-usage/skill-usage.jsonl`, ambos dentro del repositorio.

Códigos de salida:
    0  informe generado (aunque no haya usos o falte el registro)
    1  no se pudo escribir el informe
    2  error de uso
"""

from __future__ import annotations

import argparse
import html
import json
import os
import shutil
import sys
import webbrowser
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path

TITLE_DEFAULT = "Uso de skills en OpenCode"
REPO_ROOT = Path(__file__).resolve().parents[2]


def default_data_dir() -> Path:
    """Directorio de datos de OpenCode en esta máquina."""
    base = os.environ.get("XDG_DATA_HOME")
    root = Path(base) if base else Path.home() / ".local" / "share"
    return root / "opencode"


def default_input() -> Path:
    return default_data_dir() / "skill-usage.jsonl"


def default_output() -> Path:
    """Informe versionado dentro del repositorio."""
    return REPO_ROOT / "reports" / "skill-usage" / "report.html"


def default_log_copy(output: Path) -> Path:
    """Copia del registro junto al informe, para versionarla con él."""
    return output.parent / "skill-usage.jsonl"


@dataclass
class LoadResult:
    events: list[dict]
    invalid: int
    exists: bool


def parse_ts(value: object) -> datetime | None:
    """Interpreta una marca ISO 8601 y la normaliza a UTC."""
    if not isinstance(value, str) or not value.strip():
        return None
    text = value.strip()
    if text.endswith("Z"):
        text = text[:-1] + "+00:00"
    try:
        parsed = datetime.fromisoformat(text)
    except ValueError:
        return None
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=timezone.utc)
    return parsed.astimezone(timezone.utc)


def normalize_event(value: dict) -> dict:
    """Deja solo los campos que el informe necesita y los tipa con valores seguros."""
    skill = value.get("skill")
    if not isinstance(skill, str) or not skill.strip():
        raise ValueError("evento sin skill")
    status = "error" if value.get("status") == "error" else "completed"
    result = {}
    for key in ("ts", "sessionID", "agent", "directory"):
        raw = value.get(key)
        result[key] = raw.strip() if isinstance(raw, str) and raw.strip() else None
    result["ts"] = result["ts"] or ""
    result["skill"] = skill.strip()
    result["status"] = status
    return result


def load_events(path: Path) -> LoadResult:
    """Lee el JSONL tolerando líneas vacías o corruptas sin tocar el fichero."""
    if not path.is_file():
        return LoadResult(events=[], invalid=0, exists=False)
    events: list[dict] = []
    invalid = 0
    with path.open("r", encoding="utf-8", errors="replace") as handle:
        for raw in handle:
            line = raw.strip()
            if not line:
                continue
            try:
                value = json.loads(line)
                if not isinstance(value, dict):
                    raise ValueError("no es un objeto")
                events.append(normalize_event(value))
            except (json.JSONDecodeError, ValueError):
                invalid += 1
    return LoadResult(events=events, invalid=invalid, exists=True)


def summarize(events: list[dict]) -> dict:
    """Cifras del periodo completo que se pintan en las tarjetas de resumen."""
    dates = [d for d in (parse_ts(event["ts"]) for event in events) if d is not None]
    errors = sum(1 for event in events if event["status"] == "error")
    total = len(events)
    return {
        "total": total,
        "skills": len({event["skill"] for event in events}),
        "sessions": len({event["sessionID"] for event in events if event["sessionID"]}),
        "agents": len({event["agent"] for event in events if event["agent"]}),
        "errors": errors,
        "error_rate": (errors / total * 100.0) if total else 0.0,
        "first": min(dates).isoformat() if dates else None,
        "last": max(dates).isoformat() if dates else None,
    }


def format_percent(rate: float) -> str:
    return f"{rate:.1f}".replace(".", ",") + " %"


def display_ts(value: str) -> str:
    parsed = parse_ts(value)
    if parsed is None:
        return value or "—"
    return parsed.strftime("%Y-%m-%d %H:%M:%S UTC")


def plural_lines(count: int) -> str:
    return "1 línea no válida" if count == 1 else f"{count} líneas no válidas"


def escape(value: object) -> str:
    return html.escape("" if value is None else str(value), quote=True)


def sorted_events(events: list[dict]) -> list[dict]:
    epoch = datetime.fromtimestamp(0, timezone.utc)
    return sorted(events, key=lambda event: parse_ts(event["ts"]) or epoch, reverse=True)


def render_rows(events: list[dict]) -> str:
    rows = []
    for event in events:
        error = event["status"] == "error"
        pill = "pill pill-error" if error else "pill pill-ok"
        label = "Error" if error else "Completado"
        rows.append(
            "<tr>"
            f'<td class="col-ts">{escape(display_ts(event["ts"]))}</td>'
            f"<td><code>{escape(event['skill'])}</code></td>"
            f"<td>{escape(event['agent'] or '—')}</td>"
            f'<td><code class="mono-muted">{escape(event["sessionID"] or "—")}</code></td>'
            f"<td>{escape(event['directory'] or '—')}</td>"
            f'<td><span class="{pill}">{label}</span></td>'
            "</tr>"
        )
    return "\n".join(rows)


def render_cards(summary: dict) -> str:
    cards = [
        ("Usos totales", "total", str(summary["total"]), ""),
        ("Skills distintas", "skills", str(summary["skills"]), ""),
        ("Sesiones", "sessions", str(summary["sessions"]), ""),
        ("Agentes", "agents", str(summary["agents"]), ""),
        (
            "Tasa de error",
            "error-rate",
            format_percent(summary["error_rate"]),
            f'{summary["errors"]} de {summary["total"]} usos',
        ),
    ]
    parts = []
    for label, stat, value, hint in cards:
        hint_html = f'<span class="card-hint" data-stat="error-count">{escape(hint)}</span>' if hint else ""
        parts.append(
            '<article class="card">'
            f'<span class="card-label">{escape(label)}</span>'
            f'<span class="card-value" data-stat="{stat}">{escape(value)}</span>'
            f"{hint_html}"
            "</article>"
        )
    return "\n".join(parts)


def render_html(
    events: list[dict],
    *,
    input_path: Path,
    generated_at: datetime,
    invalid: int,
    exists: bool,
    title: str,
) -> str:
    summary = summarize(events)
    generated_text = generated_at.astimezone(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
    if summary["first"] and summary["last"]:
        period_text = f'{display_ts(summary["first"])} → {display_ts(summary["last"])}'
    else:
        period_text = "sin usos registrados"

    meta = (
        f"Registro: <code>{escape(str(input_path))}</code> · "
        f"Generado: {escape(generated_text)} · Periodo: {escape(period_text)}"
    )

    notices = []
    if invalid:
        notices.append(
            f'<p class="notice" role="status">Se ignoraron {plural_lines(invalid)} del registro.</p>'
        )
    if not exists:
        empty_message = (
            f"No se encontró el registro en <code>{escape(str(input_path))}</code>. "
            "El plugin <code>opencode-skill-log</code> escribirá una línea por cada uso de skill; "
            "después, vuelve a ejecutar <code>python3 plugins/opencode-skill-log/report.py</code>."
        )
    else:
        empty_message = (
            f"El registro <code>{escape(str(input_path))}</code> no tiene usos todavía. "
            "Cuando uses una skill en OpenCode, vuelve a ejecutar "
            "<code>python3 plugins/opencode-skill-log/report.py</code>."
        )

    payload = {
        "events": events,
        "generatedAt": generated_at.astimezone(timezone.utc).isoformat(),
        "inputPath": str(input_path),
    }
    # `</script>` dentro de un JSON rompería el bloque: se escapa `<` como \u003c.
    data_json = json.dumps(payload, ensure_ascii=False).replace("<", "\\u003c")

    body = HTML_TEMPLATE
    replacements = {
        "@@TITLE@@": escape(title),
        "@@STYLES@@": STYLES,
        "@@SCRIPT@@": SCRIPT,
        "@@GENERATED_AT@@": escape(generated_at.astimezone(timezone.utc).isoformat()),
        "@@META@@": meta,
        "@@NOTICES@@": "\n".join(notices),
        "@@CARDS@@": render_cards(summary),
        "@@TOTAL@@": str(summary["total"]),
        "@@EMPTY_HIDDEN@@": " hidden" if events else "",
        "@@EMPTY_MESSAGE@@": empty_message,
        "@@TABLE_HIDDEN@@": "" if events else " hidden",
        "@@ROWS@@": render_rows(sorted_events(events)),
        "@@DATA_JSON@@": data_json,
    }
    for marker, value in replacements.items():
        body = body.replace(marker, value)
    return body


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Genera el informe HTML estático del uso de skills de OpenCode.",
    )
    parser.add_argument(
        "--input",
        type=Path,
        default=default_input(),
        help="registro JSONL de entrada (por defecto ~/.local/share/opencode/skill-usage.jsonl)",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=default_output(),
        help="HTML de salida (por defecto reports/skill-usage/report.html en el repositorio)",
    )
    parser.add_argument(
        "--log-copy",
        type=Path,
        default=None,
        help="copia del registro leído (por defecto skill-usage.jsonl junto al HTML)",
    )
    parser.add_argument(
        "--title",
        default=TITLE_DEFAULT,
        help=f"título del informe (por defecto «{TITLE_DEFAULT}»)",
    )
    parser.add_argument(
        "--open",
        action="store_true",
        help="abre el informe en el navegador al terminar",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    loaded = load_events(args.input)
    generated_at = datetime.now(timezone.utc)
    document = render_html(
        loaded.events,
        input_path=args.input,
        generated_at=generated_at,
        invalid=loaded.invalid,
        exists=loaded.exists,
        title=args.title,
    )
    log_copy = args.log_copy if args.log_copy is not None else default_log_copy(args.output)
    if not loaded.exists and (args.output.exists() or log_copy.exists()):
        print(
            f"No se genera el informe: no existe el registro {args.input} y ya hay un "
            f"informe o una copia en {args.output.parent}; no se sobrescriben.",
            file=sys.stderr,
        )
        return 1
    try:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(document, encoding="utf-8")
    except OSError as error:
        print(f"No se pudo escribir el informe en {args.output}: {error}", file=sys.stderr)
        return 1
    if loaded.exists:
        try:
            if args.input.resolve() != log_copy.resolve():
                log_copy.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(args.input, log_copy)
        except OSError as error:
            print(f"No se pudo copiar el registro a {log_copy}: {error}", file=sys.stderr)
            return 1
    else:
        print(f"No se copió el registro: no existe {args.input}", file=sys.stderr)
    print(args.output)
    if args.open:
        webbrowser.open(args.output.resolve().as_uri())
    return 0


STYLES = """
:root {
  color-scheme: light dark;
  --bg: #f8fafc;
  --bg-elev: #ffffff;
  --bg-soft: #f1f5f9;
  --text: #0f172a;
  --muted: #5f6b80;
  --border: #e2e8f0;
  --border-strong: #cbd5e1;
  --ok: #10b981;
  --ok-text: #047857;
  --warn: #f59e0b;
  --warn-text: #b45309;
  --error-text: #b91c1c;
  --accent: #0f766e;
  --accent-2: #0d9488;
  --accent-soft: rgba(15, 118, 110, .12);
  --on-accent: #ffffff;
  --code-bg: #0a0f1c;
  --code-text: #e5e7eb;
  --shadow: 0 1px 2px rgba(15, 23, 42, .05), 0 8px 24px -12px rgba(15, 23, 42, .18);
  --radius: 16px;
  --radius-sm: 10px;
  --font: Inter, ui-sans-serif, system-ui, -apple-system, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
  --mono: "JetBrains Mono", ui-monospace, "SF Mono", "Fira Code", Menlo, Consolas, monospace;
}
:root[data-theme="dark"] {
  --bg: #0a0f1c;
  --bg-elev: #111827;
  --bg-soft: #1f2937;
  --text: #e5e7eb;
  --muted: #94a3b8;
  --border: #334155;
  --border-strong: #475569;
  --ok: #34d399;
  --ok-text: #34d399;
  --warn: #fbbf24;
  --warn-text: #fbbf24;
  --error-text: #f87171;
  --accent: #2dd4bf;
  --accent-2: #14b8a6;
  --accent-soft: rgba(45, 212, 191, .16);
  --on-accent: #042f2e;
  --code-bg: #070b16;
  --code-text: #e5e7eb;
  --shadow: 0 1px 2px rgba(0, 0, 0, .4), 0 12px 32px -18px rgba(0, 0, 0, .8);
}
* { box-sizing: border-box; }
html { -webkit-text-size-adjust: 100%; }
body { margin: 0; font-family: var(--font); background: var(--bg); color: var(--text); line-height: 1.5; }
code { font-family: var(--mono); }
.topbar { position: sticky; top: 0; z-index: 10; display: flex; align-items: center; justify-content: space-between; gap: 1rem; padding: .75rem 1.25rem; background: color-mix(in srgb, var(--bg-elev) 90%, transparent); backdrop-filter: blur(8px); border-bottom: 1px solid var(--border); }
.brand { display: flex; align-items: center; gap: .6rem; font-weight: 700; min-width: 0; }
.brand-mark { width: 28px; height: 28px; flex: none; border-radius: 8px; background: var(--accent); color: var(--on-accent); display: inline-grid; place-items: center; font-size: .75rem; font-weight: 800; letter-spacing: .02em; }
main { max-width: 1120px; margin: 0 auto; padding: 1.5rem; }
.hero h1 { font-size: clamp(1.5rem, 3vw, 2.1rem); margin: .5rem 0 .25rem; letter-spacing: -.02em; }
.hero .meta { margin: 0; color: var(--muted); font-size: .9rem; overflow-wrap: anywhere; }
.meta code, .empty code, .notice code, td code { font-family: var(--mono); font-size: .85em; background: var(--bg-soft); padding: .1rem .3rem; border-radius: 5px; }
.notice { background: var(--bg-soft); border-left: 4px solid var(--warn); padding: .65rem .85rem; border-radius: 8px; margin: .75rem 0; }
.cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(160px, 1fr)); gap: 1rem; margin: 1.25rem 0; }
.card { background: var(--bg-elev); border: 1px solid var(--border); border-radius: var(--radius-sm); padding: 1rem; display: flex; flex-direction: column; gap: .25rem; box-shadow: var(--shadow); min-width: 0; }
.card-label { color: var(--muted); font-size: .78rem; text-transform: uppercase; letter-spacing: .04em; }
.card-value { font-size: 1.75rem; font-weight: 700; font-variant-numeric: tabular-nums; line-height: 1.2; }
.card-hint { color: var(--muted); font-size: .8rem; }
.filters { background: var(--bg-elev); border: 1px solid var(--border); border-radius: var(--radius-sm); padding: 1rem; display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: .75rem 1rem; align-items: end; box-shadow: var(--shadow); }
.field { display: flex; flex-direction: column; gap: .25rem; min-width: 0; }
.field label { font-size: .8rem; color: var(--muted); }
.field-search { grid-column: span 2; }
select, input[type="search"] { font: inherit; color: inherit; background: var(--bg); border: 1px solid var(--border-strong); border-radius: 8px; padding: .45rem .55rem; min-height: 2.25rem; min-width: 0; width: 100%; }
select:focus-visible, input:focus-visible, button:focus-visible { outline: 3px solid var(--accent-2); outline-offset: 2px; }
.filters-foot { grid-column: 1 / -1; display: flex; flex-wrap: wrap; align-items: center; gap: 1rem; }
.filter-count { color: var(--muted); font-size: .9rem; }
.button { font: inherit; font-weight: 600; cursor: pointer; background: var(--accent); color: var(--on-accent); border: 1px solid transparent; border-radius: 8px; padding: .45rem .75rem; }
.button:hover { background: var(--accent-2); }
.topbar .button { background: transparent; color: var(--text); border-color: var(--border-strong); }
.topbar .button:hover { background: var(--bg-soft); }
.charts { display: grid; grid-template-columns: repeat(auto-fit, minmax(420px, 1fr)); gap: 1rem; margin: 1.25rem 0; }
.panel { background: var(--bg-elev); border: 1px solid var(--border); border-radius: var(--radius-sm); padding: 1rem; box-shadow: var(--shadow); min-width: 0; margin: 0; }
.panel figcaption, .panel h2 { font-weight: 700; margin: 0 0 .75rem; }
.panel h2 { font-size: 1rem; }
.chart { min-height: 3rem; color: var(--muted); font-size: .9rem; }
.chart svg { width: 100%; height: auto; display: block; }
.chart-label { fill: var(--muted); font-size: 13px; font-family: var(--font); }
.chart-value { fill: var(--text); font-size: 13px; font-weight: 600; font-family: var(--font); }
.chart-bar { fill: var(--accent); }
.chart-axis { stroke: var(--border-strong); stroke-width: 1; }
.table-wrap { overflow-x: auto; }
table { width: 100%; border-collapse: collapse; font-size: .9rem; }
th, td { text-align: left; padding: .55rem .6rem; border-bottom: 1px solid var(--border); vertical-align: top; }
th { white-space: nowrap; }
.sort { all: unset; cursor: pointer; font-weight: 700; color: var(--text); padding: .1rem 0; }
.sort:hover { color: var(--accent); }
.sort::after { content: " ↕"; color: var(--muted); font-weight: 400; }
.sort[data-dir="asc"]::after { content: " ↑"; color: var(--accent); }
.sort[data-dir="desc"]::after { content: " ↓"; color: var(--accent); }
.col-ts { white-space: nowrap; font-variant-numeric: tabular-nums; }
.mono-muted { color: var(--muted); }
.pill { display: inline-block; padding: .1rem .5rem; border-radius: 999px; font-size: .78rem; font-weight: 600; border: 1px solid transparent; white-space: nowrap; }
.pill-ok { background: color-mix(in srgb, var(--ok) 15%, transparent); color: var(--ok-text); border-color: color-mix(in srgb, var(--ok) 40%, transparent); }
.pill-error { background: color-mix(in srgb, var(--error-text) 12%, transparent); color: var(--error-text); border-color: color-mix(in srgb, var(--error-text) 35%, transparent); }
.empty { color: var(--muted); background: var(--bg-soft); border: 1px dashed var(--border-strong); border-radius: var(--radius-sm); padding: 1rem; margin: 1rem 0; }
@media (max-width: 640px) {
  main { padding: 1rem; }
  .topbar { padding: .6rem .8rem; }
  .field-search { grid-column: 1 / -1; }
  .charts { grid-template-columns: 1fr; }
}
@media (max-width: 520px) {
  .chart { overflow-x: auto; }
  .chart svg { min-width: 440px; }
}
@media (prefers-reduced-motion: reduce) {
  * { scroll-behavior: auto !important; }
}
"""

SCRIPT = r"""
(function () {
  "use strict";
  var SVG_NS = "http://www.w3.org/2000/svg";
  var payloadEl = document.getElementById("skill-usage-data");
  var payload = {};
  try { payload = JSON.parse((payloadEl && payloadEl.textContent) || "{}"); } catch (e) { payload = {}; }
  var events = Array.isArray(payload.events) ? payload.events : [];
  var generatedAt = payload.generatedAt || document.body.getAttribute("data-generated-at") || "";
  var reference = Date.parse(generatedAt);
  if (!Number.isFinite(reference)) reference = Date.now();

  var state = {
    period: "all",
    skill: "all",
    agent: "all",
    status: "all",
    search: "",
    sortKey: "ts",
    sortDir: "desc"
  };

  function byId(id) { return document.getElementById(id); }

  function escapeHtml(value) {
    return String(value).replace(/[&<>"']/g, function (ch) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[ch];
    });
  }

  function formatPercent(rate) { return rate.toFixed(1).replace(".", ",") + " %"; }

  function displayTs(iso) {
    if (!iso) return "—";
    var date = new Date(iso);
    if (Number.isNaN(date.getTime())) return iso;
    return date.toISOString().slice(0, 19).replace("T", " ") + " UTC";
  }

  function unique(values) {
    var seen = Object.create(null);
    var out = [];
    values.forEach(function (value) {
      if (!seen[value]) { seen[value] = true; out.push(value); }
    });
    return out.sort(function (a, b) { return a.localeCompare(b); });
  }

  function fillSelect(select, values) {
    if (!select) return;
    values.forEach(function (value) {
      var option = document.createElement("option");
      option.value = value;
      option.textContent = value;
      select.appendChild(option);
    });
  }

  fillSelect(byId("filter-skill"), unique(events.map(function (e) { return e.skill; })));
  fillSelect(byId("filter-agent"), unique(events.map(function (e) { return e.agent || "—"; })));

  function filtered() {
    var cutoff = null;
    if (state.period === "7d") cutoff = reference - 7 * 86400000;
    if (state.period === "30d") cutoff = reference - 30 * 86400000;
    var term = state.search.trim().toLowerCase();
    return events.filter(function (e) {
      if (state.skill !== "all" && e.skill !== state.skill) return false;
      if (state.agent !== "all" && (e.agent || "—") !== state.agent) return false;
      if (state.status !== "all" && e.status !== state.status) return false;
      if (cutoff !== null) {
        var t = Date.parse(e.ts);
        if (!Number.isFinite(t) || t < cutoff) return false;
      }
      if (term) {
        var haystack = [e.skill, e.agent || "—", e.sessionID || "—", e.directory || "—", e.status]
          .join(" ").toLowerCase();
        if (haystack.indexOf(term) === -1) return false;
      }
      return true;
    });
  }

  function sorted(list) {
    var dir = state.sortDir === "asc" ? 1 : -1;
    return list.slice().sort(function (a, b) {
      var va, vb;
      if (state.sortKey === "ts") {
        va = Date.parse(a.ts) || 0;
        vb = Date.parse(b.ts) || 0;
      } else {
        va = String(a[state.sortKey] === null || a[state.sortKey] === undefined ? "—" : a[state.sortKey]);
        vb = String(b[state.sortKey] === null || b[state.sortKey] === undefined ? "—" : b[state.sortKey]);
      }
      if (va < vb) return -1 * dir;
      if (va > vb) return 1 * dir;
      return ((Date.parse(a.ts) || 0) - (Date.parse(b.ts) || 0)) * dir;
    });
  }

  function updateSummary(list) {
    var errors = list.filter(function (e) { return e.status === "error"; }).length;
    var rate = list.length ? (errors / list.length) * 100 : 0;
    var stats = {
      total: list.length,
      skills: unique(list.map(function (e) { return e.skill; })).length,
      sessions: unique(list.map(function (e) { return e.sessionID; }).filter(Boolean)).length,
      agents: unique(list.map(function (e) { return e.agent; }).filter(Boolean)).length,
      "error-rate": formatPercent(rate),
      "error-count": errors + " de " + list.length + " usos"
    };
    Object.keys(stats).forEach(function (key) {
      var node = document.querySelector('[data-stat="' + key + '"]');
      if (node) node.textContent = stats[key];
    });
  }

  function svgNode(tag, attrs, text) {
    var node = document.createElementNS(SVG_NS, tag);
    Object.keys(attrs || {}).forEach(function (key) { node.setAttribute(key, String(attrs[key])); });
    if (text !== undefined && text !== null) node.textContent = String(text);
    return node;
  }

  function truncate(text, max) { return text.length > max ? text.slice(0, max - 1) + "…" : text; }

  function countItems(list, keyFn) {
    var map = new Map();
    list.forEach(function (e) {
      var key = keyFn(e) || "—";
      map.set(key, (map.get(key) || 0) + 1);
    });
    return Array.from(map.entries()).map(function (pair) { return { label: pair[0], value: pair[1] }; })
      .sort(function (a, b) { return b.value - a.value || a.label.localeCompare(b.label); });
  }

  function topItems(items, limit) {
    if (items.length <= limit) return items;
    var head = items.slice(0, limit);
    var rest = items.slice(limit).reduce(function (sum, item) { return sum + item.value; }, 0);
    head.push({ label: "Otros (" + (items.length - limit) + ")", value: rest });
    return head;
  }

  function drawBars(container, items, label) {
    if (!container) return;
    container.replaceChildren();
    if (!items.length) { container.textContent = "Sin datos en este filtro."; return; }
    var rowH = 30, pad = 8, labelW = 150, valueW = 40, width = 440;
    var height = pad * 2 + items.length * rowH;
    var max = Math.max.apply(null, items.map(function (i) { return i.value; }));
    var barMax = width - labelW - valueW - pad;
    var svg = svgNode("svg", {
      viewBox: "0 0 " + width + " " + height,
      role: "img",
      "aria-label": label,
      preserveAspectRatio: "xMinYMin meet"
    });
    items.forEach(function (item, index) {
      var y = pad + index * rowH;
      var barW = Math.max(2, (item.value / max) * barMax);
      svg.appendChild(svgNode("text", { x: 0, y: y + 18, "class": "chart-label" }, truncate(item.label, 18)));
      var rect = svgNode("rect", { x: labelW, y: y + 4, width: barW, height: rowH - 10, rx: 4, "class": "chart-bar" });
      rect.appendChild(svgNode("title", {}, item.label + ": " + item.value));
      svg.appendChild(rect);
      svg.appendChild(svgNode("text", { x: labelW + barW + 6, y: y + 18, "class": "chart-value" }, item.value));
    });
    container.appendChild(svg);
  }

  function groupDays(list) {
    var map = new Map();
    list.forEach(function (e) {
      var day = typeof e.ts === "string" ? e.ts.slice(0, 10) : "";
      if (!/^\d{4}-\d{2}-\d{2}$/.test(day)) return;
      map.set(day, (map.get(day) || 0) + 1);
    });
    return Array.from(map.entries())
      .sort(function (a, b) { return a[0].localeCompare(b[0]); })
      .map(function (pair) { return { label: pair[0], value: pair[1] }; });
  }

  function drawDays(container, days) {
    if (!container) return;
    container.replaceChildren();
    if (!days.length) { container.textContent = "Sin datos en este filtro."; return; }
    var width = 440, height = 230, margin = { top: 28, right: 10, bottom: 42, left: 10 };
    var plotW = width - margin.left - margin.right;
    var plotH = height - margin.top - margin.bottom;
    var max = Math.max.apply(null, days.map(function (d) { return d.value; }));
    var slot = plotW / days.length;
    var barW = Math.max(4, Math.min(48, slot * 0.62));
    var svg = svgNode("svg", {
      viewBox: "0 0 " + width + " " + height,
      role: "img",
      "aria-label": "Usos por día",
      preserveAspectRatio: "xMinYMin meet"
    });
    svg.appendChild(svgNode("line", {
      x1: margin.left, y1: margin.top + plotH, x2: width - margin.right, y2: margin.top + plotH,
      "class": "chart-axis"
    }));
    var step = Math.max(1, Math.ceil(days.length / 12));
    days.forEach(function (day, index) {
      var h = Math.max(2, (day.value / max) * plotH);
      var x = margin.left + index * slot + (slot - barW) / 2;
      var y = margin.top + plotH - h;
      var rect = svgNode("rect", { x: x, y: y, width: barW, height: h, rx: 3, "class": "chart-bar" });
      rect.appendChild(svgNode("title", {}, day.label + ": " + day.value));
      svg.appendChild(rect);
      if (days.length <= 24) {
        svg.appendChild(svgNode("text", {
          x: x + barW / 2, y: y - 5, "text-anchor": "middle", "class": "chart-value"
        }, day.value));
      }
      if (index % step === 0 || index === days.length - 1) {
        svg.appendChild(svgNode("text", {
          x: x + barW / 2, y: margin.top + plotH + 18, "text-anchor": "middle", "class": "chart-label"
        }, day.label.slice(5)));
      }
    });
    container.appendChild(svg);
  }

  function renderTable(list) {
    var body = byId("events-body");
    if (!body) return;
    body.innerHTML = list.map(function (e) {
      var error = e.status === "error";
      var pill = error ? "pill pill-error" : "pill pill-ok";
      var label = error ? "Error" : "Completado";
      return "<tr>" +
        '<td class="col-ts">' + escapeHtml(displayTs(e.ts)) + "</td>" +
        "<td><code>" + escapeHtml(e.skill) + "</code></td>" +
        "<td>" + escapeHtml(e.agent || "—") + "</td>" +
        '<td><code class="mono-muted">' + escapeHtml(e.sessionID || "—") + "</code></td>" +
        "<td>" + escapeHtml(e.directory || "—") + "</td>" +
        '<td><span class="' + pill + '">' + label + "</span></td>" +
        "</tr>";
    }).join("");
  }

  function updateSortIndicators() {
    document.querySelectorAll(".sort").forEach(function (button) {
      var key = button.getAttribute("data-sort");
      var active = key === state.sortKey;
      if (active) button.setAttribute("data-dir", state.sortDir);
      else button.removeAttribute("data-dir");
      var th = button.closest("th");
      if (th) th.setAttribute("aria-sort", active ? (state.sortDir === "asc" ? "ascending" : "descending") : "none");
    });
  }

  function renderAll() {
    var list = filtered();
    updateSummary(list);
    drawDays(byId("chart-days"), groupDays(list));
    drawBars(byId("chart-skills"), topItems(countItems(list, function (e) { return e.skill; }), 15), "Skills más usadas");
    drawBars(byId("chart-agents"), topItems(countItems(list, function (e) { return e.agent; }), 15), "Usos por agente");
    renderTable(sorted(list));
    updateSortIndicators();
    var count = byId("filter-count");
    if (count) count.textContent = "Mostrando " + list.length + " de " + events.length + " usos";
    var tablePanel = byId("table-panel");
    if (tablePanel) tablePanel.hidden = events.length === 0;
    var noResults = byId("no-results");
    if (noResults) noResults.hidden = !(events.length > 0 && list.length === 0);
    var empty = byId("empty-state");
    if (empty) empty.hidden = events.length > 0;
  }

  function bind(id, eventName, handler) {
    var node = byId(id);
    if (node) node.addEventListener(eventName, handler);
  }

  bind("filter-period", "change", function (e) { state.period = e.target.value; renderAll(); });
  bind("filter-skill", "change", function (e) { state.skill = e.target.value; renderAll(); });
  bind("filter-agent", "change", function (e) { state.agent = e.target.value; renderAll(); });
  bind("filter-status", "change", function (e) { state.status = e.target.value; renderAll(); });
  bind("filter-search", "input", function (e) { state.search = e.target.value; renderAll(); });
  bind("reset-filters", "click", function () {
    state.period = "all";
    state.skill = "all";
    state.agent = "all";
    state.status = "all";
    state.search = "";
    state.sortKey = "ts";
    state.sortDir = "desc";
    ["filter-period", "filter-skill", "filter-agent", "filter-status"].forEach(function (id) {
      var node = byId(id);
      if (node) node.value = "all";
    });
    var search = byId("filter-search");
    if (search) search.value = "";
    renderAll();
  });
  document.querySelectorAll(".sort").forEach(function (button) {
    button.addEventListener("click", function () {
      var key = button.getAttribute("data-sort");
      if (state.sortKey === key) state.sortDir = state.sortDir === "asc" ? "desc" : "asc";
      else { state.sortKey = key; state.sortDir = key === "ts" ? "desc" : "asc"; }
      renderAll();
    });
  });

  var themeButton = byId("theme-toggle");
  function syncThemeButton() {
    if (!themeButton) return;
    var dark = document.documentElement.getAttribute("data-theme") === "dark";
    themeButton.textContent = dark ? "Tema claro" : "Tema oscuro";
    themeButton.setAttribute("aria-pressed", String(dark));
  }
  if (themeButton) {
    themeButton.addEventListener("click", function () {
      var next = document.documentElement.getAttribute("data-theme") === "dark" ? "light" : "dark";
      document.documentElement.setAttribute("data-theme", next);
      try { localStorage.setItem("opencode-skill-log:theme", next); } catch (e) {}
      syncThemeButton();
    });
    syncThemeButton();
  }

  renderAll();
})();
"""

HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="es" data-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>@@TITLE@@</title>
<link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='8' fill='%230f766e'/%3E%3Cpath d='M8 10h16M8 16h10M8 22h13' fill='none' stroke='%23ffffff' stroke-width='2.4' stroke-linecap='round'/%3E%3C/svg%3E">
<script>
(function () {
  try {
    var saved = localStorage.getItem("opencode-skill-log:theme");
    var dark = window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches;
    document.documentElement.setAttribute("data-theme", saved || (dark ? "dark" : "light"));
  } catch (e) {}
})();
</script>
<style>@@STYLES@@</style>
</head>
<body data-generated-at="@@GENERATED_AT@@">
<header class="topbar">
  <div class="brand"><span class="brand-mark" aria-hidden="true">SL</span><span>Uso de skills en OpenCode</span></div>
  <button type="button" id="theme-toggle" class="button" aria-pressed="false">Tema oscuro</button>
</header>
<main>
  <section class="hero">
    <h1>@@TITLE@@</h1>
    <p class="meta">@@META@@</p>
  </section>
  @@NOTICES@@
  <section class="cards" aria-label="Resumen">
    @@CARDS@@
  </section>
  <section class="filters" aria-label="Filtros">
    <div class="field"><label for="filter-period">Periodo</label>
      <select id="filter-period">
        <option value="all">Todo</option>
        <option value="7d">Últimos 7 días</option>
        <option value="30d">Últimos 30 días</option>
      </select>
    </div>
    <div class="field"><label for="filter-skill">Skill</label><select id="filter-skill"><option value="all">Todas</option></select></div>
    <div class="field"><label for="filter-agent">Agente</label><select id="filter-agent"><option value="all">Todos</option></select></div>
    <div class="field"><label for="filter-status">Estado</label>
      <select id="filter-status">
        <option value="all">Todos</option>
        <option value="completed">Completado</option>
        <option value="error">Error</option>
      </select>
    </div>
    <div class="field field-search"><label for="filter-search">Buscar</label><input id="filter-search" type="search" placeholder="skill, agente, sesión, proyecto"></div>
    <div class="filters-foot">
      <button type="button" id="reset-filters" class="button">Limpiar filtros</button>
      <span id="filter-count" class="filter-count" role="status">Mostrando @@TOTAL@@ de @@TOTAL@@ usos</span>
    </div>
  </section>
  <div id="empty-state" class="empty"@@EMPTY_HIDDEN@@>@@EMPTY_MESSAGE@@</div>
  <section class="charts" aria-label="Gráficos">
    <figure class="panel"><figcaption>Usos por día</figcaption><div id="chart-days" class="chart"></div></figure>
    <figure class="panel"><figcaption>Skills más usadas</figcaption><div id="chart-skills" class="chart"></div></figure>
    <figure class="panel"><figcaption>Usos por agente</figcaption><div id="chart-agents" class="chart"></div></figure>
  </section>
  <section class="panel table-panel" id="table-panel"@@TABLE_HIDDEN@@>
    <h2>Eventos</h2>
    <div class="table-wrap">
      <table id="events-table">
        <thead>
          <tr>
            <th scope="col"><button type="button" class="sort" data-sort="ts">Fecha</button></th>
            <th scope="col"><button type="button" class="sort" data-sort="skill">Skill</button></th>
            <th scope="col"><button type="button" class="sort" data-sort="agent">Agente</button></th>
            <th scope="col"><button type="button" class="sort" data-sort="sessionID">Sesión</button></th>
            <th scope="col"><button type="button" class="sort" data-sort="directory">Proyecto</button></th>
            <th scope="col"><button type="button" class="sort" data-sort="status">Estado</button></th>
          </tr>
        </thead>
        <tbody id="events-body">
@@ROWS@@
        </tbody>
      </table>
    </div>
    <p id="no-results" class="empty" hidden>Ningún uso coincide con los filtros.</p>
  </section>
</main>
<script id="skill-usage-data" type="application/json">@@DATA_JSON@@</script>
<script>@@SCRIPT@@</script>
</body>
</html>
"""


if __name__ == "__main__":
    sys.exit(main())
