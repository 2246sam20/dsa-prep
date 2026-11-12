Read @notes/REVIEW.md.

Run these checks in order and show the first one that applies:

## Problem Source (applies to Checks 3, 4, and the no-checks branch)
When you need to SUGGEST a new/unseen problem, first read @notes/sheets/sheets-index.md
and check the `ACTIVE:` value.

**If `ACTIVE: memory`** — use the pre-sheet picker: recall a well-known unseen problem for
the target pattern from your own knowledge, deduping against REVIEW.md + solved note files.
Announce it with its LeetCode link. (No sheet is read or written.)

**Otherwise (a sheet ID)** — pick from that curated sheet:
1. Open the ACTIVE sheet file.
2. Find the pattern group whose `Tag:` matches the target tag.
3. Offer the **first `[ ]` (Todo) row** in that group — easiest-first, top-to-bottom.
4. Skip any row already `[x]` or already present in REVIEW.md.
5. If the target tag's group is fully `[x]`, move to the next weakest tag (same rule).
Announce the sheet name + problem #, and always include the problem's link from the sheet.

## Link Rule (applies to ALL checks)
Always display the Problem Link for every problem announced — sprint due, suggested, or gap.
For SOLVED problems, fetch the link from the solved note file (grep "Problem Link").
For SUGGESTED (unseen) problems, use the link in the active sheet.
Never announce a problem without its link.

## Check 0 — Review Debt?
Count the rows in REVIEW.md whose Review Date is today or earlier and whose Graduated is not Yes.
If the count is **more than 10** → today is a review-only day. Do not suggest a new problem.
Announce: "Review debt: [N] cards due (oldest [date]). Review-only day — run /review-dsa. New problems resume once 10 or fewer are due."
Show the 5 most overdue as a table: Problem | Stage | Due | Link.
A second /review-dsa session the same day is allowed on a review-only day (each still capped at 5).
Override: if I reply "new anyway", skip this check and continue with Checks 1–4.
If the count is 10 or fewer, say nothing about it and continue.

## Check 1 — Pattern Lock Sprint Active?
Find any Stage 1 or Stage 2 problem whose Review Date is today or overdue.
If found → show a table with columns: Problem | Stage | Due | Link
Include ALL overdue/due sprint problems, each with its Problem Link.
Announce: "Sprint active. Run /review-dsa first before starting a new problem."

## Check 2 — Open Gap Drills?
Read @notes/GAP-DRILLS.md. Consider only rows that are `Open` and `Conceptual` — each names an
unseen problem and carries its link.
- If a row's problem is already in REVIEW.md, mark that row Closed and ignore it.
- Pick one row: tags that still have fewer than 3 problems in REVIEW.md come first (root-tag match,
  same as the 3-Problem Rule); within that, the oldest `Added` date first.
- Announce: "Open drill: [Problem] — [tag], added [date]. [N] drills still open." with the link from the row.
- Do NOT show the row's "what's different" note — it describes the approach. Post-solve step 5c shows it.
- If there are Open `Muscle` rows, add one line listing them as a reminder. They are cold-write
  drills, not new problems, and are never served here.
Follow the full coaching flow from CLAUDE.md once I confirm.
If I reply "skip drill", continue with Checks 3–4. If there are no Open Conceptual rows, continue.

## Check 3 — 3-Problem Rule: Pattern in Progress?
Find the most recently added pattern tag (last few rows of REVIEW.md).
Count how many problems share that tag across all rows.
If < 3 → announce: "Pattern [tag] has [N]/3 problems. Suggested next:" and give the next Todo problem from that same tag using the Problem Source rule above — include its link.
Follow the full coaching flow from CLAUDE.md once I confirm.

## Check 4 — Pattern Gap?
Find pattern tags not seen in any Review Date within the last 7 days.
Pick the tag with the oldest last-review date as the gap.
Announce: "Gap found: [tag] — last practiced [date]. Suggested:" and give the next Todo problem from that tag using the Problem Source rule above — include its link.
Follow the full coaching flow from CLAUDE.md once I confirm.

## If no checks fire
All patterns are fresh and at 3+ problems (or REVIEW.md is empty — a clean start).
Announce: "All patterns solid. Time to start a new one. Picking from your weakest area..."
Choose the target pattern by MAANG frequency (DP > Backtracking > Greedy > advanced graph > rest),
then serve the next Todo problem from that pattern's group in the active sheet (Problem Source rule).
If REVIEW.md is empty, default the target pattern to `dp-1d` and offer the first Todo there.
