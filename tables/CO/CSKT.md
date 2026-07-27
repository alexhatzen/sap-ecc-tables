---
table_name: CSKT
module: CO
short_description: "Cost Center Texts"
source_url: https://leanx.eu/en/sap/table/cskt.html
scraped_date: 2026-07-27
field_count: 8
key_field_count: 5
fk_relationship_count: 8
---

# CSKT — Cost Center Texts

## Overview
CSKT (Cost Center Texts) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link CSKT to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| SPRAS | Y | SPRAS | T002 | LANG | 1 | 0 | Language Key |
| KOKRS | Y | KOKRS | TKA01 | CHAR | 4 | 0 | Controlling Area |
| KOSTL | Y | KOSTL | CSKS | CHAR | 10 | 0 | Cost Center |
| DATBI | Y | DATBI |  | DATS | 8 | 0 | Valid To Date |
| KTEXT |  | KTEXT |  | CHAR | 20 | 0 | General Name |
| LTEXT |  | KLTXT |  | CHAR | 40 | 0 | Description |
| MCTXT |  | MCDS3 |  | CHAR | 20 | 0 | Search term for matchcode use |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| KOKRS | CSKT | MANDT | TKA01 | MANDT |
| KOKRS | CSKT | KOKRS | TKA01 | KOKRS |
| KOSTL | CSKT | MANDT | CSKS | MANDT |
| KOSTL | CSKT | KOKRS | CSKS | KOKRS |
| KOSTL | CSKT | KOSTL | CSKS | KOSTL |
| KOSTL | CSKT | DATBI | CSKS | DATBI |
| MANDT | CSKT | MANDT | T000 | MANDT |
| SPRAS | CSKT | SPRAS | T002 | SPRAS |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/cskt.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
