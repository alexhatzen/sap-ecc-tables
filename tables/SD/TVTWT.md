---
table_name: TVTWT
module: SD
short_description: "Organizational Unit: Distribution Channels: Texts"
source_url: https://leanx.eu/en/sap/table/tvtwt.html
scraped_date: 2026-07-27
field_count: 4
key_field_count: 3
fk_relationship_count: 3
---

# TVTWT — Organizational Unit: Distribution Channels: Texts

## Overview
TVTWT (Organizational Unit: Distribution Channels: Texts) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link TVTWT to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT |  | CLNT | 3 | 0 | Client |
| SPRAS | Y | SPRAS | T002 | LANG | 1 | 0 | Language Key |
| VTWEG | Y | VTWEG | TVTW | CHAR | 2 | 0 | Distribution Channel |
| VTEXT |  | VTXTK |  | CHAR | 20 | 0 | Name |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| SPRAS | TVTWT | SPRAS | T002 | SPRAS |
| VTWEG | TVTWT | MANDT | TVTW | MANDT |
| VTWEG | TVTWT | VTWEG | TVTW | VTWEG |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/tvtwt.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
