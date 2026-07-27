---
table_name: MAKT
module: MM
short_description: "Material Descriptions"
source_url: https://leanx.eu/en/sap/table/makt.html
scraped_date: 2026-07-27
field_count: 5
key_field_count: 3
fk_relationship_count: 4
---

# MAKT — Material Descriptions

## Overview
MAKT (Material Descriptions) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link MAKT to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| MATNR | Y | MATNR | MARA | CHAR | 18 | 0 | Material Number |
| SPRAS | Y | SPRAS | T002 | LANG | 1 | 0 | Language Key |
| MAKTX |  | MAKTX |  | CHAR | 40 | 0 | Material Description (Short Text) |
| MAKTG |  | MAKTG |  | CHAR | 40 | 0 | Material description in upper case for matchcodes |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| MANDT | MAKT | MANDT | T000 | MANDT |
| MATNR | MAKT | MANDT | MARA | MANDT |
| MATNR | MAKT | MATNR | MARA | MATNR |
| SPRAS | MAKT | SPRAS | T002 | SPRAS |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/makt.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
