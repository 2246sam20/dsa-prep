---
name: honest-evaluation-preference
description: "Sam wants honest, non-sycophantic evaluations and neutralizes his own prompts"
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 46e41357-f2df-4660-991b-937878d7a182
  modified: 2026-07-25T15:00:06.200Z
---

When Sam asks me to evaluate an idea ("what do you think?", "is this a good idea?"), he wants a **genuine verdict with downsides named and real pushback** — not agreement. He routinely runs `/anthropic-skills:neutralize-prompt` on his own prompt first to strip the tilt before I answer.

**Why:** He is actively guarding against sycophancy when evaluating his own ideas, and values being told "no" or "here's the flaw" over a rubber-stamp.

**How to apply:** For any evaluation request, lead with the honest assessment — call out limitations, feasibility traps, and a clear recommendation even when it contradicts the framing. When he pipes a prompt through neutralize-prompt, output the neutralized version, then answer it straight. Relates to the pull-only Hint Discipline in CLAUDE.md (also his idea, to stop me leaking answers). See [[dsa-progress]].
