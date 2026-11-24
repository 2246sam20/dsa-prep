Progress snapshot as of 2026-11-19. Source of truth for stages/dates is `notes/REVIEW.md` — this is orientation, not a mirror.

- **Solved: 44 cards** (2026-07-25 → 2026-11-19), 16 root pattern tags. Active sheet `hellointerview` (38/77 rows `[x]`), language C++.
  Root-tag counts: dp-2d 7 · two-pointer 5 · sliding-window 4 · intervals 4 · tree-dfs 4 · binary-search 3 · backtracking 3 ·
  dijkstra 3 · monotonic-stack 2 · bfs 2 · dp-1d 2 · heap, graph-dfs, graph-bfs, linked-list, greedy 1 each.
- **Stage mix:** S1×2 · S2×6 · S3×14 · S4×14 · S5×8. Last ratings: 35 Strong · 5 Okay · 4 never reviewed.
  Okay cards: Max Sum Distinct (S4), Course Schedule (S3), Unique Paths (S3), Cheapest Flights (S2), Word Break (S2).
  No card sits on a Weak/Blank rating. Never reviewed: Count Subsets with Sum K, Employee Free Time, Trapping Rain Water,
  Largest Rectangle in Histogram.
- **Review sessions since the 2-month gap (returned 2026-10-12):** Oct 30–Nov 3, Nov 10–11, Nov 13, Nov 15, Nov 19. Nov 19 ran
  5 cold reviews: Max Profit in Job Scheduling (→S2, Strong), Non-Overlapping Intervals (→S2), Cheapest Flights (Okay, stays S2),
  Generate Parentheses (→S3), Word Search (→S3, Strong — was Okay on 2026-11-04).
- **Review queue as of 2026-11-19:** 14 cards due or overdue (oldest Maximal Square, LIS, Split Array — 2026-11-11, 8 days late).
  That is above the 10-card threshold, so `/start` should route to `/review-dsa` (review-only day) unless Sam says "new anyway".
  New-problem pace keeps outrunning reviews.
- **Newest work (Nov 12–19):** Non-Overlapping Intervals (38 min ⚠️, 3/5), Employee Free Time (Hard, 20 min ✅), Trapping Rain Water
  (Hard, 50 min focus ⚠️, 3/5, two hints to reach the smaller-side insight; started from a nearest-vs-tallest NGE/PGE model),
  Largest Rectangle in Histogram (Hard, 55 min ⚠️, 3/5).
- **3-Problem Rule gaps:** greedy 1/3 (Gas Station open; defer a greedy cheatsheet section until solved), monotonic-stack 2/3
  (Car Fleet open). 13 open drills in `notes/GAP-DRILLS.md` (oldest 2026-07-25 Two Sum II); `/start` Check 2 serves them.
- **Cheatsheets** cover G1–G8. Recent syncs: intervals greedy sort-by-end (Nov 12). Pending decisions as of Nov 19: whether to add
  the running-max two-pointer variant (Trapping Rain Water) and the prev/next-smaller-boundaries variant (Largest Rectangle)
  to G1/G2. No standalone greedy section yet.
- **Config note:** Recognition Check was stripped from `/review-dsa` and the SRS REFERENCE.md on 2026-11-13 (reviews are
  rating-only again); `/classify` is the home for pattern-recognition practice. Don't re-add it to reviews unprompted.

**Skill signal — core insight is a strength on first-principles problems.** Sam reaches the key reduction himself on 3-Sum,
Max Points Cards, early intervals problems (zero hints), Path With Minimum Effort, Employee Free Time. Counter-signal: the two
Hards of Nov 19 each needed hints or ran 5–10 min over target — monotonic-stack/two-pointer "which side is the bound" reasoning is
less automatic than the interval/graph work. Coach hand-holding stays minimal — see [[honest-evaluation-preference]] and the
Hint Discipline block in CLAUDE.md.

**Dominant weak spot — complexity articulation, not the insight (7+ data points, but improving as of Nov 19):**
- Max Points Blitz 2026-10-12: space O(1) → Okay.
- Word Search review 2026-11-04: said O(N·M·4·L); correct O(N·M·3^L) → Okay. Re-review 2026-11-19: analysis validated → Strong.
- Cheapest Flights review: complexity differed from stored note (O(k·E)) → Okay (Okay again 2026-11-19: forgot stop-ordered BFS
  is required; plain Dijkstra gives wrong answers).
- Word Break 2026-11-02: first answer needed correcting to O(n³).
- Path With Min Effort 2026-11-04: derived O(nm log nm) himself — an improvement.
- Max Profit in Job Scheduling: Okay on 2026-11-11 (O(n²) memo), Strong on 2026-11-19 after deriving the bottom-up elimination.
- Generate Parentheses 2026-11-19: needed several refinement rounds to reach the tight O(4ⁿ/√n) bound and O(n) stack space
  (recursion depth × per-frame cost, with the string passed by reference) — still rated Strong.
Older mechanical slips: Container width formula (`right-left` vs `+1`; now S5); Max Sum Distinct used a `set` where a frequency map
is needed. Complexity is asked per [[coaching-socratic-code-review]]; edge-case drilling lives in `/interview` only.
Recursion/branching costs (backtracking, DFS with re-pushes) are where he misses most — keep probing at review time.

**Time discipline — slipping on Mediums, mixed on Hards (as of 2026-11-19):** Mediums Nov 8–12 ran 33, 36, 38 min (target 30), each
longer than the last; before that Nov 2–7 was on target. No Medium solved since. Hards: Split Array 19 ✅, Employee Free Time 20 ✅,
Trapping Rain Water 50 ⚠️, Largest Rectangle 55 ⚠️ (target 45). DP and Dijkstra variants are where time slipped earlier. Idle
wall-clock is excluded when Sam reports focus time (e.g. 166 min wall → 15 min focus).

See [[review-scoring-weights]] for how these misses are weighted at review time, and
[[coaching-socratic-code-review]] for the ask-don't-tell complexity flow.
