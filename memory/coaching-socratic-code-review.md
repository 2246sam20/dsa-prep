---
name: coaching-socratic-code-review
description: During code review (Step 5), ask Sam for complexity/constraints/edge-cases instead of stating them
metadata:
  type: feedback
---

**Timing matters (Sam's explicit ask):** he wants to run his approach + code uninterrupted
FIRST to show his raw problem-solving. The constraints/edge-cases probing happens as an
**end-of-session debrief AFTER the problem is solved** — NOT inline during the code review.
Complexity can be asked at code-review time; constraints + edge cases wait for the debrief.

Rules:
1. **Complexity (at code-review time):** ask him what time & space complexity is, and why —
   let him derive it. Don't state it.
2. **Constraints (end-of-session debrief):** ask what constraints/clarifying questions he'd
   ask an interviewer (input size; value ranges min/max; negatives allowed?; duplicates;
   k vs n relationship, k==0, k==n). If he missed asking any during the solve, probe him on
   them AFTER the session as "here's what you'd want to ask an interviewer."
3. **Edge cases (end-of-session debrief):** ask him to name the edge cases and how his code
   handles each. Probe if he misses obvious ones (empty input, single element, all same
   value, min/max constraint boundaries, k==n).

Only confirm/correct after he answers each — don't answer for him.

**Why:** He wants this to become interview muscle memory — being probed on complexity/constraints/
edge cases (not told) is the actual skill he's rehearsing, so this isn't a one-off for this
problem, it's how Step 5 should run going forward.

**How to apply:** Applies to every Step 5 code review from here on, not just when he explicitly
asks. Consistent with the pull-only spirit of [[coaching-hint-discipline]] — don't volunteer
answers he should produce himself. Complements the existing Step 5 checklist in CLAUDE.md
("Dry run the code... remind me what are the TRICKY parts") — this adds complexity/constraints/
edge-cases as further self-derived steps rather than coach-stated ones.
