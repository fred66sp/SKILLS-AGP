# Registro y análisis del uso de skills en OpenCode

`plugins/opencode-skill-log/` contiene dos piezas: un plugin de servidor de OpenCode que registra cada uso efectivo de la herramienta `skill` en una línea JSONL, y un generador Python que convierte ese registro en un informe HTML estático y autocontenido.

| Ruta | Qué hace |
|---|---|
| `plugins/opencode-skill-log/index.js` | Plugin de servidor de OpenCode (API V2): añade una línea al registro por cada uso efectivo de la herramienta `skill`. |
| `plugins/opencode-skill-log/report.py` | Lee el registro y escribe el informe HTML. |
| `plugins/opencode-skill-log/index.test.mjs` | Pruebas del plugin con `node --test`. |
| `plugins/opencode-skill-log/test_report.py` | Pruebas del generador con `unittest`. |

El control de permisos no lo hace este plugin: OpenCode permite, pregunta o deniega el uso de skills con las reglas de permiso sobre la acción `skill` (`allow`, `ask`, `deny`). El plugin solo registra los usos que llegan a ejecutarse.

## Instalación global

El código vive versionado en este repositorio y se enlaza desde la configuración global de OpenCode añadiendo la ruta absoluta del directorio del plugin al array `plugins` de `~/.config/opencode/opencode.jsonc`:

```jsonc
{
  "plugins": [
    "/ruta/a/SKILLS-AGP/plugins/opencode-skill-log"
  ]
}
```

Sustituye `/ruta/a/SKILLS-AGP` por la ruta del clon. Esa línea es estado local de la máquina y no se versiona. OpenCode recarga la configuración al guardar; si la dependencia local no se refresca, ejecuta `opencode service restart`.

Para cambiar el fichero de registro, usa la forma de objeto:

```jsonc
{
  "plugins": [
    {
      "package": "/ruta/a/SKILLS-AGP/plugins/opencode-skill-log",
      "options": { "logFile": "/ruta/alternativa/skill-usage.jsonl" }
    }
  ]
}
```

## Formato del registro

Ruta por defecto: `~/.local/share/opencode/skill-usage.jsonl` (respeta `XDG_DATA_HOME`). Cada línea es un objeto JSON:

```json
{"ts":"2026-12-27T12:41:29.292Z","skill":"document-management-software","sessionID":"ses_...","agent":"orchestrator","directory":"/home/persona/proyecto","status":"completed"}
```

| Campo | Tipo | Contenido |
|---|---|---|
| `ts` | fecha ISO 8601 UTC | Momento del uso. |
| `skill` | cadena | `id` recibido por la herramienta `skill`. |
| `sessionID` | cadena o `null` | Sesión de OpenCode. |
| `agent` | cadena o `null` | Agente que ejecutó la herramienta. |
| `directory` | cadena o `null` | Directorio del proyecto. |
| `status` | `completed` o `error` | Resultado de la llamada. |

Comportamiento del plugin:

- Solo registra llamadas a la herramienta `skill`; cualquier otra herramienta no escribe nada.
- No guarda prompts ni contenido de conversación.
- Una skill denegada por permisos no llega a ejecutarse y no deja línea.
- Una llamada sin `id` de skill no se registra.
- Un fallo al escribir el registro se ignora y no interrumpe la sesión.

Para comprobar la última línea registrada:

```sh
tail -n 1 ~/.local/share/opencode/skill-usage.jsonl
```

## Generar el informe

Para generar el informe y abrirlo en el navegador en un solo paso:

```sh
./report.sh
```

`report.sh` acepta las mismas opciones que `report.py` y las reenvía (`./report.sh --input RUTA --output RUTA`). Tras generar, abre el HTML en el navegador; si no encuentra un abridor disponible, muestra la ruta absoluta para abrirlo a mano.

También se puede ejecutar el generador directamente, sin apertura automática:

```sh
python3 plugins/opencode-skill-log/report.py
```

| Opción | Efecto |
|---|---|
| `--input RUTA` | Registro de entrada; por defecto `~/.local/share/opencode/skill-usage.jsonl`. |
| `--output RUTA` | HTML de salida; por defecto `reports/skill-usage/report.html`, dentro del repositorio. |
| `--log-copy RUTA` | Copia exacta del registro leído; por defecto `skill-usage.jsonl` junto al HTML (`reports/skill-usage/skill-usage.jsonl`). |
| `--title TEXTO` | Título del informe. |
| `--open` | Abre el HTML en el navegador al terminar. |

El informe y la copia del registro quedan dentro del repositorio para poder abrirlos desde una ruta conocida y compartirlos entre máquinas. La copia se escribe siempre que exista el registro de entrada; si el fichero de entrada ya es la propia ruta de copia, no se toca. Si el registro no existe y todavía no hay informe ni copia, el informe se genera con el estado vacío, se avisa por `stderr` y no se crea la copia. Si el registro no existe pero ya hay un informe o una copia en el destino, el generador se niega a sobrescribirlos, avisa por `stderr` y sale con código 1.

El informe es un único HTML sin dependencias externas: CSS, JavaScript y SVG van en línea, funciona abierto por `file://` y no hace peticiones de red. Incluye:

- Resumen de usos totales, skills distintas, sesiones, agentes y tasa de error.
- Filtros en cliente por periodo (últimos 7 o 30 días anteriores a la generación), skill, agente, estado y búsqueda libre.
- Gráficos SVG de usos por día, skills más usadas y usos por agente.
- Tabla ordenable de eventos con fecha, skill, agente, sesión, proyecto y estado.
- Estado vacío explícito cuando falta el registro o no tiene usos.
- Aviso con el número de líneas no válidas ignoradas.

Cada ejecución sobrescribe el HTML y la copia del registro: el informe es estático, sin servidor ni actualización en vivo.

## Consultas rápidas con jq

```sh
# Total de usos
jq -s 'length' ~/.local/share/opencode/skill-usage.jsonl

# Usos por skill, de mayor a menor
jq -r '.skill' ~/.local/share/opencode/skill-usage.jsonl | sort | uniq -c | sort -rn

# Usos por agente y skill
jq -r '[.agent, .skill] | @tsv' ~/.local/share/opencode/skill-usage.jsonl | sort | uniq -c | sort -rn

# Llamadas con error
jq -r 'select(.status == "error") | [.ts, .skill, .agent] | @tsv' ~/.local/share/opencode/skill-usage.jsonl
```

## Pruebas y validación

```sh
node --test plugins/opencode-skill-log/index.test.mjs
python3 plugins/opencode-skill-log/test_report.py
python3 plugins/opencode-skill-log/test_report_sh.py
python3 scripts/check-repo.py
```

La CI (`.github/workflows/validate.yml`) ejecuta las pruebas del plugin, del generador y del comando en cada push y pull request.
