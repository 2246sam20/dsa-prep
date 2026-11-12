## Post-Solve Checklist

Run this after the user solves a problem correctly (their own solution or after seeing yours).

### 0. Stop the timer
- Run `date '+%Y-%m-%d %H:%M:%S'` for the end time.
- Read the start time from `notes/.session-timer`; compute elapsed **minutes** (round).
- Target by difficulty: Easy ≤15 · Medium ≤30 · Hard ≤45. Mark ✅ under / ⚠️ over.
- Ask once: "⏱ Wall-clock: MM min. Use this, or give your actual focus time?" — if I give a number, use mine.
- Append a row to @notes/TIME-LOG.md:
  `| [date] | [Problem] | [Diff] | [target] | [actual] min | [✅/⚠️] |`
- Then delete/clear `notes/.session-timer`.
- If no marker exists (timer never started), skip timing and note "no timer" — don't block the solve.

### 1. Fill the card
- Fill out @templates/dsa-pattern-card.md with all sections complete
- **Problem Link is REQUIRED** — always include the actual URL, never leave blank
- Use YYYY-MM-DD format for ALL dates (Solved Date, Review Date)
- Fill the `Time Spent:` line from the Step 0 result.

### 2. Set SRS fields
Based on MAANG rating:
- 5/5 → Stage 3, Review Date = today + 7
- 4/5 → Stage 2, Review Date = today + 3
- ≤3/5 → Stage 1, Review Date = today + 1

Set: Last Rating = —, Review Count = 0, Graduated = No

### 3. Save
Save to @notes/[problem-name]-solved.md

### 4. Cheatsheet sync
Look up the card's Pattern Tag in @notes/cheatsheets/cheatsheet-index.md, open the mapped section:
1. If the exact sub-pattern variant **exists** → verify boilerplate matches card's Boilerplate Template exactly. If it differs, update cheatsheet to match — card is always source of truth.
2. If the sub-pattern variant **does not exist** → announce: "⚠️ New variant detected: [variant name] not found in [cheatsheet section]. Add it?" Wait for confirmation before writing.

### 5. Update REVIEW.md
Append a row to @notes/REVIEW.md:
| [file] | [Problem] | [Tag] | [Stage] | [Review Date] | — | 0 | No |

### 5b. Mark the sheet (problem bank sync)
If the solved problem exists in any sheet under @notes/sheets/, flip its `Done` cell from
`[ ]` to `[x]` in that sheet (match by problem name; check the active sheet first, then others).
This keeps the picker from ever re-serving it. If the problem isn't in any sheet (e.g. an
ad-hoc problem from a link I pasted), skip this step — no row to flip.

### 5c. Close a matching gap drill
If the solved problem appears in an `Open` row of @notes/GAP-DRILLS.md (match by problem name or link),
mark that row `Closed` — whichever session the row was added in. Then show the row's "what's different"
note as one line of contrast against the earlier problem. No matching row → skip.

### 6. Pattern Lock announcement
- Stage 1 or 2: "🏃 Sprint active — /review-dsa will run Sprint Mode for the next 2 reviews."
- Stage 3 (5/5 clean solve): "Pattern locked — sprint skipped. Next review in 7 days."

### 7. 3-Problem Rule
Count problems in @notes/REVIEW.md that share this pattern tag.
- Tag matching = **broad/prefix match** — count any row whose tag starts with the same root word (e.g. `two-pointer`, `sliding-window`, `bfs`, `dfs`, `binary-search`). Sub-variants like `two-pointer / in-place` and `two-pointer / move shorter` both count toward the same root.
- If < 3:
  1. Announce "Pattern has X/3 problems. Here's your next one:" and immediately give an unseen problem from same tag.
  2. **Also add it to @notes/GAP-DRILLS.md as Open** (safety net if session ends before it's solved):
     `| [tag] | Conceptual | Solve [Problem Name] ([LC link]) — [one line on what's different from today's problem] | Open | [today] |`
  3. If the user solves it in the same session → mark that GAP-DRILLS row Closed immediately after the card is saved.
     (Solved in a later session → step 5c closes it then; `/start` Check 2 is what serves it.)
- If ≥ 3: announce "Pattern solid at 3+ problems. Ready for a new pattern when you are."

Always announce this — never wait for the user to ask.
