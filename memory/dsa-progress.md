---
name: dsa-progress
description: "Snapshot of Sam's solving progress, trajectory, and demonstrated skill level"
metadata: 
  node_type: memory
  type: project
  originSessionId: 46e41357-f2df-4660-991b-937878d7a182
  modified: 2026-11-12T00:00:00.000Z
---

Progress snapshot as of 2026-11-12. Source of truth for stages/dates is `notes/REVIEW.md` — this is orientation, not a mirror.

- **Solved: 41 cards** (2026-07-25 → 2026-11-12), 16 root pattern tags. Active sheet `hellointerview` (34/77 rows `[x]`), language C++.
  Root-tag counts: dp-2d 7 · two-pointer 4 · tree-dfs 4 · sliding-window 4 · intervals 3 · binary-search 3 · backtracking 3 ·
  dijkstra 3 · bfs 2 · dp-1d 2 · monotonic-stack, heap, graph-dfs, graph-bfs, linked-list, greedy 1 each.
- **Stage mix:** S1×2 · S2×10 · S3×10 · S4×11 · S5×8. Last ratings: 30 Strong · 4 Okay · 7 never reviewed.
  Okay cards: Max Sum Distinct (S4), Course Schedule (S3), Word Break (S2), Max Profit in Job Scheduling (S1).
  No card currently sits on a Weak/Blank rating.
- **Return from 2-month gap (2026-10-12)** cleared the old 5-card review debt. Review sessions ran Oct 30–Nov 3 and again
  Nov 10–11 (Container → S5; Palindrome LL, Diameter, Graph Valid Tree, LC 3, Min Knight Moves → S4; Word Search,
  Cheapest Flights, Generate Parentheses → S2).
- **Review queue as of 2026-11-12:** 15 cards due or overdue (oldest: Search in Rotated Sorted Array and Unique Paths,
  2026-11-05). That is 3 full `/review-dsa` sessions (cap 5) — new-problem pace keeps outrunning reviews. 7 cards have
  never been reviewed: Path With Min Effort, Best Time to Buy/Sell, Subset Sum Equals Target, LCS, Longest Repeating
  Character Replacement (all due), Non-Overlapping Intervals (due 11-13), Count Subsets with Sum K (due 11-14).
- **Newest work (Nov 5–12):** Max Profit in Job Scheduling (27 min ✅), Subset Sum Equals Target (30 ✅), LCS (30 ✅),
  Longest Repeating Character Replacement (33 ⚠️), Count Subsets with Sum K (36 ⚠️), Non-Overlapping Intervals
  (38 ⚠️, rated 3/5). Sprint mode is active.
- **3-Problem Rule gaps:** greedy 1/3 (Gas Station is the open drill; defer a greedy cheatsheet section until it's solved).
  Intervals reached 3. 13 open drills in `notes/GAP-DRILLS.md` (oldest 2026-07-25 Two Sum II); nothing pulls them into `/start`.
- **Cheatsheets** cover G1–G8. Recent variant syncs: Word Break, greedy-pack binary search, hop-limited and bottleneck
  Dijkstra (Nov 2–4), intervals greedy sort-by-end (Nov 12). No standalone greedy section yet.

**Skill signal — core insight is a strength.** Sam reasons strongly and independently and reaches the key reduction
himself: 3-Sum, Max Points Cards (unpicked cards form one contiguous block), both early intervals problems (zero hints),
and Path With Minimum Effort (derived the complexity and the Dijkstra-variant categorization himself). Coach
hand-holding should stay minimal — see [[honest-evaluation-preference]] and the Hint Discipline block in CLAUDE.md.

**Dominant weak spot — complexity articulation, not the insight (now 6+ data points, the clearest pattern):**
- Max Points Blitz 2026-10-12: space complexity (O(1)) → Okay.
- Word Search review 2026-11-04: said O(N·M·4·L); correct is O(N·M·3^L) → Okay.
- Cheapest Flights review: articulated complexity differed from the stored note (O(k·E)) → Okay.
- Word Break 2026-11-02: first complexity answer needed correcting to O(n³) before the card was written.
- Path With Min Effort 2026-11-04: derived O(nm log nm) himself and tied it to E log V — an improvement; watch whether it holds.
- Max Profit in Job Scheduling review 2026-11-11: O(n²) memoization with known suboptimality → Okay, stays S1.
Other, older mechanical slips: Container width formula (`right-left` vs `+1`, two correction rounds; now S5 after 5
reviews); Max Sum Distinct spoken model used a `set` where a frequency map is needed.
Complexity is still asked per [[coaching-socratic-code-review]]; edge-case/constraint drilling lives in `/interview` only.
Recursion/branching costs (backtracking, DFS with re-pushes) are where he misses most — worth probing at review time.

**Medium time discipline — slipping (as of 2026-11-12):** the last three Mediums all ran over and each longer than the
last — 33, 36, 38 min (Longest Repeating Character Replacement, Count Subsets with Sum K, Non-Overlapping Intervals),
and the latest was rated 3/5. Before that Nov 2–7 was on target (Word Break 24, Job Scheduling 27, Subset Sum 30, LCS 30;
Path With Min Effort 33 ⚠️). Hards: Split Array 19 ✅. DP and Dijkstra variants are where time slipped earlier. Idle
wall-clock is excluded when Sam reports focus time (e.g. 166 min wall → 15 min focus).

See [[review-scoring-weights]] for how these misses are weighted at review time, and
[[coaching-socratic-code-review]] for the ask-don't-tell complexity flow.
