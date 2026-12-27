/**
 * opencode-skill-log — plugin de servidor de OpenCode (API V2).
 *
 * Registra en JSONL cada uso efectivo de la herramienta `skill`: fecha,
 * skill, sesión, agente, directorio y estado. No registra prompts ni
 * contenido de conversación.
 *
 * Un fallo al escribir el registro nunca interrumpe la sesión. El control de
 * permisos sigue siendo el nativo de OpenCode (`allow`/`ask`/`deny` sobre la
 * acción `skill`); una skill denegada no llega a ejecutarse y no deja línea.
 */

import { appendFileSync, mkdirSync } from "node:fs"
import { homedir } from "node:os"
import { dirname, join } from "node:path"

export const PLUGIN_ID = "opencode-skill-log"

/**
 * Ruta por defecto del registro: el directorio de datos de OpenCode.
 * @returns {string}
 */
export function defaultLogFile() {
  const dataHome = process.env.XDG_DATA_HOME || join(homedir(), ".local", "share")
  return join(dataHome, "opencode", "skill-usage.jsonl")
}

/**
 * Extrae el identificador de la skill del input de la herramienta `skill`.
 * @param {unknown} input
 * @returns {string | undefined}
 */
export function skillFromInput(input) {
  if (typeof input !== "object" || input === null) return undefined
  const id = /** @type {{ id?: unknown }} */ (input).id
  return typeof id === "string" && id.trim() !== "" ? id.trim() : undefined
}

/**
 * Construye la entrada que se escribe en el registro.
 * @param {Record<string, unknown>} event
 * @param {string | null} directory
 * @returns {Record<string, unknown> | undefined}
 */
export function createEntry(event, directory) {
  const skill = skillFromInput(event.input)
  if (!skill) return undefined
  return {
    ts: new Date().toISOString(),
    skill,
    sessionID: typeof event.sessionID === "string" ? event.sessionID : null,
    agent: typeof event.agent === "string" ? event.agent : null,
    directory: directory ?? null,
    status: event.status === "error" ? "error" : "completed",
  }
}

/**
 * Añade una línea al registro. Cualquier fallo de disco se ignora a propósito.
 * @param {string} logFile
 * @param {Record<string, unknown>} event
 * @param {string | null} directory
 * @returns {boolean} true si se escribió la línea
 */
export function recordSkillUsage(logFile, event, directory) {
  const entry = createEntry(event, directory)
  if (!entry) return false
  try {
    mkdirSync(dirname(logFile), { recursive: true })
    appendFileSync(logFile, JSON.stringify(entry) + "\n", "utf8")
    return true
  } catch {
    return false
  }
}

/**
 * Resuelve el fichero de registro a partir de las opciones del plugin.
 * @param {Record<string, unknown> | undefined} options
 * @returns {string}
 */
export function resolveLogFile(options) {
  const configured = options && options.logFile
  return typeof configured === "string" && configured.trim() !== "" ? configured : defaultLogFile()
}

/**
 * @typedef {Object} PluginContext
 * @property {Record<string, unknown>} [options]
 * @property {{ directory?: string }} [location]
 * @property {{ hook: (name: "execute.after", callback: (event: Record<string, unknown>) => void) => Promise<{ dispose: () => Promise<void> | void }> }} tool
 */

/**
 * Registro del plugin. `setup` recibe el contexto del servidor V2 y devuelve la
 * limpieza de los hooks.
 * @param {PluginContext} ctx
 * @returns {Promise<() => Promise<void>>}
 */
export async function setup(ctx) {
  const logFile = resolveLogFile(ctx.options)
  const directory = ctx.location && typeof ctx.location.directory === "string" ? ctx.location.directory : null

  const registration = await ctx.tool.hook("execute.after", (event) => {
    if (event.tool !== "skill") return
    recordSkillUsage(logFile, event, directory)
  })

  return async () => {
    await registration.dispose()
  }
}

export default { id: PLUGIN_ID, setup }
