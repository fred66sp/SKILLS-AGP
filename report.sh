#!/usr/bin/env bash
#
# Genera el informe estático del uso de skills de OpenCode y lo abre en el navegador.
#
#   ./report.sh [opciones de report.py]
#
# Sin opciones, lee ~/.local/share/opencode/skill-usage.jsonl, escribe
# reports/skill-usage/report.html con la copia del registro en
# reports/skill-usage/skill-usage.jsonl y abre el HTML.
# Las opciones (--input, --output, --log-copy, --title) se pasan tal cual a
# plugins/opencode-skill-log/report.py.
set -euo pipefail

root="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$root"

generator="$root/plugins/opencode-skill-log/report.py"

output="$(python3 "$generator" "$@")"

# --help termina sin generar informe: se muestra su salida y no se abre nada.
if [[ ! -f "$output" ]]; then
	printf '%s\n' "$output"
	exit 0
fi

output_abs="$(cd "$(dirname "$output")" && pwd)/$(basename "$output")"
printf 'Informe: %s\n' "$output_abs"

open_browser() {
	local target="$1"
	if command -v xdg-open >/dev/null 2>&1 && timeout 10 xdg-open "$target" >/dev/null 2>&1; then
		return 0
	fi
	if command -v wslview >/dev/null 2>&1 && wslview "$target" >/dev/null 2>&1; then
		return 0
	fi
	if command -v open >/dev/null 2>&1 && open "$target" >/dev/null 2>&1; then
		return 0
	fi
	if command -v cmd.exe >/dev/null 2>&1 && cmd.exe /c start "" "$target" >/dev/null 2>&1; then
		return 0
	fi
	printf 'No se pudo abrir el navegador; abre %s manualmente.\n' "$target" >&2
}

open_browser "$output_abs"
