#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import csv
import json
import argparse
from typing import Dict, Any, List, Optional


# Mapping von Quelltypen auf Crossref-ähnliche Typen
PUBTYPE_MAP = {
    "article": "journal-article",
    "inproceedings": "proceedings-article",
    "proceedings": "proceedings",
    "book": "book",
    "inbook": "book-chapter",
    "phdthesis": "dissertation",
    "mastersthesis": "dissertation",
    "misc": "other",
}


def clean(s: Optional[str]) -> Optional[str]:
    if s is None:
        return None
    s = s.strip()
    return s if s else None


def parse_int(s: Optional[str]) -> Optional[int]:
    s = clean(s)
    if not s:
        return None
    try:
        return int(s)
    except ValueError:
        return None


def split_authors(authors_raw: Optional[str]) -> List[Dict[str, Any]]:
    """
    Erwartet z.B.:
    "Lei Shi, Marko Srdanovic, Thijs Beuming"
    und erzeugt Crossref-ähnliche author-Objekte.
    """
    authors_raw = clean(authors_raw)
    if not authors_raw:
        return []

    out = []
    for full in [a.strip() for a in authors_raw.split(",") if a.strip()]:
        parts = full.split()
        if len(parts) == 1:
            given = ""
            family = parts[0]
        else:
            given = " ".join(parts[:-1])
            family = parts[-1]

        out.append({
            "given": given if given else "",
            "family": family if family else "",
            "name": full
        })
    return out


def to_crossref_like(row: Dict[str, str], default_prefix: Optional[str] = None) -> Dict[str, Any]:
    rec_id = clean(row.get("id"))
    title = clean(row.get("title"))
    authors = split_authors(row.get("authors"))
    journal = clean(row.get("journal"))
    month = parse_int(row.get("month"))
    year = parse_int(row.get("year"))
    pubtype_raw = clean(row.get("publication_type"))
    pubtype_norm = (pubtype_raw or "other").lower()
    ctype = PUBTYPE_MAP.get(pubtype_norm, "other")

    # issued.date-parts möglichst nah an Crossref
    date_parts = []
    if year is not None:
        if month is not None and 1 <= month <= 12:
            date_parts = [[year, month]]
        else:
            date_parts = [[year]]

    obj: Dict[str, Any] = {
        "id": rec_id,  # lokaler Identifier
        "type": ctype,
        "title": [title] if title else [],
        "author": authors,
    }

    if journal:
        obj["container-title"] = [journal]

    if date_parts:
        obj["issued"] = {"date-parts": date_parts}

    # Optionales URL-Feld mit Prefix (falls gewünscht)
    if default_prefix and rec_id:
        obj["URL"] = f"{default_prefix.rstrip('/')}/{rec_id}"

    # Rohwert optional behalten (hilfreich fürs Debugging)
    if pubtype_raw:
        obj["original-publication-type"] = pubtype_raw

    return obj


def convert_csv_to_jsonl(input_csv: str, output_jsonl: str, encoding: str = "utf-8", url_prefix: Optional[str] = None):
    count_in = 0
    count_out = 0

    with open(input_csv, "r", encoding=encoding, newline="") as fin, \
         open(output_jsonl, "w", encoding="utf-8") as fout:

        reader = csv.DictReader(fin)
        required = {"id", "title", "authors", "journal", "month", "year", "publication_type"}
        missing = required - set(reader.fieldnames or [])
        if missing:
            raise ValueError(f"Fehlende CSV-Spalten: {sorted(missing)}")

        for row in reader:
            count_in += 1
            record = to_crossref_like(row, default_prefix=url_prefix)
            fout.write(json.dumps(record, ensure_ascii=False) + "\n")
            count_out += 1

            if count_in % 200000 == 0:
                print(f"[INFO] verarbeitet: {count_in:,} Zeilen")

    print(f"[DONE] Input-Zeilen: {count_in:,} | Output-JSONL: {count_out:,}")


def main():
    parser = argparse.ArgumentParser(description="Streamende CSV->JSONL Konvertierung (Crossref-ähnlich)")
    parser.add_argument("--input", required=True, help="Pfad zur Input-CSV")
    parser.add_argument("--output", required=True, help="Pfad zur Output-JSONL")
    parser.add_argument("--encoding", default="utf-8", help="CSV-Encoding, default utf-8")
    parser.add_argument("--url-prefix", default=None, help="Optional, z.B. https://example.org/data")
    args = parser.parse_args()

    convert_csv_to_jsonl(
        input_csv=args.input,
        output_jsonl=args.output,
        encoding=args.encoding,
        url_prefix=args.url_prefix
    )


if __name__ == "__main__":
    main()