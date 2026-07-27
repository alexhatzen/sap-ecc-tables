---
table_name: IFLOTX
module: PM
short_description: "Functional Location: Short Texts"
source_url: https://leanx.eu/en/sap/table/iflotx.html
scraped_date: 2026-07-27
field_count: 7
key_field_count: 3
fk_relationship_count: 4
---

# IFLOTX — Functional Location: Short Texts

## Overview
IFLOTX (Functional Location: Short Texts) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link IFLOTX to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| TPLNR | Y | TPLNR | IFLOT | CHAR | 30 | 0 | Functional Location |
| SPRAS | Y | SPRAS | T002 | LANG | 1 | 0 | Language Key |
| PLTXT |  | PLTXT |  | CHAR | 40 | 0 | Description of functional location |
| KZLTX |  | ILOM_KZLTX |  | CHAR | 1 | 0 | Indicator: Long text exists |
| KZMLA |  | KZMLA |  | CHAR | 1 | 0 | Primary language indicator for text segment |
| PLTXU |  | ILOM_PLTXU |  | CHAR | 40 | 0 | Description of functional location in capital letters |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| MANDT | IFLOTX | MANDT | T000 | MANDT |
| SPRAS | IFLOTX | SPRAS | T002 | SPRAS |
| TPLNR | IFLOTX | MANDT | IFLOT | MANDT |
| TPLNR | IFLOTX | TPLNR | IFLOT | TPLNR |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/iflotx.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
