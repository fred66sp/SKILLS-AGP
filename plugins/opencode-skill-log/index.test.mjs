import assert from "node:assert/strict"
import { mkdtempSync, readFileSync, rmSync, writeFileSync } from "node:fs"
import { tmpdir } from "node:os"
import { join } from "node:path"
import { test } from "node:test"

import plugin, { PLUGIN_ID, createEntry, defaultLogFile, recordSkillUsage, resolveLogFile, skillFromInput } from "./index.js"

function makeContext(options = {}, directory = "/tmp/proyecto") {
  const hooks = {}
  const disposed = []
  return {
    hooks,
    disposed,
    options,
    location: { directory },
    tool: {
      async hook(name, callback) {
        hooks[name] = callback
        return { dispose: () => disposed.push(name) }
      },
    },
  }
}

async function withTempDir(fn) {
  const dir = mkdtempSync(join(tmpdir(), "opencode-skill-log-"))
  try {
    return await fn(dir)
  } finally {
    rmSync(dir, { recursive: true, force: true })
  }
}

test("el plugin declara su id y registra execute.after", async () => {
  assert.equal(plugin.id, PLUGIN_ID)
  assert.equal(typeof plugin.setup, "function")
  const ctx = makeContext()
  const cleanup = await plugin.setup(ctx)
  assert.equal(typeof ctx.hooks["execute.after"], "function")
  await cleanup()
  assert.deepEqual(ctx.disposed, ["execute.after"])
})

test("un uso completado de skill escribe exactamente una línea con los campos acordados", async () => {
  await withTempDir(async (dir) => {
    const logFile = join(dir, "usage.jsonl")
    const ctx = makeContext({ logFile }, "/home/persona/proyecto")
    await plugin.setup(ctx)

    ctx.hooks["execute.after"]({
      tool: "skill",
      input: { id: "opencode" },
      sessionID: "ses_abc",
      agent: "orchestrator",
      status: "completed",
    })

    const lines = readFileSync(logFile, "utf8").trim().split("\n")
    assert.equal(lines.length, 1)
    const entry = JSON.parse(lines[0])
    assert.equal(entry.skill, "opencode")
    assert.equal(entry.sessionID, "ses_abc")
    assert.equal(entry.agent, "orchestrator")
    assert.equal(entry.directory, "/home/persona/proyecto")
    assert.equal(entry.status, "completed")
    assert.equal(new Date(entry.ts).toISOString(), entry.ts)
  })
})

test("otra herramienta distinta de skill no escribe nada", async () => {
  await withTempDir(async (dir) => {
    const logFile = join(dir, "usage.jsonl")
    const ctx = makeContext({ logFile })
    await plugin.setup(ctx)

    ctx.hooks["execute.after"]({
      tool: "read",
      input: { path: "README.md" },
      sessionID: "ses_abc",
      agent: "orchestrator",
      status: "completed",
    })

    assert.throws(() => readFileSync(logFile, "utf8"))
  })
})

test("un skill fallido se registra con estado error", async () => {
  await withTempDir(async (dir) => {
    const logFile = join(dir, "usage.jsonl")
    const ctx = makeContext({ logFile })
    await plugin.setup(ctx)

    ctx.hooks["execute.after"]({
      tool: "skill",
      input: { id: "skill-inexistente" },
      sessionID: "ses_abc",
      agent: "general",
      status: "error",
    })

    const entry = JSON.parse(readFileSync(logFile, "utf8").trim())
    assert.equal(entry.skill, "skill-inexistente")
    assert.equal(entry.agent, "general")
    assert.equal(entry.status, "error")
  })
})

test("una llamada sin id de skill no escribe nada", async () => {
  await withTempDir(async (dir) => {
    const logFile = join(dir, "usage.jsonl")
    const ctx = makeContext({ logFile })
    await plugin.setup(ctx)

    ctx.hooks["execute.after"]({
      tool: "skill",
      input: { id: "   " },
      sessionID: "ses_abc",
      agent: "orchestrator",
      status: "completed",
    })

    assert.throws(() => readFileSync(logFile, "utf8"))
  })
})

test("un fallo de escritura no lanza y el hook sigue vivo", async () => {
  await withTempDir(async (dir) => {
    // Un fichero regular no puede usarse como directorio: mkdirSync falla.
    const blocker = join(dir, "bloqueo")
    writeFileSync(blocker, "x")
    const logFile = join(blocker, "usage.jsonl")
    const ctx = makeContext({ logFile })
    await plugin.setup(ctx)

    assert.doesNotThrow(() => {
      ctx.hooks["execute.after"]({
        tool: "skill",
        input: { id: "opencode" },
        sessionID: "ses_abc",
        agent: "orchestrator",
        status: "completed",
      })
    })
    assert.equal(
      recordSkillUsage(logFile, { input: { id: "opencode" }, status: "completed" }, null),
      false,
    )
  })
})

test("createEntry y skillFromInput normalizan el input", () => {
  assert.equal(skillFromInput({ id: "  opencode  " }), "opencode")
  assert.equal(skillFromInput({ id: "" }), undefined)
  assert.equal(skillFromInput(null), undefined)
  const entry = createEntry({ input: { id: "x" }, status: "error" }, null)
  assert.equal(entry.skill, "x")
  assert.equal(entry.directory, null)
  assert.equal(entry.sessionID, null)
  assert.equal(entry.agent, null)
  assert.equal(entry.status, "error")
})

test("resolveLogFile usa options.logFile y si no, la ruta por defecto", () => {
  assert.equal(resolveLogFile({ logFile: "/tmp/x.jsonl" }), "/tmp/x.jsonl")
  assert.equal(resolveLogFile({}), defaultLogFile())
  assert.ok(defaultLogFile().endsWith(join("opencode", "skill-usage.jsonl")))
})
