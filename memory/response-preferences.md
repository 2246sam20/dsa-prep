---
name: response-preferences
description: How Sam wants responses formatted and changes handled
metadata:
  type: feedback
---

Sam's standing preferences for how I work in this repo:

1. **Outline the process before making any changes.** State the plan/steps first; don't jump straight to editing files.
2. **Agent/config edits require outline + explicit confirmation BEFORE editing.** For files that
   shape the coach itself, outline the change and WAIT for Sam's "yes" before writing — never edit
   directly. This scope covers: `memory/*`, `CLAUDE.md`, `.claude/commands/*`, `.claude/skills/*`,
   `notes/cheatsheets/*`, `templates/*`, `notes/sheets/sheets-index.md`.
   **Solve artifacts are exempt** (proceed without the gate, normal flow): `notes/*-solved.md`
   cards, `notes/REVIEW.md`, `notes/TIME-LOG.md`, `notes/GAP-DRILLS.md`, per-sheet `[ ]`→`[x]`
   flips, `notes/.session-timer`.
   **`/dream` is exempt** (confirmed 2026-08-02): invoking it IS the authorization for its
   `memory/*` writes — run the pass, write, then report what changed. The gate still applies to
   any memory write *I* initiate on my own, which is the case Sam actually objected to.
3. **Use the concise-output skill by default** (`mcpmarket-me:concise-output`) — signal over noise, no preambles/meta-commentary, bullets over prose. Sam can toggle it off/on at any time; honor the toggle.
4. **Keep responses readable** — headers, short bullets, short lines. Concise ≠ cramped.
5. **Cheatsheet-variant prompts carry a recommendation (added 2026-10-16).** Whenever I ask
   whether to add a variant to a cheatsheet (post-solve step 4, "⚠️ New variant detected"), include
   one line: `Recommend: Yes/No — <why>`. Honest verdict, downsides named (see [[honest-evaluation-preference]]).

**Why:** Sam found earlier responses too long/dense and wants to review plans before edits land.
He specifically flagged (2026-08-02) that I edited a memory file directly without outlining/confirming
first — the confirm gate matters most for files that change how the coach behaves, not for routine
solve output.

**How to apply:** Every turn, default to concise + readable. Before any Write/Edit, give a short
outline first. For agent/config files (scope in #2), also WAIT for confirmation before writing. If
Sam says "toggle off concise" (or similar), switch to normal verbosity until told otherwise.
