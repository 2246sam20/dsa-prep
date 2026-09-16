---
name: review-scoring-weights
description: In /review-dsa, weight approach/logic/complexity over syntax; discount an error only if corrected instantly
metadata:
  type: feedback
---

How to weight errors when rating Sam's work. **The standard differs by task type:**

- **First solve (CLAUDE.md Step 5)** — full rigor. Syntax counts; it's submitted code that must compile.
- **SRS review (`/review-dsa`)** — weight **approach, logic, data-structure choice, and time/space
  complexity** heavily; weight syntax low. Review mode tests whether the *pattern* survived in
  memory, not typing precision.

**The discount test (important refinement — not a blanket syntax pass):**
An error is discounted from the rating only if, when named directly, Sam's correction is
**instant and confident** — no hedging, no back-and-forth. If it takes more than one correction
round, it counts toward the rating regardless of whether it looks like a typo or a formula bug.

Rationale for the test: error *category* is an unreliable signal. `left = nums[i+1]` looks like
syntax but is really index-vs-value confusion; it earned the discount only because Sam fixed it
the instant it was named. Resolution speed measures whether the concept is solid; "is it syntax?"
does not.

**Why:** Review mode has a different job from producing compiling code, so a single standard
across both is wrong. This also matches how MAANG interviews actually grade — a self-caught
`=`/`==` rarely sinks a candidate; a wrong formula does. Sam raised the idea; the resolution-speed
test was the agreed refinement over a flat "syntax = low weight" rule, which risked training away
precision entirely.

**Evidence (2026-08-02 review session):**
- *3-Sum* — two slips (`left = nums[i+1]`, `curr = sum`), both corrected instantly → discounted → **Strong**
- *Container With Most Water* — width formula took two correction rounds → counted → **Okay**

**How to apply:** At `/review-dsa` rating time, ask "was this fixed on the first prompt?" before
asking "was this syntax?". Applies to Snippet and Full modes. Relates to
[[coaching-socratic-code-review]] (Sam derives complexity/edge cases himself),
[[coaching-hint-discipline]], and [[dsa-progress]].
