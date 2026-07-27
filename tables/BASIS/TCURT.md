---
table_name: TCURT
module: BASIS
short_description: "Currency Code Names"
source_url: https://leanx.eu/en/sap/table/tcurt.html
scraped_date: 2026-07-27
field_count: 5
key_field_count: 3
fk_relationship_count: 4
---

# TCURT — Currency Code Names

## Overview
TCURT (Currency Code Names) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link TCURT to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| SPRAS | Y | SPRAS | T002 | LANG | 1 | 0 | Language Key |
| WAERS | Y | WAERS_CURC | TCURC | CUKY | 5 | 0 | Currency Key |
| LTEXT |  | LTEXT |  | CHAR | 40 | 0 | Long Text |
| KTEXT |  | KTEXT_CURT |  | CHAR | 15 | 0 | Short text |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| MANDT | TCURT | MANDT | T000 | MANDT |
| SPRAS | TCURT | SPRAS | T002 | SPRAS |
| WAERS | TCURT | MANDT | TCURC | MANDT |
| WAERS | TCURT | WAERS | TCURC | WAERS |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/tcurt.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
