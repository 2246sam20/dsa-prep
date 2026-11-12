Run a complexity-articulation drill on solved cards. Argument (optional): `$ARGUMENTS` = a count and/or a pattern tag (e.g. `3`, `backtracking`, `5 dp`).

**This is a drill, not a review.** It never changes SRS fields (Stage, Review Date, Last Rating,
Review Count) in any card or in REVIEW.md, and it writes no TIME-LOG row. The only file it may
write is @notes/GAP-DRILLS.md.

---

## Pick the cards
Read @notes/REVIEW.md. Default count is 5; honor a count and/or pattern tag from `$ARGUMENTS`.
- **Exclude** any card whose Review Date is today, overdue, or within the next 2 days — showing its
  pseudocode would spoil the upcoming review.
- From what is left, prefer in this order:
  1. Cards with an Open `Complexity:` row in GAP-DRILLS.md (retest them first).
  2. Cards whose Last Rating is Okay.
  3. Recursion / branching patterns: `backtracking`, `tree-dfs`, `graph-dfs`, memoised `dp-*`,
     then `dijkstra`, `bfs`, `heap`.
  4. Anything else.
- Max 2 per root pattern tag. If fewer cards qualify than the count, run with what there is and say so.
Show the list (problem names only) and ask: "Ready? Starting with #1."

## Per card
1. Load @notes/[file]-solved.md. Show only the **problem name** and the **Pseudocode** section.
   Never show the Complexity section, Core Insight, or Mental Model before I answer.
2. Ask: "Time and space — give the total and the why behind each term."
3. Wait. Hints are pull-only (Hint Discipline in CLAUDE.md): say nothing unless I type `hint`,
   and then give one nudge about *which part of the pseudocode* to cost, never the answer.
   `skip` → mark Wrong, reveal, move on.
4. Compare my answer to the card's Time and Space tables, component by component:
   - ✅ **Correct** — both totals right and the reasoning matches.
   - 🟡 **Partial** — one total right, or totals right with a wrong or missing reason.
   - ❌ **Wrong** — time total wrong, or skipped.
5. Reveal the card's Complexity tables and output:
```
Complexity: [✅/🟡/❌]
Time:  said O(...) · card O(...)
Space: said O(...) · card O(...)
Missed term: [the exact component — e.g. "branching factor is 3 after the first step, not 4"]
```
6. If my answer and the card disagree and **mine looks right**, say so plainly, do not mark me
   wrong, and ask whether to correct the card. Never edit a card without that yes.
7. Wait for "move on" before the next card.

## Log misses
For every 🟡 or ❌, add a row to @notes/GAP-DRILLS.md (skip if an Open `Complexity:` row for that
problem already exists):
`| [tag] | Muscle | Complexity: re-derive [Problem] — missed [term] | Open | [today] |`
For every ✅ on a problem that has an Open `Complexity:` row, mark that row Closed.

## Summary
```
🧮 Complexity drill — [date]
✅ Correct: ...  🟡 Partial: ...  ❌ Wrong: ...
Weakest term type: [recursion depth / branching factor / heap ops / visited-set space / ...]
Drills opened: N · closed: N
```
No rating, no stage changes, no card edits. End there.
