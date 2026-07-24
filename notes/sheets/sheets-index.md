# Sheets Index — Problem Bank Control File

The picker (`/start`, `/pattern`) reads from these curated sheets instead of recalling a
problem from memory. This makes selection **reliable and repeatable** — the same ordered,
de-duplicated list every session.

## Active Sheet
```
ACTIVE: hellointerview
```
Change the value after `ACTIVE:` to switch which sheet the picker draws from by default.
`/pattern X` and `/start` always pull the next `Todo` problem from the ACTIVE sheet unless
you name a sheet explicitly (e.g. `/pattern dp from hellointerview`).

**Special value `memory`** — set `ACTIVE: memory` to turn the curated bank OFF and use the
pre-sheet picker: the coach recalls an unseen problem from its own knowledge for the target
pattern, deduping only against REVIEW.md + solved note files (the original behavior before
sheets existed). No sheet is read or written in this mode.

## Available Sheets
| Sheet ID | File | Problems | Best for |
|---|---|---|---|
| `neetcode-150` | [neetcode-150.md](neetcode-150.md) | 150 | Core MAANG coverage, balanced across 18 patterns |
| `hellointerview` | [hellointerview.md](hellointerview.md) | 77 | HelloInterview's interview-focused set |
| `memory` | — (no file) | ∞ | Free recall from the coach's knowledge; pre-sheet behavior |

## How the Picker Uses a Sheet
1. A sheet is a set of pattern groups. Each group heading carries a `Tag:` that maps to
   REVIEW.md pattern tags and the 3-Problem Rule.
2. `[ ]` = **Todo**, `[x]` = **Solved**. The picker only ever offers `Todo` problems.
3. When `/start` or `/pattern` needs a concrete problem for a target tag, it picks the
   **first `Todo` row** in that tag's group — i.e. easiest-first, top-to-bottom order.
4. On a successful solve, `post-solve-checklist.md` flips that row `[ ]` → `[x]` AND writes
   the card + REVIEW.md row as usual. The two stay in sync.
5. "Unseen" = `Todo` in the active sheet. A problem already `[x]` (or already in REVIEW.md)
   is never re-served by the picker.

## Cross-Sheet Duplicates
Many problems appear in more than one sheet (e.g. Two Sum, Merge Intervals). Marking a
problem `[x]` in one sheet does **not** auto-mark it in another — but the picker also checks
REVIEW.md, so a solved problem won't be re-served even from a different sheet.

## Adding a New Sheet (e.g. Blind 75, Striver SDE Sheet)
1. Create `notes/sheets/<sheet-id>.md` using the same format: `## <Group> — Tag: \`<tag>\``
   headings, then a table with columns `# | Problem | Diff | Link | Done`, default `[ ]`.
2. Add a row to the **Available Sheets** table above.
3. To make it the default, set `ACTIVE:` to its sheet ID.
