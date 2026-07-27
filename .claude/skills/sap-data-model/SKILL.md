---
name: sap-data-model
description: Use when the user asks which SAP tables and fields are needed to build a specific business use case, report, or integration, or how to join/connect SAP (ECC/S4HANA) tables into a data model. Works against the curated table library in tables/{MODULE}/*.md and INDEX.md in this repo. Trigger phrases — "what tables do I need for...", "which fields do I need...", "how do I connect/join X to Y", "build a data model for...", "data model for order-to-cash/procure-to-pay/production/plant maintenance/...".
---

# SAP Data Model Advisor

Given a business use case (a report, dashboard, integration, or analysis someone wants
to build), identify the SAP tables and specific columns required, and explain how those
tables connect into a data model.

## Method

1. **Clarify the use case if it's vague.** Ask what the end output is — which metrics or
   dimensions, which business process (order-to-cash, procure-to-pay, record-to-report,
   production, plant maintenance, quality, warehouse, HR), what granularity (header level
   vs. line-item level). Skip this step if the request is already concrete.

2. **Map to a business process.** Read `references/business-process-map.md` in this skill
   directory for the canonical core-table chain of the relevant process. That map captures
   join patterns that are NOT visible in this repo's scraped "Foreign Key Relationships"
   sections — those only capture check-table validations (e.g. `MTART → T134`), not
   header/item/document-flow joins (e.g. `VBAK.VBELN = VBAP.VBELN`), which are standard SAP
   key-field conventions rather than ABAP Dictionary foreign keys.

3. **Find candidate tables in this repo.** Search `INDEX.md` and grep
   `tables/**/*.md` for keywords matching the use case's entities (customer, material,
   sales doc, PO, GL account, cost center, equipment, notification, etc.). If a table the
   use case needs isn't in this curated library, say so explicitly — don't invent field
   data. Point to `README.md`'s extend instructions instead: add a row to
   `data/tables_master_list.csv`, then `scripts/scrape_tables.py --tables TABLENAME`.

4. **Read the identified tables' `.md` files** and extract only the fields relevant to the
   use case, not the full field list. For each table capture: its role (header / item /
   master / config-lookup / text / flow), its key fields (marked `Y` in the Key column),
   and the specific non-key fields the use case actually needs.

5. **Determine the join keys between every pair of tables in the model:**
   - Prefer the table's own `## Foreign Key Relationships` section when the join is a
     check-table lookup (a field validated against a domain/config table).
   - For document header/item/flow joins — the majority of real data models — use the
     standard SAP key-field convention: shared leading key fields. Common examples:
     `MANDT+VBELN` (VBAK↔VBAP↔VBEP), `MANDT+BUKRS+BELNR+GJAHR` (BKPF↔BSEG),
     `MANDT+EBELN+EBELP` (EKKO↔EKPO↔EKET↔EKBE), `MANDT+MATNR(+WERKS)` (MARA↔MARC↔MARD↔MBEW).
     Full patterns per process are in the reference map. Before asserting a join, confirm
     the shared key field actually appears (same name) in both tables' field lists.
   - For tracing a document across process stages (sales order → delivery → billing,
     purchase requisition → PO → goods receipt), use the dedicated flow/history table if
     one exists (`VBFA` for SD, `EKBE` for MM) rather than inferring a direct join.

6. **Present the answer as:**
   - A table: `Table | Role | Key columns needed | Joins to`.
   - A short narrative, or a small diagram (ASCII or a mermaid `flowchart`/`erDiagram`),
     showing how the tables connect for this specific use case. Don't include tables or
     fields the use case doesn't need.
   - Any gaps: missing tables, or attributes that exist on the real SAP table but aren't
     captured by this source (e.g. delivery class, table type — see `CLAUDE.md`).

Keep the answer scoped to what the use case actually needs. The goal is to save someone
from reading a dozen full table files, not to reproduce them.
