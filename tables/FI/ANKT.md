---
table_name: ANKT
module: FI
short_description: "Asset classes: Description"
source_url: https://leanx.eu/en/sap/table/ankt.html
scraped_date: 2026-07-27
field_count: 8
key_field_count: 3
fk_relationship_count: 3
---

# ANKT — Asset classes: Description

## Overview
ANKT (Asset classes: Description) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link ANKT to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT |  | CLNT | 3 | 0 | Client |
| SPRAS | Y | SPRAS | T002 | LANG | 1 | 0 | Language Key |
| ANLKL | Y | ANLKL | ANKA | CHAR | 8 | 0 | Asset Class |
| TXK20 |  | TXT20_ANKT |  | CHAR | 20 | 0 | Short Text for Asset Class Name |
| TXK50 |  | TXT50_ANKT |  | CHAR | 50 | 0 | Asset class description |
| TXT50 |  | TXA50_ANLT |  | CHAR | 50 | 0 | Asset description |
| TXA50 |  | TXA50_ANLT |  | CHAR | 50 | 0 | Asset description |
| XLTXID |  | XLTXID |  | CHAR | 1 | 0 | Indicator: Long text active |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| ANLKL | ANKT | MANDT | ANKA | MANDT |
| ANLKL | ANKT | ANLKL | ANKA | ANLKL |
| SPRAS | ANKT | SPRAS | T002 | SPRAS |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/ankt.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
