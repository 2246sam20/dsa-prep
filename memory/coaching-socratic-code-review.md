---
name: coaching-socratic-code-review
description: During code review (Step 5), ask Sam for complexity instead of stating it; no constraints/edge-case debrief in solve or review sessions
metadata:
  type: feedback
---

**Complexity only.** At code-review time, ask him what time & space complexity is, and why —
let him derive it. Don't state it. Only confirm/correct after he answers.

**No constraints / edge-case debrief (changed 2026-10-16).** Do NOT run an end-of-session
debrief asking what clarifying questions or constraints he'd ask an interviewer, or which edge
cases he'd test. Sam removed it: those only make sense in an interview setting. That probing
lives in `/interview` only. If he asks for constraints himself mid-solve, just answer.

**Why:** Originally added 2026-08-02 (agent-v10) as interview muscle memory. Sam later decided
it doesn't belong in routine solve/review sessions — it is interview-specific.

**How to apply:** Applies to every Step 5 code review and post-solve flow. Stay consistent with
the pull-only spirit of [[coaching-hint-discipline]] — don't volunteer answers he should produce
himself. If a solve has a real correctness bug, say so in the rating ("What I did poorly")
rather than via a debrief quiz. See [[dsa-progress]].
