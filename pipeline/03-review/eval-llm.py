#!/usr/bin/env python3

import csv
import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path

import requests

MODEL = "llm3" #"qwen3.5-9b-llmlb"

OPENAI_BASE_URL = os.getenv("OPENAI_BASE_URL")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

SYSTEM_PROMPT = """
Du bist eine Expertin für bibliographisches Record Linkage.

Entscheide, ob zwei Publikationsdatensätze dieselbe Publikation beschreiben.

Antworte ausschließlich mit einem JSON Objekt:

{"label":"match"}

oder

{"label":"non_match"}

oder

{"label":"unsure"}

Keine weiteren Erklärungen.
""".strip()


def now_iso():
    return datetime.now(timezone.utc).isoformat()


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
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)

    tmp.replace(csv_path)


def build_prompt(row):
    return f"""
Record 1

Title: {row.get('title_1','')}
Authors: {row.get('authors_str_1','')}
Year: {row.get('year_1','')}
DOI: {row.get('doi_1','')}
Container: {row.get('container_title_1','')}
Type: {row.get('type_1','')}

Record 2

Title: {row.get('title_2','')}
Authors: {row.get('authors_str_2','')}
Year: {row.get('year_2','')}
DOI: {row.get('doi_2','')}
Container: {row.get('container_title_2','')}
Type: {row.get('type_2','')}
""".strip()


def classify_pair(row):
    url = f"{OPENAI_BASE_URL.rstrip('/')}/chat/completions"

    payload = {
        "model": MODEL,
        "temperature": 0,
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": build_prompt(row)},
        ],
    }

    r = requests.post(
        url,
        headers={
            "Authorization": f"Bearer {OPENAI_API_KEY}",
            "Content-Type": "application/json",
        },
        json=payload,
        timeout=120,
    )

    r.raise_for_status()

    content = r.json()["choices"][0]["message"]["content"]

    try:
        result = json.loads(content)
        label = result["label"]
    except Exception:
        label = "unsure"

    if label not in {"match", "non_match", "unsure"}:
        label = "unsure"

    return label


def main():
    if len(sys.argv) < 2:
        print("Usage:")
        print("python auto_review.py pairs.csv")
        sys.exit(1)

    csv_file = Path(sys.argv[1])

    rows, fields = load_rows(csv_file)

    needed_cols = [
        "human_label",
        "reviewer",
        "reviewed_at",
        "comment",
    ]

    fields = ensure_columns(fields, needed_cols)

    for row in rows:
        for col in needed_cols:
            row.setdefault(col, "")

    total = len(rows)

    for i, row in enumerate(rows):
        print(f"[{i+1}/{total}] {row.get('sample_id','')}")

        try:
            label = classify_pair(row)

            row["human_label"] = label
            row["reviewer"] = MODEL
            row["reviewed_at"] = now_iso()

            print(" ->", label)

        except Exception as e:
            print("ERROR:", e)

            row["human_label"] = "unsure"
            row["reviewer"] = MODEL
            row["reviewed_at"] = now_iso()
            row["comment"] = str(e)

        if (i + 1) % 20 == 0:
            save_rows(csv_file, rows, fields)
            print("[autosave]")

    save_rows(csv_file, rows, fields)

    print(f"Done. Saved: {csv_file}")


if __name__ == "__main__":
    main()
