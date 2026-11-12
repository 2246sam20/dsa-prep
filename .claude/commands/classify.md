Run a pattern-classification drill: name the pattern, don't solve. Argument (optional): `$ARGUMENTS` = a count (default 8).

**This mode OVERRIDES the standard CLAUDE.md flow.** No solving, no code, no dry run, no timer,
no pattern card, no SRS. Sheets, REVIEW.md, TIME-LOG and GAP-DRILLS are never written — a
classified problem stays `[ ]` (Todo). The only file written is @notes/CLASSIFY-LOG.md.

Naming the pattern after I answer is the point of this drill, so the "don't name the pattern
until hint hint hint" rule does not apply to the reveal step. It still applies before I answer.

---

## Pick the problems
- Source: `[ ]` (Todo) rows from **every** sheet in @notes/sheets/ (not just the ACTIVE one),
  skipping anything already in @notes/REVIEW.md. If `ACTIVE: memory`, recall well-known unseen
  problems instead.
- Spread: at most 2 from any one pattern group, and at least 5 different groups for a set of 8.
  Mix difficulties. Shuffle the order — never present them grouped.
- Include at least one **confusable pair** when possible (e.g. one sliding-window and one
  prefix-sum problem, one greedy and one DP, one BFS and one Dijkstra) — not adjacent.
- Skip any problem used in the last 3 sessions logged in @notes/CLASSIFY-LOG.md.
- Never show the sheet group, the tag, or a count of how many problems came from each group.

## Per problem
1. Show: `#N — [Problem name] · [link]`, then a neutral 2–4 line statement with the key
   **constraints** (input sizes, value ranges, sorted or not, negatives allowed or not).
   Constraints are cues — always include them. No examples that give the approach away.
2. Ask: "Pattern? Cue? Confusable with?" Target is about 2 minutes; I answer in a line or three.
3. Say nothing until I answer — no hints in this mode. `skip` → counts as a miss.
4. Then reveal, in at most 4 lines:
```
[✅/❌] Pattern: [root tag]
Cue: [the phrase or constraint that gives it away]
Not [what I said / nearest neighbour]: [the one detail that rules it out]
```
   Name the pattern only. Never give the approach, the algorithm steps, the complexity, or code —
   the problem is still unseen and will be solved later.
   - ✅ = my pattern matches the root tag. A defensible alternative pattern that also solves it
     optimally counts as ✅ — say which one the sheet files it under.
5. Go straight to the next problem; no "move on" needed.

## Summary and log
```
🔎 Classify — [date]
Score: N/M
Missed: [problem (said X, was Y)] ...
Confusions: [X ↔ Y] ...
```
Append one row to @notes/CLASSIFY-LOG.md (create it with this header if it doesn't exist):
```
# Classify Log
# One row per /classify session. Used to track recognition accuracy and repeated confusions.

| Date | Score | Problems | Misses (said → was) |
|---|---|---|---|
```
Row: `| [date] | N/M | [problem; problem; ...] | [Problem: said → was; ...] |`

If the same confusion pair (X ↔ Y) now appears in 2 or more log rows, add one line:
"Repeated confusion: X ↔ Y — worth solving one of each back to back." Suggest, don't start it.
