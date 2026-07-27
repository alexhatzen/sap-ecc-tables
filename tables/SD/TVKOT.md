---
table_name: TVKOT
module: SD
short_description: "Organizational Unit: Sales Organizations: Texts"
source_url: https://leanx.eu/en/sap/table/tvkot.html
scraped_date: 2026-07-27
field_count: 4
key_field_count: 3
fk_relationship_count: 3
---

# TVKOT — Organizational Unit: Sales Organizations: Texts

## Overview
TVKOT (Organizational Unit: Sales Organizations: Texts) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link TVKOT to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT |  | CLNT | 3 | 0 | Client |
| SPRAS | Y | SPRAS | T002 | LANG | 1 | 0 | Language Key |
| VKORG | Y | VKORG | TVKO | CHAR | 4 | 0 | Sales Organization |
| VTEXT |  | VTXTK |  | CHAR | 20 | 0 | Name |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| SPRAS | TVKOT | SPRAS | T002 | SPRAS |
| VKORG | TVKOT | MANDT | TVKO | MANDT |
| VKORG | TVKOT | VKORG | TVKO | VKORG |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/tvkot.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
