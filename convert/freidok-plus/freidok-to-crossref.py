from __future__ import annotations

import argparse
import json
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from tqdm import tqdm


PUBTYPE_TO_CROSSREF = {
    # Artikel
    "article": "journal-article",
    "review_article": "journal-article",
    # Buch / Buchteile
    "book": "book",
    "book_chapter": "book-chapter",
    "edited_book": "book",
    "encyclopedia_article": "reference-entry",
    # Sammelband / Proceedings
    "conference_paper": "proceedings-article",
    "conference_article": "proceedings-article",
    "proceedings": "proceedings",
    # Thesis
    "dissertation": "dissertation",
    "thesis": "report",
    "habilitation": "book",
    # Reports / Working Papers / Preprints
    "report": "report",
    "working_paper": "report",
    "discussion_paper": "report",
    "preprint": "posted-content",
    # Sonstiges
    "dataset": "dataset",
    "standard": "standard",
    "reference_entry": "reference-entry",
    "peer_review": "peer-review",
    "other": "other",
}


def normalize_whitespace(value: str) -> str:
    return re.sub(r"\s+", " ", value).strip()


def non_empty_str(value: Any) -> str | None:
    if value is None:
        return None
    text = normalize_whitespace(str(value))
    return text if text else None


def parse_date_ddmmyyyy_hhmm(value: str) -> datetime | None:
    text = non_empty_str(value)
    if text is None:
        return None
    try:
        dt = datetime.strptime(text, "%d.%m.%Y %H:%M")
        return dt.replace(tzinfo=timezone.utc)
    except ValueError:
        return None


def to_crossref_date(dt: datetime) -> dict[str, Any]:
    return {
        "date-parts": [[dt.year, dt.month, dt.day, dt.hour, dt.minute, dt.second]],
        "timestamp": int(dt.timestamp()),
        "date-time": dt.isoformat().replace("+00:00", "Z"),
    }


def to_partial_date_from_year(year: Any) -> dict[str, Any] | None:
    if year is None:
        return None
    try:
        y = int(year)
        if y <= 0:
            return None
        return {"date-parts": [[y]]}
    except (TypeError, ValueError):
        return None


def extract_doi(pub_ids: list[dict[str, Any]] | None) -> str | None:
    if not pub_ids:
        return None
    for item in pub_ids:
        t = non_empty_str(item.get("type"))
        value = non_empty_str(item.get("value"))
        if value and t and t.casefold() == "doi":
            return value
    return None


def map_pubtype(pubtype: dict[str, Any] | None, has_source_journal: bool) -> str:
    raw = non_empty_str((pubtype or {}).get("type"))
    if raw is None:
        return "journal-article" if has_source_journal else "other"
    return PUBTYPE_TO_CROSSREF.get(raw, "other")


def parse_person_name(person: dict[str, Any]) -> tuple[str | None, str | None]:
    family = non_empty_str(person.get("surname"))
    given = non_empty_str(person.get("forename"))
    if family:
        return family, given

    value = non_empty_str(person.get("value"))
    if value is None:
        return None, None

    if "," in value:
        left, right = value.split(",", 1)
        family = non_empty_str(left)
        given = non_empty_str(right)
        return family, given

    return value, None


def transform_persons_to_authors(persons: list[dict[str, Any]] | None) -> list[dict[str, Any]]:
    if not persons:
        return []

    authors: list[dict[str, Any]] = []
    for person in persons:
        p_type = non_empty_str(person.get("type"))
        if p_type != "author":
            continue

        family, given = parse_person_name(person)
        if family is None:
            continue

        author_obj: dict[str, Any] = {"family": family}
        if given:
            author_obj["given"] = given

        orcid = non_empty_str(person.get("orcid_link"))
        if orcid:
            author_obj["ORCID"] = orcid
            validated = person.get("orcid_validated")
            if isinstance(validated, bool):
                author_obj["authenticated-orcid"] = validated

        affiliations = person.get("affiliations") or []
        aff_list: list[dict[str, str]] = []
        for aff in affiliations:
            if isinstance(aff, dict):
                name = non_empty_str(aff.get("value") or aff.get("name"))
            else:
                name = non_empty_str(aff)
            if name:
                aff_list.append({"name": name})
        if aff_list:
            author_obj["affiliation"] = aff_list

        authors.append(author_obj)

    return authors


def collect_sources(record: dict[str, Any]) -> list[dict[str, Any]]:
    out: list[dict[str, Any]] = []
    for key in ("source_journal", "source_compilation", "source_other"):
        values = record.get(key) or []
        if isinstance(values, list):
            out.extend(v for v in values if isinstance(v, dict))
    return out


def transform_issn_type(src: dict[str, Any]) -> dict[str, str] | None:
    value = non_empty_str(src.get("source_id"))
    if value is None:
        return None

    sid_type = non_empty_str(src.get("source_id_type"))
    if sid_type is None or sid_type.casefold() != "issn":
        return None

    raw = non_empty_str(src.get("source_id_type_value"))
    if raw:
        r = raw.casefold()
        if "print" in r:
            return {"value": value, "type": "pissn"}
        if "electronic" in r or "online" in r:
            return {"value": value, "type": "eissn"}
        if "linking" in r:
            return {"value": value, "type": "lissn"}

    return {"value": value, "type": "pissn"}


def transform_abstracts(abstracts: list[dict[str, Any]] | None) -> str | None:
    if not abstracts:
        return None

    parts: list[str] = []
    for a in abstracts:
        if not isinstance(a, dict):
            continue
        text = non_empty_str(a.get("value"))
        if text is None:
            continue
        lang = non_empty_str(a.get("language"))
        if lang:
            parts.append(f"{text} ({lang})")
        else:
            parts.append(text)

    if not parts:
        return None
    return "\n\n".join(parts)


def transform_license(license_obj: dict[str, Any] | None) -> list[dict[str, Any]] | None:
    if not isinstance(license_obj, dict):
        return None

    url = non_empty_str(license_obj.get("link"))
    if not url:
        return None

    return [
        {
            "URL": url,
            "content-version": "unspecified",
            "delay-in-days": 0,
        }
    ]


def transform_record(record: dict[str, Any]) -> dict[str, Any]:
    work: dict[str, Any] = {}

    freidok_id = record.get("id")
    if freidok_id is not None:
        work["id"] = freidok_id

    doi = extract_doi(record.get("pub_ids"))
    if doi:
        work["DOI"] = doi

    url = non_empty_str(record.get("link"))
    if url:
        work["URL"] = url

    titles = record.get("titles") or []
    title_values = []
    for t in titles:
        if isinstance(t, dict):
            tv = non_empty_str(t.get("value"))
            if tv:
                title_values.append(tv)
    if title_values:
        work["title"] = title_values

    sources = collect_sources(record)
    has_source_journal = bool(record.get("source_journal"))
    work["type"] = map_pubtype(record.get("pubtype"), has_source_journal=has_source_journal)

    container_titles: list[str] = []
    issn_values: list[str] = []
    issn_types: list[dict[str, str]] = []

    for src in sources:
        ctitle = non_empty_str(src.get("title"))
        if ctitle and ctitle not in container_titles:
            container_titles.append(ctitle)

        it = transform_issn_type(src)
        if it:
            if it["value"] not in issn_values:
                issn_values.append(it["value"])
            if it not in issn_types:
                issn_types.append(it)

    if container_titles:
        work["container-title"] = container_titles
    if issn_values:
        work["ISSN"] = issn_values
    if issn_types:
        work["issn-type"] = issn_types

    first_source = sources[0] if sources else {}
    for src_field, out_field in [("volume", "volume"), ("issue", "issue"), ("page", "page")]:
        val = non_empty_str(first_source.get(src_field))
        if val:
            work[out_field] = val

    publisher = non_empty_str((record.get("publisher") or {}).get("value"))
    if not publisher:
        publisher = non_empty_str(first_source.get("publisher"))
    if publisher:
        work["publisher"] = publisher

    publisher_location = non_empty_str((record.get("publisher") or {}).get("place"))
    if not publisher_location:
        publisher_location = non_empty_str(first_source.get("place"))
    if publisher_location:
        work["publisher-location"] = publisher_location

    year = (record.get("publication_year") or {}).get("value")
    issued = to_partial_date_from_year(year)
    if issued:
        work["issued"] = issued

    submitted_raw = (((record.get("system_time") or {}).get("date_submitted") or {}).get("value"))
    issued_raw = (((record.get("system_time") or {}).get("date_issued") or {}).get("value"))

    created_dt = parse_date_ddmmyyyy_hhmm(submitted_raw) if submitted_raw else None
    deposited_dt = parse_date_ddmmyyyy_hhmm(issued_raw) if issued_raw else None

    if created_dt:
        work["created"] = to_crossref_date(created_dt)
    if deposited_dt:
        work["deposited"] = to_crossref_date(deposited_dt)

    authors = transform_persons_to_authors(record.get("persons"))
    if authors:
        work["author"] = authors

    abstract = transform_abstracts(record.get("abstracts"))
    if abstract:
        work["abstract"] = abstract

    lic = transform_license(record.get("license"))
    if lic:
        work["license"] = lic

    external_ids = record.get("external_system_ids") or []
    alt_ids: list[str] = []
    for e in external_ids:
        if isinstance(e, dict):
            val = non_empty_str(e.get("value"))
            if val:
                alt_ids.append(val)
        else:
            val = non_empty_str(e)
            if val:
                alt_ids.append(val)
    if alt_ids:
        work["alternative-id"] = alt_ids

    return work


def count_lines(path: Path) -> int:
    with path.open("r", encoding="utf-8") as f:
        return sum(1 for _ in f)


def transform_jsonl(input_path: Path, output_path: Path) -> dict[str, int]:
    total = count_lines(input_path)
    written = 0
    failed = 0

    with input_path.open("r", encoding="utf-8") as fin, output_path.open("w", encoding="utf-8") as fout:
        for line in tqdm(fin, total=total, desc="Transform FreiDok -> Crossref", unit="rec"):
            line = line.strip()
            if not line:
                continue
            try:
                record = json.loads(line)
                work = transform_record(record)
                fout.write(json.dumps(work, ensure_ascii=False) + "\n")
                written += 1
            except Exception:
                failed += 1

    return {"total": total, "written": written, "failed": failed}


def build_default_output_path(input_path: Path) -> Path:
    return input_path.with_name(f"{input_path.stem}-crossref{input_path.suffix}")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Transform FreiDok JSONL to Crossref Work subset JSONL")
    parser.add_argument(
        "-i",
        "--input",
        type=Path,
        default=Path("data/freidok_data/freidok_full_dump.jsonl"),
    )
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        default=None,
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    input_path: Path = args.input
    output_path: Path = args.output if args.output else build_default_output_path(input_path)

    stats = transform_jsonl(input_path=input_path, output_path=output_path)
    result = {
        "input": str(input_path),
        "output": str(output_path),
        "records_total": stats["total"],
        "records_written": stats["written"],
        "records_failed": stats["failed"],
    }
    result


if __name__ == "__main__":
    main()