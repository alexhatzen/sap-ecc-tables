# CLAUDE.md

This repo is a static reference dataset, not an application — no build, lint,
or test commands apply.

## What this is

A curated markdown library of SAP ECC/S4HANA table structures (fields, types,
keys, foreign keys), one file per table under `tables/{MODULE}/{TABLE}.md`.
~250 tables covering the most commonly-referenced tables across BASIS, FI, CO,
MM, SD, PP, PM, QM, WM, HR, PS. See `README.md` for the full rationale on why
this is curated rather than exhaustive (SAP ECC has 90k+ tables total; the
source site has no browsable index to enumerate them from).

## Conventions

- Path: `tables/{MODULE}/{TABLENAME}.md`, `MODULE` uppercase matching
  `data/tables_master_list.csv`.
- Every file has YAML frontmatter: `table_name, module, short_description,
  source_url, scraped_date, field_count, key_field_count,
  fk_relationship_count`.
- `delivery class` / `table type` / SAP package are **not available** from the
  source (leanx.eu) and are intentionally absent — this is expected, not a
  scraper bug.
- `module` in frontmatter is our own classification (from the master list),
  not something scraped from the source.

## Extending

Add rows to `data/tables_master_list.csv`, then run
`scripts/scrape_tables.py`. It's resumable (skips existing output files unless
`--force`) and rate-limited/polite toward leanx.eu. Rebuild `INDEX.md` with
`scripts/build_index.py` (offline, reads frontmatter only).

## Skills

`.claude/skills/sap-data-model/` — given a business use case, identifies which tables
and columns from this library are needed and explains how to join them (header/item/flow
key conventions, not just the scraped FK check-table data). Its
`references/business-process-map.md` encodes standard SAP join patterns (O2C, P2P, R2R,
production, PM, QM, WM, HR) that aren't derivable from the scraped FK sections alone.

## Known source quirks (scripts/scrape_tables.py handles these)

- Foreign-key table rows are one-row-per-join-key-column, so composite check
  tables produce 2+ rows per logical FK relationship — this is faithful to the
  source, not a dedup bug.
- The fields table has hidden `<tr id="collapse-N">` rows nested inside it for
  "possible values" popovers; these are skipped during parsing.
