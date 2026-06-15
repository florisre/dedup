from pathlib import Path
import json
import pandas as pd
import random
from collections import Counter

output_path = Path("data/magellan/magellan-crossref.jsonl")


def is_empty(value):
    if value is None:
        return True
    if isinstance(value, str):
        return value.strip() == ""
    if isinstance(value, (list, dict)):
        return len(value) == 0
    return False


def read_jsonl(path: Path):
    with path.open("r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                yield json.loads(line)


def df_to_markdown_fallback(df):
    try:
        return df.to_markdown(index=False)
    except Exception:
        return df.to_string(index=False)


def build_report_path(data_path: Path) -> Path:
    return data_path.with_name(f"{data_path.stem}-report.md")


def write_quality_report(
    data_path: Path,
    audit_result: dict,
) -> Path:
    report_path = build_report_path(data_path)

    total_records = audit_result["total_records"]
    type_distribution = audit_result["type_distribution"]
    missing_by_field = audit_result["missing_by_field"]
    missing_patterns_top20 = audit_result["missing_patterns_top20"]
    sample_records_pretty = audit_result["sample_records_pretty"]

    lines = []
    lines.append("# Crossref Transformation Quality Report")
    lines.append("")
    lines.append(f"- Input File: `{data_path}`")
    lines.append(f"- Overall number of Records: **{total_records}**")
    lines.append("")

    lines.append("## Publication Types")
    lines.append("")
    lines.append(df_to_markdown_fallback(type_distribution))
    lines.append("")

    lines.append("## Important Missing Fields")
    lines.append("")
    lines.append(df_to_markdown_fallback(missing_by_field))
    lines.append("")

    lines.append("## Combinations most commonly missing (Top 20)")
    lines.append("")
    lines.append(df_to_markdown_fallback(missing_patterns_top20))
    lines.append("")

    lines.append("## Random Example Records (n=10)")
    lines.append("")
    for i, record_text in enumerate(sample_records_pretty, start=1):
        lines.append(f"### Record {i}")
        lines.append("")
        lines.append("```json")
        lines.append(record_text)
        lines.append("```")
        lines.append("")

    report_path.write_text("\n".join(lines), encoding="utf-8")
    return report_path


important_fields = [
    "id",
    "type",
    "title",
    "URL",
    "DOI",
    "issued",
    "author",
    "container-title",
    "publisher",
]

# ---------- Pass 1: Zählen + Sampling-Indizes ----------
n_total = 0
type_counts = Counter()
missing_counts = Counter()
pattern_counts = Counter()

for rec in read_jsonl(output_path):
    n_total += 1
    type_counts[rec.get("type", None)] += 1

    missing_tuple = tuple(field for field in important_fields if is_empty(rec.get(field)))
    pattern_counts[missing_tuple] += 1

    for field in missing_tuple:
        missing_counts[field] += 1

rng = random.Random(42)
sample_size = min(10, n_total)
sample_indices = set(rng.sample(range(n_total), sample_size)) if sample_size > 0 else set()

# ---------- Pass 2: Nur Sample-Records laden ----------
pretty_samples = []
for idx, rec in enumerate(read_jsonl(output_path)):
    if idx in sample_indices:
        pretty_samples.append(json.dumps(rec, ensure_ascii=False, indent=2))

# Reihenfolge stabil nach Index
if sample_size > 0:
    index_to_pretty = {}
    for idx, rec in enumerate(read_jsonl(output_path)):
        if idx in sample_indices:
            index_to_pretty[idx] = json.dumps(rec, ensure_ascii=False, indent=2)
    pretty_samples = [index_to_pretty[i] for i in sorted(sample_indices)]

# ---------- DataFrames ----------
type_df = (
    pd.DataFrame(
        {"type": list(type_counts.keys()), "count": list(type_counts.values())}
    )
    .sort_values("count", ascending=False)
    .reset_index(drop=True)
)

missing_df = (
    pd.DataFrame(
        {
            "field": important_fields,
            "missing_count": [missing_counts.get(field, 0) for field in important_fields],
        }
    )
    .assign(missing_share=lambda d: d["missing_count"] / n_total if n_total else 0.0)
    .sort_values("missing_count", ascending=False)
    .reset_index(drop=True)
)

pattern_df = (
    pd.DataFrame(
        {
            "missing_pattern": [
                ", ".join(p) if len(p) > 0 else "<none>"
                for p in pattern_counts.keys()
            ],
            "count": list(pattern_counts.values()),
        }
    )
    .sort_values("count", ascending=False)
    .reset_index(drop=True)
)

audit_result = {
    "total_records": n_total,
    "sample_records_pretty": pretty_samples,
    "type_distribution": type_df,
    "missing_by_field": missing_df,
    "missing_patterns_top20": pattern_df.head(20),
}

report_path = write_quality_report(output_path, audit_result)
print(report_path)