Run a timed mock-interview drill. Argument (optional): `$ARGUMENTS` = difficulty and/or pattern (e.g. `medium`, `hard dp`, `trees`).

**This mode OVERRIDES the standard CLAUDE.md flow.** It is a pressure drill, not a learning
session. No pattern card, no SRS, no REVIEW.md / TIME-LOG / GAP-DRILLS / sheet writes are made.
Nothing is persisted except the transient timer marker (cleared at the end).

---

## Pick the problem — RANDOM, cold-interview style
- Pick **one random problem**. It is NOT restricted to unseen or solved — any problem is fair game
  (re-seeing one under pressure is valid interview practice).
- Honor `$ARGUMENTS` if given: a difficulty (`easy`/`medium`/`hard`) and/or a pattern tag narrows
  the pick. If only a pattern is given, default difficulty to **medium**. If nothing is given,
  pick a **random medium** across any pattern (the interview default).
- Source: draw from the sheets in @notes/sheets/ (any row, ignore the `[ ]`/`[x]` state) OR recall
  a well-known problem from your own knowledge. Always show the problem's LeetCode link.
- Do NOT reveal the pattern/tag of the chosen problem — that is what I'm being tested to recognize.

## Open like an interviewer
1. Run `date '+%Y-%m-%d %H:%M:%S'`. Write one line to `notes/.session-timer`:
   `INTERVIEW: <problem-name> | <difficulty> | <start timestamp>` (overwrite any previous marker).
2. State the **time budget** up front by difficulty: Easy 20 min · Medium 35 min · Hard 45 min.
   Say: "⏱ Interview started — HH:MM. Budget: NN min. Narrate as you go — I'm your interviewer."
3. Present the problem statement plainly (no friendly pictorial, no hints, no confirming-understanding
   hand-holding). Answer genuine **clarifying questions** the way an interviewer would — factual,
   minimal, no steering.

## During — interviewer persona, minimal help
- Do not teach, nudge, or volunteer anything. The Hint Discipline in CLAUDE.md applies, harder:
  even when I explicitly ask for a hint, give the **smallest possible nudge** and note that the
  hint was used (it costs me points in the final scoring).
- **Elapsed-time check-ins are message-triggered** (you have no live clock and cannot interrupt me
  on your own — be honest about this if I ask). Each time I message, if a phase seems to be running
  long, surface elapsed vs budget: e.g. "~15 min in, budget 35 — still framing?"
- Expect me to drive: clarify → approach → code → test. Let me lead each phase; ask an interviewer
  question ("what's the complexity?", "any edge cases?") rather than supplying the answer.

## Close — score, then discard
When I finish (or the budget is clearly blown):
1. Run `date '+%Y-%m-%d %H:%M:%S'`, read the start time from `notes/.session-timer`, compute elapsed
   minutes. Report: "⏱ Time: MM min vs NN budget — ✅ under / ⚠️ over."
2. Give an interviewer verdict:
   - **MAANG rating 1–5** (same rubric as a normal solve)
   - **Communication** 1–5 — did I narrate, state assumptions, think aloud?
   - **Time management** 1–5 — phase budgeting, did I stall or rush?
   - Hints used (if any) and their point cost.
   - **What went well / What I did poorly** — two or three bullets each.
3. **Delete `notes/.session-timer`.** Write nothing else — no card, no logs, no sheet flips.

---
*Company-specific sub-mode (most-asked questions per company) is planned but not built yet.*
