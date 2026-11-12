---
name: session-naming-convention
description: How to title dsa-prep sessions — review_<date> for reviews, <problem>(<ACRONYM>)_<pattern>_<date> for solves
metadata:
  type: feedback
---

Sam wants every dsa-prep session titled by a fixed convention (set 2026-10-16). Set the title with `set_session_title`.

- **Review session** (`/review-dsa`): `review_2026-10-16`. Set it at the start of the review.
- **Problem-solving session** (`/start`, `/pattern`, pasted link): `<problem-kebab>(<ACRONYM>)_<pattern>_<date>`, e.g. `minimum-knight-moves(MKM)_bfs_2026-10-16`.
  - Name: kebab-case, same as the `notes/<name>-solved.md` filename.
  - Acronym: uppercase initials of the significant words, skipping filler (of, with, to). Digits stay as-is (`3-Sum` → `3Sum`).
  - Pattern: the **root** tag from REVIEW.md (`bfs`, `two-pointer`, `sliding-window`, `tree-dfs`); drop sub-variants like `/ bst-bounds`.
  - Date: `YYYY-MM-DD`.
  - Set the title as soon as the problem is known (Step 1 Problem Setup).

**Why:** Sam wants sessions findable and mapped to solved cards and patterns. Date-last was his order; I flagged that it won't sort chronologically, and he kept it.

**How to apply:** Do it automatically each session without asking. Same-day re-solve of one problem would collide; ignore unless it happens. Related: [[response-preferences]], [[dsa-progress]].
