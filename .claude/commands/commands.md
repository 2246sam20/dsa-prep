List every custom slash command in this repo with a one-line description.

1. List the files in `.claude/commands/` (each `<name>.md` is the command `/<name>`).
2. For each, read the file and distill its purpose into ONE short line (≤ 12 words).
   Note its argument if it takes one, e.g. `/pattern <tag>`, `/sheet [id]`.
3. Print a single aligned table, roughly in daily-use order
   (start, review-dsa, pattern, retry, classify, complexity, interview, status, dashboard, sheet, lang, dream, commands):
```
Command            What it does
/start             ...
/review-dsa        ...
...
```
4. After the table, add one line: "Active sheet: <ACTIVE from notes/sheets/sheets-index.md> · Language: <Active Language from CLAUDE.md>."

This command is read-only — it never edits anything. Keep it concise; no per-command prose beyond the one-liner.
