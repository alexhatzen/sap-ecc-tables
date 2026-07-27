# sap-ecc-tables

A curated, LLM-friendly markdown library documenting the structure of the most
important/commonly-referenced SAP ECC / S4HANA tables: field lists (name, data
element, check table, data type, length, decimals, key flag, description) and
foreign key relationships.

## Why curated, not exhaustive

SAP ECC has 90,000+ tables in total, and the primary source used here
([leanx.eu](https://leanx.eu/sap/table/search/)) does not expose a browsable
index of them — its table pages are only reachable via a live JS search box,
not a static sitemap. There is no practical way to enumerate "all" tables from
that source, and a literal 90k-file dump would be mostly obscure
cluster/customizing tables with little query value anyway. Instead this repo
documents a curated core of ~250 tables spanning the modules people and LLMs
actually query in practice: BASIS/cross-application, FI, CO, MM, SD, PP, PM,
QM, WM, HR, PS.

## Layout

```
tables/{MODULE}/{TABLENAME}.md   one file per table, grouped by module
data/tables_master_list.csv      the curated table list that drives scraping
scripts/scrape_tables.py         scraper: leanx.eu -> markdown
scripts/build_index.py           regenerates INDEX.md from file frontmatter (no network)
logs/scrape_failures.csv         any tables that failed to fetch/parse, with reason
INDEX.md                         generated: full table list grouped by module
```

## Per-table file format

Each file has YAML frontmatter (`table_name`, `module`, `short_description`,
`source_url`, `scraped_date`, `field_count`, `key_field_count`,
`fk_relationship_count`) followed by an overview, a `## Fields` table, and a
`## Foreign Key Relationships` table. Consistent headers make the whole corpus
grep/full-text-search friendly.

**Not available from the source, intentionally omitted:** delivery class,
table type, and module/package metadata are not exposed by leanx.eu table
pages. `module` in the frontmatter comes from our own curated master list, not
from the source.

## Data model / use-case advisor skill

`.claude/skills/sap-data-model/` is a Claude Code skill: ask "which tables and fields do
I need for [business use case]" or "how do I connect X to Y" and it will identify the
relevant tables in this library, the specific columns needed, and the join keys —
including standard header/item/document-flow join patterns (e.g. `VBAK.VBELN =
VBAP.VBELN`) that aren't captured in the per-table "Foreign Key Relationships" sections,
since those only record check-table validations.

## Extending the library

1. Add a row to `data/tables_master_list.csv` (`table_name,module,tier,notes`).
2. `source venv/bin/activate && python scripts/scrape_tables.py --tables YOURTABLE`
3. `python scripts/build_index.py` to refresh `INDEX.md`.

The scraper is resumable and safe to interrupt — it skips any table whose
output file already exists unless `--force` is passed. See
`python scripts/scrape_tables.py --help` for all options.

## Setup

```
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Attribution & limitations

Data scraped from [leanx.eu](https://leanx.eu), an independent third-party SAP
reference resource not officially affiliated with SAP SE. Verify against
official SAP documentation (transaction SE11/SE16) before relying on this for
production decisions.
