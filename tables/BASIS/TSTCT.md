---
table_name: TSTCT
module: BASIS
short_description: "Transaction Code Texts"
source_url: https://leanx.eu/en/sap/table/tstct.html
scraped_date: 2026-07-27
field_count: 3
key_field_count: 2
fk_relationship_count: 2
---

# TSTCT — Transaction Code Texts

## Overview
TSTCT (Transaction Code Texts) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link TSTCT to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| SPRSL | Y | SPRAS | T002 | LANG | 1 | 0 | Language Key |
| TCODE | Y | TCODE | TSTC | CHAR | 20 | 0 | Transaction Code |
| TTEXT |  | TTEXT_STCT |  | CHAR | 36 | 0 | Transaction Text |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| SPRSL | TSTCT | SPRSL | T002 | SPRAS |
| TCODE | TSTCT | TCODE | TSTC | TCODE |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/tstct.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
