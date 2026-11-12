#!/usr/bin/env python3
"""Build dashboard/index.html from the repo's progress files.

Reads (never writes) notes/REVIEW.md, the active sheet, notes/TIME-LOG.md,
notes/GAP-DRILLS.md and the solved cards, then injects the data into
dashboard/template.html.

Usage:  python3 dashboard/build.py [--sheet <sheet-id>]
"""
import datetime
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
NOTES = ROOT / "notes"
SHEETS = NOTES / "sheets"
GENERIC_LINKS = {"https://www.hellointerview.com/learn/code"}
HEADER_FIRST_CELLS = {"file", "date", "pattern", "#", "problem"}


def table_rows(path):
    """Yield the cell lists of every markdown table body row in a file."""
    if not path.exists():
        return
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if all(re.fullmatch(r":?-+:?", c) for c in cells):
            continue
        if cells[0].lower() in HEADER_FIRST_CELLS:
            continue
        yield cells


def urls(text):
    found = re.findall(r"https?://[^\s)|]+", text)
    return [u.rstrip("/").lower() for u in found]


def name_keys(name):
    """Normalised names used as a fallback match: 'A (B)' gives keys for A and B."""
    parts = [re.sub(r"\(.*?\)", "", name)] + re.findall(r"\((.*?)\)", name)
    return {re.sub(r"[^a-z0-9]", "", p.lower()) for p in parts if p.strip()}


def field(text, label):
    m = re.search(rf"^{label}:\s*(.+)$", text, re.M)
    return m.group(1).strip() if m else ""


def read_cards():
    cards = {}
    for path in sorted(NOTES.glob("*-solved.md")):
        text = path.read_text(encoding="utf-8")
        head = re.search(r"^#\s+(.+?)\s+—\s+(Easy|Medium|Hard)\s*$", text, re.M)
        link_line = field(text, "Problem Link")
        cards[path.name] = {
            "title": head.group(1) if head else path.stem,
            "diff": head.group(2) if head else "",
            "links": re.findall(r"https?://[^\s)|]+", link_line),
            "solved": field(text, "Solved Date")[:10],
        }
    return cards


def read_review(cards):
    out = {}
    for c in table_rows(NOTES / "REVIEW.md"):
        if len(c) < 8:
            continue
        fname, problem, tag, stage, review, rating, count, grad = c[:8]
        card = cards.get(fname, {})
        out[fname] = {
            "problem": problem,
            "tag": tag,
            "root": tag.split("/")[0].strip(),
            "stage": int(stage) if stage.isdigit() else 0,
            "review": review,
            "rating": "" if rating in ("—", "-") else rating,
            "count": int(count) if count.isdigit() else 0,
            "graduated": grad.lower() == "yes",
            "diff": card.get("diff", ""),
            "solved": card.get("solved", ""),
            "links": card.get("links", []),
            "hasCard": fname in cards,
        }
    return out


def read_intervals():
    text = (NOTES / "REVIEW.md").read_text(encoding="utf-8")
    found = dict(re.findall(r"Stage (\d)=(\d+)d", text))
    return {k: int(v) for k, v in found.items()}


def active_sheet_id():
    for i, arg in enumerate(sys.argv):
        if arg == "--sheet" and i + 1 < len(sys.argv):
            return sys.argv[i + 1]
    index = SHEETS / "sheets-index.md"
    m = re.search(r"^ACTIVE:\s*(\S+)", index.read_text(encoding="utf-8"), re.M) if index.exists() else None
    return m.group(1) if m else "memory"


def read_sheet(sheet_id):
    """Return (title, zones). Each zone: name, tag, quests[name, diff, link, done]."""
    path = SHEETS / f"{sheet_id}.md"
    if not path.exists():
        return None, []
    zones, title = [], sheet_id
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line.startswith("# ") and title == sheet_id:
            title = line[2:].replace("Sheet:", "").strip()
        m = re.match(r"##\s+(.+?)\s+—\s+Tag:\s*(.+)$", line)
        if m:
            zones.append({"name": m.group(1), "tag": m.group(2).replace("`", ""), "quests": []})
            continue
        if not (line.startswith("|") and zones):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if len(cells) < 5 or cells[-1] not in ("[x]", "[ ]", "[X]"):
            continue
        link = re.findall(r"https?://[^\s)|]+", cells[3])
        zones[-1]["quests"].append({
            "name": cells[1],
            "diff": cells[2],
            "link": link[0] if link else "",
            "done": cells[-1].lower() == "[x]",
        })
    return title, zones


def link_cards(zones, review):
    """Attach a card file to each sheet quest (by URL, then by name)."""
    by_url, by_name = {}, {}
    for fname, r in review.items():
        for u in r["links"]:
            u = u.rstrip("/").lower()
            if u not in GENERIC_LINKS:
                by_url[u] = fname
        for key in name_keys(r["problem"]):
            by_name[key] = fname
    used, notes = set(), []
    for zone in zones:
        for q in zone["quests"]:
            fname = next((by_url[u] for u in urls(q["link"]) if u in by_url), None)
            if not fname:
                fname = next((by_name[k] for k in name_keys(q["name"]) if k in by_name), None)
            if fname:
                q["file"] = fname
                used.add(fname)
                if not q["done"]:
                    notes.append(f"card exists but sheet row is [ ]: {q['name']}")
                    q["done"] = True
            elif q["done"]:
                notes.append(f"sheet row is [x] but no REVIEW.md row matched: {q['name']}")
    return used, notes


def zones_from_tags(review):
    """Fallback when there is no active sheet: one zone per root pattern tag."""
    groups = {}
    for fname, r in review.items():
        groups.setdefault(r["root"], []).append({
            "name": r["problem"], "diff": r["diff"],
            "link": r["links"][0] if r["links"] else "", "done": True, "file": fname,
        })
    return [{"name": tag, "tag": tag, "quests": qs} for tag, qs in groups.items()]


def read_times():
    out = []
    for c in table_rows(NOTES / "TIME-LOG.md"):
        if len(c) < 5:
            continue
        actual = re.match(r"(\d+)", c[4])
        if not (actual and c[3].isdigit()):
            continue
        note = re.search(r"\((.*)\)", c[4])
        out.append({
            "date": c[0], "problem": c[1], "diff": c[2], "target": int(c[3]),
            "actual": int(actual.group(1)), "note": note.group(1) if note else "",
        })
    return out


def read_drills(review):
    solved_by_url = {}
    for r in review.values():
        for u in r["links"]:
            solved_by_url[u.rstrip("/").lower()] = r["solved"]
    out = []
    for c in table_rows(NOTES / "GAP-DRILLS.md"):
        if len(c) < 5:
            continue
        text = c[2]
        m = re.match(r"Solve (.+?) \((https?://[^)\s]+)\)\s*[—-]\s*(.*)", text)
        link = m.group(2) if m else ""
        out.append({
            "pattern": c[0], "type": c[1],
            "name": m.group(1) if m else text, "link": link,
            "detail": m.group(3) if m else "",
            "open": c[3].lower().startswith("open"), "status": c[3], "added": c[4],
            "solvedOn": solved_by_url.get(link.rstrip("/").lower(), "") if link else "",
        })
    return out


def main():
    cards = read_cards()
    review = read_review(cards)
    sheet_id = active_sheet_id()
    title, zones = read_sheet(sheet_id)
    if zones:
        used, notes = link_cards(zones, review)
        bonus = [f for f in review if f not in used]
    else:
        sheet_id, title = "memory", "No active sheet (grouped by pattern tag)"
        zones, bonus, notes = zones_from_tags(review), [], []

    data = {
        "generated": datetime.datetime.now().strftime("%Y-%m-%d %H:%M"),
        "sheet": {"id": sheet_id, "title": title},
        "intervals": read_intervals(),
        "zones": zones,
        "cards": review,
        "bonus": bonus,
        "times": read_times(),
        "drills": read_drills(review),
    }

    payload = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    template = (HERE / "template.html").read_text(encoding="utf-8")
    if "/*__DATA__*/null" not in template:
        sys.exit("template.html is missing the /*__DATA__*/null placeholder")
    out = HERE / "index.html"
    out.write_text(template.replace("/*__DATA__*/null", payload), encoding="utf-8")

    total = sum(len(z["quests"]) for z in zones)
    done = sum(q["done"] for z in zones for q in z["quests"])
    print(f"sheet {sheet_id}: {done}/{total} quests done in {len(zones)} zones")
    print(f"cards in REVIEW.md: {len(review)} ({len(bonus)} outside this sheet)")
    print(f"time-log rows: {len(data['times'])} · drills: {len(data['drills'])}")
    for n in notes:
        print(f"note: {n}")
    for f, r in review.items():
        if not r["hasCard"]:
            print(f"note: REVIEW.md row has no card file: {f}")
    print(f"wrote {out.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
