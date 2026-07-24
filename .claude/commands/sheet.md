Manage the active problem-bank sheet. Argument (optional): `$ARGUMENTS` = a sheet ID.

Read @notes/sheets/sheets-index.md first (it holds the `ACTIVE:` line and the Available Sheets table).

## If NO argument given
Show the current active sheet and list the available ones:
```
Active sheet: <current id>

Available:
  <id>            <problems>   <best for>
  ...
```
Then say: "Switch with `/sheet <id>`."

## If an argument IS given
1. Match `$ARGUMENTS` against the sheet IDs in the Available Sheets table (case-insensitive; accept obvious aliases like "neetcode" → `neetcode-150`, "hi"/"hello" → `hellointerview`, and "off"/"free"/"recall" → `memory`).
2. If no match → list the valid IDs (including `memory`) and stop (don't change anything).
3. If it matches the already-active sheet → say "Already active: <id>." and stop.
4. Otherwise, edit the `ACTIVE:` line in @notes/sheets/sheets-index.md to the matched ID.
5. Confirm:
```
Active sheet → <id> (<N> problems)
/start and /pattern now pull from this sheet.
```
   If switching to `memory`, confirm instead:
```
Picker → memory mode (curated bank off)
/start and /pattern now recall unseen problems from knowledge, deduped via REVIEW.md.
```

Never modify any `[ ]`/`[x]` marks or other files — this command only flips the `ACTIVE:` pointer.
