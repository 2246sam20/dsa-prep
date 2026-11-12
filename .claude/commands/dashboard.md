Rebuild the progress dashboard. Argument (optional): `$ARGUMENTS` = `open`.

1. Run `python3 dashboard/build.py` from the repo root.
2. Print its output as-is (sheet progress, card count, and any `note:` lines
   about sheet/REVIEW.md mismatches).
3. If `$ARGUMENTS` is `open`, also run `open dashboard/index.html`.
4. End with: "Dashboard rebuilt → dashboard/index.html".

If the script fails, show the error and stop — don't edit the script or any notes file.
This command only regenerates `dashboard/index.html`; it never touches `notes/`.
