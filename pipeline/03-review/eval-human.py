#!/usr/bin/env python3
import csv
import sys
import textwrap
from datetime import datetime, timezone
from pathlib import Path

# ---------- Config ----------
LEFT_WIDTH = 58
RIGHT_WIDTH = 58
SEP = " | "
TERMINAL_LINE = "-" * (LEFT_WIDTH + RIGHT_WIDTH + len(SEP))
LABEL_MAP = {
    "m": "match",
    "n": "non_match",
    "u": "unsure",
}
# ---------------------------

def now_iso():
    return datetime.now(timezone.utc).isoformat()

def wrap(s, width):
    s = "" if s is None else str(s)
    return textwrap.wrap(s, width=width) or [""]

def side_by_side(left_lines, right_lines):
    n = max(len(left_lines), len(right_lines))
    left_lines = left_lines + [""] * (n - len(left_lines))
    right_lines = right_lines + [""] * (n - len(right_lines))
    out = []
    for l, r in zip(left_lines, right_lines):
        out.append(f"{l:<{LEFT_WIDTH}}{SEP}{r:<{RIGHT_WIDTH}}")
    return out

def field_block(row, side):
    # side: "1" oder "2"
    title = row.get(f"title_{side}", "")
    authors = row.get(f"authors_str_{side}", "")
    year = row.get(f"year_{side}", "")
    doi = row.get(f"doi_{side}", "")
    container = row.get(f"container_title_{side}", "")
    typ = row.get(f"type_{side}", "")

    lines = []
    lines += [f"[{side}] TITLE: {title}"]
    lines += [f"[{side}] AUTHORS: {authors}"]
    lines += [f"[{side}] YEAR: {year}"]
    lines += [f"[{side}] DOI: {doi}"]
    lines += [f"[{side}] CONTAINER: {container}"]
    lines += [f"[{side}] TYPE: {typ}"]
    return lines

def print_pair(row, idx, total):
    meta = (
        f"sample_id={row.get('sample_id','')}  ({idx+1}/{total})  "
        f"dataset={row.get('dataset','')}  block={row.get('blocking','')}  "
        f"compare={row.get('compare','')}  stratum={row.get('stratum','')}\n"
        f"id1={row.get('id1','')}  <->  id2={row.get('id2','')}"
    )
    print("\n" + "=" * len(meta))
    print(meta)
    print("=" * len(meta))

    l = field_block(row, "1")
    r = field_block(row, "2")

    # Wrap je Zeile
    l_wrapped = []
    for line in l:
        l_wrapped += wrap(line, LEFT_WIDTH)
    r_wrapped = []
    for line in r:
        r_wrapped += wrap(line, RIGHT_WIDTH)

    print(TERMINAL_LINE)
    for line in side_by_side(l_wrapped, r_wrapped):
        print(line)
    print(TERMINAL_LINE)

def choose_action():
    print("\nAktionen: [m]=match  [n]=non_match  [u]=unsure  [s]=skip  [c]=comment  [q]=quit+save")
    return input("Eingabe: ").strip().lower()

def load_rows(csv_path):
    with open(csv_path, "r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        rows = list(reader)
        fields = reader.fieldnames or []
    return rows, fields

def ensure_columns(fields, needed):
    out = list(fields)
    for c in needed:
        if c not in out:
            out.append(c)
    return out

def save_rows(csv_path, rows, fields):
    tmp = Path(str(csv_path) + ".tmp")
    with open(tmp, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)
    tmp.replace(csv_path)

def main():
    if len(sys.argv) < 3:
        print("Usage: python review_pairs.py <csv_file> <reviewer_name> [--only-unlabeled] [--only-unsure]")
        sys.exit(1)

    csv_file = Path(sys.argv[1])
    reviewer = sys.argv[2]
    only_unlabeled = "--only-unlabeled" in sys.argv
    only_unsure = "--only-unsure" in sys.argv

    if only_unlabeled and only_unsure:
        print("Bitte nur einen Filter verwenden: --only-unlabeled ODER --only-unsure")
        sys.exit(1)

    if not csv_file.exists():
        print(f"Datei nicht gefunden: {csv_file}")
        sys.exit(1)

    rows, fields = load_rows(csv_file)
    needed_cols = ["human_label", "reviewer", "reviewed_at", "comment"]
    fields = ensure_columns(fields, needed_cols)

    # normalize missing keys
    for r in rows:
        for c in needed_cols:
            r.setdefault(c, "")

    indices = list(range(len(rows)))
    if only_unlabeled:
        indices = [i for i, r in enumerate(rows) if not (r.get("human_label") or "").strip()]
    elif only_unsure:
        indices = [i for i, r in enumerate(rows) if (r.get("human_label") or "").strip().lower() == "unsure"]

    print(f"Geladen: {len(rows)} Zeilen | Zu prüfen: {len(indices)}")

    pos = 0
    while pos < len(indices):
        i = indices[pos]
        row = rows[i]

        print_pair(row, pos, len(indices))
        print(f"Aktuelles Label: {row.get('human_label','')!r} | Reviewer: {row.get('reviewer','')!r} | Comment: {row.get('comment','')!r}")

        act = choose_action()

        if act in LABEL_MAP:
            row["human_label"] = LABEL_MAP[act]
            row["reviewer"] = reviewer
            row["reviewed_at"] = now_iso()
            # comment behalten
            rows[i] = row
            pos += 1

        elif act == "s":
            pos += 1

        elif act == "c":
            txt = input("Kommentar: ").strip()
            row["comment"] = txt
            row["reviewer"] = reviewer
            row["reviewed_at"] = now_iso()
            rows[i] = row
            # bleibt auf gleichem Eintrag

        elif act == "q":
            save_rows(csv_file, rows, fields)
            print(f"Gespeichert und beendet: {csv_file}")
            return

        else:
            print("Ungültige Eingabe.")

        # autosave alle 20
        if pos > 0 and pos % 20 == 0:
            save_rows(csv_file, rows, fields)
            print(f"[autosave] {csv_file}")

    save_rows(csv_file, rows, fields)
    print(f"Fertig. Gespeichert: {csv_file}")

if __name__ == "__main__":
    main()