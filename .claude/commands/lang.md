Show or switch the coach's active coding language. Argument (optional): `$ARGUMENTS` = a language.

The active language is stored in @CLAUDE.md under `## My Profile` on the `Active Language:` line.
Step 5 (Code Request) writes solutions in whatever that line says.

## If NO argument given
Read the `Active Language:` line and report it:
```
Active language: <language>
Switch with /lang <language>  (e.g. cpp, java, python)
```

## If an argument IS given
1. Normalize `$ARGUMENTS` (case-insensitive) to a canonical language:
   - `cpp`, `c++`, `cplusplus` → **C++ (modern C++17/20)**
   - `java` → **Java 21**
   - `python`, `py` → **Python 3**
   - `js`, `javascript`, `typescript`, `ts`, `go`, `golang`, `rust`, `c#`, `csharp`, `kotlin` → that language (accept any reasonable language the user names)
2. Edit the `Active Language:` line in @CLAUDE.md to the canonical name, keeping the
   `— switch with /lang <language>` suffix. Apply the same edit to @AGENTS.md (an identical mirror of CLAUDE.md).
3. Confirm:
```
Active language → <language>
Solutions and card boilerplate now use <language>.
```

This command only edits the `Active Language:` line — it does not touch solved cards, sheets, or REVIEW.md.
Existing solved cards keep the language they were written in.
