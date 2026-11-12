# DSA Pattern Card Template
# Location: templates/dsa-pattern-card.md
# Used by: CLAUDE.md (on solve) and .claude/skills/srs-revision-coach/SKILL.md (on review)
# Do NOT edit the SRS Tracking block structure — the skill reads these exact field names

---

# [Problem Name] — [Difficulty]
Problem Link: [navigable link]  <!-- REQUIRED — never leave blank -->
Solved Date: [YYYY-MM-DD]
Pattern Tag: [e.g. sliding-window / two-pointer / bfs / dp-1d / monotonic-stack]
Time Spent: [MM min — wall-clock approx · target NN min · ✅ under / ⚠️ over]

## SRS Tracking
- Stage: 1
- Review Date: [Solved Date + 1 day]
- Last Rating: —
- Review Count: 0
- Graduated: No
 
---

# Real World Analogy
- Any real world analogy which you used to explain the problem

## Recognition
- Recognition cue: the exact phrase or constraint in the problem statement that points to this pattern (quote it).
- Confusable with: the nearest wrong pattern, and the one detail in the problem that rules it out.

## Core Insight
One sentence — the "aha" that unlocks this problem.

## Approach
2-3 sentences max in plain English. No jargon.

## Mental Model

╔══════════════════════════════════════════╦══════════════════════════════════════════════════════╗
║ Decision                                 ║ Why                                                  ║
╠══════════════════════════════════════════╬══════════════════════════════════════════════════════╣
║ ...                                      ║ ...                                                  ║
╚══════════════════════════════════════════╩══════════════════════════════════════════════════════╝

## Pseudocode
```
step 1
step 2
  nested step
step 3
```

## Complexity

### Time: O(...)

╔═══════════════════════╦════════════════╦══════════════════════════════════════════════╗
║ Component             ║ Cost           ║ Why                                          ║
╠═══════════════════════╬════════════════╬══════════════════════════════════════════════╣
║ ...                   ║ O(...)         ║ ...                                          ║
║ Total                 ║ O(...)         ║ ...                                          ║
╚═══════════════════════╩════════════════╩══════════════════════════════════════════════╝

### Space: O(...)

╔══════════════════╦══════════╦══════════════════════════════════════════════╗
║ Structure        ║ Size     ║ Why                                          ║
╠══════════════════╬══════════╬══════════════════════════════════════════════╣
║ ...              ║ O(...)   ║ ...                                          ║
╚══════════════════╩══════════╩══════════════════════════════════════════════╝

### Why Optimal
One sentence on why we can't do better (or what theoretical improvement exists and why it's impractical).

╔══════════════════════╦══════════════╦════════════════════════════════════════════╗
║ Algorithm / Approach ║ Time         ║ Note                                       ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ This solution        ║ O(...)       ║ ...                                        ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ Alternative          ║ O(...)       ║ ...                                        ║
╚══════════════════════╩══════════════╩════════════════════════════════════════════╝

## Watch Out For
- Edge case 1
- Edge case 2

## Dry Run 
[Structured step-by-step from the session]

## Boiler Plate Template
Put the standard template bolier plate which can be used for other similar problems as well

```
