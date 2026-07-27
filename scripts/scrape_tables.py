#!/usr/bin/env python3
"""Scrape SAP table structures from leanx.eu and write one markdown file per table.

Usage:
    python scripts/scrape_tables.py --input data/tables_master_list.csv --output-dir tables/
    python scripts/scrape_tables.py --tables MARA,VBAK,BKPF   # pilot subset
    python scripts/scrape_tables.py --limit 30
    python scripts/scrape_tables.py --force                  # re-fetch even if file exists
"""
import argparse
import csv
import random
import sys
import time
from datetime import date
from pathlib import Path

import requests
from bs4 import BeautifulSoup
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

BASE_URL = "https://leanx.eu/en/sap/table/{}.html"
USER_AGENT = (
    "sap-ecc-tables-doc-bot/1.0 (+contact: alex.hatzen@gmail.com; "
    "building an educational/documentation dataset; respects robots.txt)"
)


def make_session() -> requests.Session:
    session = requests.Session()
    retry = Retry(
        total=3,
        backoff_factor=1,
        status_forcelist=[429, 500, 502, 503, 504],
        allowed_methods=["GET"],
    )
    adapter = HTTPAdapter(max_retries=retry)
    session.mount("https://", adapter)
    session.mount("http://", adapter)
    session.headers.update({"User-Agent": USER_AGENT})
    return session


def clean_text(node) -> str:
    if node is None:
        return ""
    return " ".join(node.get_text(" ", strip=True).split())


def find_section_table(soup: BeautifulSoup, heading_substring: str):
    """Find the <table> that immediately follows an h2/h3 heading containing heading_substring."""
    heading_substring = heading_substring.lower()
    for tag in soup.find_all(["h2", "h3"]):
        text = tag.get_text(" ", strip=True).lower()
        if heading_substring in text:
            return tag.find_next("table")
    return None


def parse_fields_table(table) -> list[dict]:
    fields = []
    if table is None:
        return fields
    tbody = table.find("tbody") or table
    for tr in tbody.find_all("tr", recursive=False):
        row_id = tr.get("id", "")
        if row_id.startswith("collapse-"):
            continue
        classes = tr.get("class") or []
        is_key = "bg-blue-50" in classes
        tds = tr.find_all("td", recursive=False)
        if len(tds) < 6:
            continue
        # Columns: Field, Data element, Checktable, Datatype, Length, Decimals, [Possible values]
        name_cell = tds[0]
        divs = name_cell.find_all("div")
        field_name = clean_text(divs[0]) if divs else clean_text(name_cell)
        field_desc = clean_text(divs[1]) if len(divs) > 1 else ""
        if not field_name:
            continue
        data_element = clean_text(tds[1])
        check_anchor = tds[2].find("a")
        check_table = clean_text(check_anchor) if check_anchor else clean_text(tds[2])
        datatype_divs = tds[3].find_all("div")
        datatype = clean_text(datatype_divs[0]) if datatype_divs else clean_text(tds[3])
        length = clean_text(tds[4])
        decimals = clean_text(tds[5])
        fields.append(
            {
                "name": field_name,
                "key": "Y" if is_key else "",
                "data_element": data_element,
                "check_table": check_table,
                "datatype": datatype,
                "length": length,
                "decimals": decimals,
                "description": field_desc,
            }
        )
    return fields


def parse_fk_table(table) -> list[dict]:
    """Columns on source page: Table, Field, Foreign key table, Foreign key field,
    Check table, Check field. The leading "Table" column always repeats the current
    table name, so it is dropped here."""
    fks = []
    if table is None:
        return fks
    tbody = table.find("tbody") or table
    for tr in tbody.find_all("tr", recursive=False):
        tds = tr.find_all("td", recursive=False)
        if len(tds) < 6:
            continue
        check_table_cell = tds[4]
        anchor = check_table_cell.find("a")
        check_table = clean_text(anchor) if anchor else clean_text(check_table_cell)
        fks.append(
            {
                "field": clean_text(tds[1]),
                "fk_table": clean_text(tds[2]),
                "fk_field": clean_text(tds[3]),
                "check_table": check_table,
                "check_field": clean_text(tds[5]),
            }
        )
    return fks


def parse_table_page(html: str, table_name: str) -> dict:
    soup = BeautifulSoup(html, "lxml")
    h1 = soup.find("h1")
    h2 = soup.find("h2")
    short_description = clean_text(h2) if h2 else ""

    # Only collect <p> tags between the h2 (short description) and the first h3
    # (start of the fields table section) - a naive whole-document <p> scan picks
    # up unrelated site footer text ("(c) LeanX - Powered by...") on any table
    # page that lacks a table-specific description paragraph.
    overview_parts = []
    in_overview = False
    for tag in soup.find_all(["h2", "h3", "p"]):
        if tag.name == "h2":
            in_overview = True
            continue
        if tag.name == "h3":
            if in_overview:
                break
            continue
        if in_overview:
            text = clean_text(tag)
            if text:
                overview_parts.append(text)
    overview = "\n\n".join(overview_parts) if overview_parts else ""

    fields_table = find_section_table(soup, "field")
    fk_table = find_section_table(soup, "foreign key")

    fields = parse_fields_table(fields_table)
    fks = parse_fk_table(fk_table)

    if not fields:
        raise ValueError("no fields parsed - page structure may differ from expected template")

    return {
        "short_description": short_description or table_name,
        "overview": overview,
        "fields": fields,
        "foreign_keys": fks,
    }


def yaml_quote(value: str) -> str:
    """Double-quote a scalar for safe embedding in YAML frontmatter."""
    return '"' + value.replace("\\", "\\\\").replace('"', '\\"') + '"'


def render_markdown(table_name: str, module: str, source_url: str, parsed: dict) -> str:
    scraped_date = date.today().isoformat()
    fields = parsed["fields"]
    fks = parsed["foreign_keys"]
    key_count = sum(1 for f in fields if f["key"] == "Y")

    lines = []
    lines.append("---")
    lines.append(f"table_name: {table_name}")
    lines.append(f"module: {module}")
    lines.append(f"short_description: {yaml_quote(parsed['short_description'])}")
    lines.append(f"source_url: {source_url}")
    lines.append(f"scraped_date: {scraped_date}")
    lines.append(f"field_count: {len(fields)}")
    lines.append(f"key_field_count: {key_count}")
    lines.append(f"fk_relationship_count: {len(fks)}")
    lines.append("---")
    lines.append("")
    lines.append(f"# {table_name} — {parsed['short_description']}")
    lines.append("")
    lines.append("## Overview")
    lines.append(parsed["overview"] or "No overview text available from source.")
    lines.append("")
    lines.append("## Fields")
    lines.append("")
    lines.append("| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |")
    lines.append("|---|---|---|---|---|---|---|---|")
    for f in fields:
        lines.append(
            f"| {f['name']} | {f['key']} | {f['data_element']} | {f['check_table']} | "
            f"{f['datatype']} | {f['length']} | {f['decimals']} | {f['description']} |"
        )
    lines.append("")
    lines.append("## Foreign Key Relationships")
    lines.append("")
    if fks:
        lines.append("| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |")
        lines.append("|---|---|---|---|---|")
        for fk in fks:
            lines.append(
                f"| {fk['field']} | {fk['fk_table']} | {fk['fk_field']} | "
                f"{fk['check_table']} | {fk['check_field']} |"
            )
    else:
        lines.append("No foreign key relationships documented on the source page.")
    lines.append("")
    lines.append("## Source")
    lines.append(
        f"Scraped from [leanx.eu]({source_url}) on {scraped_date}. "
        "leanx.eu is an independent third-party SAP reference resource, not officially "
        "affiliated with SAP SE. Delivery class and table type are not exposed by this "
        "source and are intentionally omitted. Verify against official SAP documentation "
        "before relying on this for production use."
    )
    lines.append("")
    return "\n".join(lines)


def load_master_list(path: Path) -> list[dict]:
    with path.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def log_failure(log_path: Path, table_name: str, module: str, http_status, error_type: str, message: str):
    log_path.parent.mkdir(parents=True, exist_ok=True)
    is_new = not log_path.exists()
    with log_path.open("a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if is_new:
            writer.writerow(["table_name", "module", "http_status", "error_type", "message", "timestamp"])
        writer.writerow([table_name, module, http_status or "", error_type, message, time.strftime("%Y-%m-%dT%H:%M:%S")])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", default="data/tables_master_list.csv")
    parser.add_argument("--output-dir", default="tables")
    parser.add_argument("--force", action="store_true", help="Re-fetch even if output file already exists")
    parser.add_argument("--limit", type=int, default=None, help="Only process the first N rows")
    parser.add_argument("--tables", default=None, help="Comma-separated table names to restrict to (pilot runs)")
    parser.add_argument("--delay-min", type=float, default=0.5)
    parser.add_argument("--delay-max", type=float, default=1.5)
    parser.add_argument("--log-file", default="logs/scrape_failures.csv")
    args = parser.parse_args()

    rows = load_master_list(Path(args.input))

    if args.tables:
        wanted = {t.strip().upper() for t in args.tables.split(",")}
        rows = [r for r in rows if r["table_name"].strip().upper() in wanted]

    if args.limit:
        rows = rows[: args.limit]

    session = make_session()
    output_dir = Path(args.output_dir)
    log_path = Path(args.log_file)

    succeeded = skipped = failed = 0

    for row in rows:
        table_name = row["table_name"].strip()
        module = row["module"].strip()
        target_path = output_dir / module / f"{table_name}.md"

        if target_path.exists() and not args.force:
            skipped += 1
            continue

        url = BASE_URL.format(table_name.lower())
        try:
            resp = session.get(url, timeout=15)
        except requests.RequestException as e:
            print(f"[FAIL] {table_name}: request error {e}")
            log_failure(log_path, table_name, module, None, "request_error", str(e))
            failed += 1
            time.sleep(random.uniform(args.delay_min, args.delay_max))
            continue

        if resp.status_code == 404:
            print(f"[FAIL] {table_name}: 404 not found ({url})")
            log_failure(log_path, table_name, module, 404, "not_found", url)
            failed += 1
            time.sleep(random.uniform(args.delay_min, args.delay_max))
            continue

        if resp.status_code != 200:
            print(f"[FAIL] {table_name}: HTTP {resp.status_code}")
            log_failure(log_path, table_name, module, resp.status_code, "http_error", resp.text[:200])
            failed += 1
            time.sleep(random.uniform(args.delay_min, args.delay_max))
            continue

        try:
            parsed = parse_table_page(resp.text, table_name)
            markdown = render_markdown(table_name, module, url, parsed)
        except Exception as e:
            print(f"[FAIL] {table_name}: parse error {e}")
            log_failure(log_path, table_name, module, resp.status_code, "parse_error", str(e))
            failed += 1
            time.sleep(random.uniform(args.delay_min, args.delay_max))
            continue

        target_path.parent.mkdir(parents=True, exist_ok=True)
        target_path.write_text(markdown, encoding="utf-8")
        print(f"[OK]   {table_name} -> {target_path} ({len(parsed['fields'])} fields, {len(parsed['foreign_keys'])} FKs)")
        succeeded += 1

        time.sleep(random.uniform(args.delay_min, args.delay_max))

    print(f"\nDone. succeeded={succeeded} skipped={skipped} failed={failed} total={len(rows)}")
    if failed:
        print(f"See {log_path} for details.")


if __name__ == "__main__":
    sys.exit(main())
