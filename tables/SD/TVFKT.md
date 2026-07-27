---
table_name: TVFKT
module: SD
short_description: "Billing: Document Types: Texts"
source_url: https://leanx.eu/en/sap/table/tvfkt.html
scraped_date: 2026-07-27
field_count: 4
key_field_count: 3
fk_relationship_count: 3
---

# TVFKT — Billing: Document Types: Texts

## Overview
TVFKT (Billing: Document Types: Texts) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link TVFKT to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT |  | CLNT | 3 | 0 | Client |
| SPRAS | Y | SPRAS | T002 | LANG | 1 | 0 | Language Key |
| FKART | Y | FKART | TVFK | CHAR | 4 | 0 | Billing Type |
| VTEXT |  | BEZEI20 |  | CHAR | 20 | 0 | Description |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| FKART | TVFKT | MANDT | TVFK | MANDT |
| FKART | TVFKT | FKART | TVFK | FKART |
| SPRAS | TVFKT | SPRAS | T002 | SPRAS |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/tvfkt.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
