---
name: interview-mode-roadmap
description: /interview mode is built; company-specific sub-mode is designed but not yet built
metadata: 
  node_type: memory
  type: project
  originSessionId: 46e41357-f2df-4660-991b-937878d7a182
  modified: 2026-07-25T15:00:16.113Z
---

Coaching-mode work as of 2026-07-25:

- **`/interview` — BUILT** (`.claude/commands/interview.md`, commit agent-v7). Timed cold-interview drill: random problem (any pattern, hidden), states a time budget up front, interviewer persona with extra-scarce hints, message-triggered elapsed check-ins. Closes with MAANG + Communication + Time-management scores. **No persistence** — no card/SRS/TIME-LOG/sheet writes.
- **Company-specific sub-mode — PLANNED, NOT built.** Decided design: implement as curated **company sheets** in `notes/sheets/` (e.g. `amazon.md`, `google.md`) read by the existing picker — a thin `company:` router on `/interview`. Deliberately **NOT** generated from model memory: "most-asked recent questions per company" is time-sensitive ranked data I would fabricate. Seeding approach still open (curated-with-verify-caveat vs Sam supplies lists vs runtime web-search refresh).

**How to apply:** If Sam asks to build company mode, follow the sheet-based design above and confirm the seeding source first. Known limitation to always state honestly: no live clock / can't self-interrupt, so in-session "pressure" is simulated via message-triggered check-ins.
