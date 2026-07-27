---
table_name: JEST
module: PP
short_description: "Individual Object Status"
source_url: https://leanx.eu/en/sap/table/jest.html
scraped_date: 2026-07-27
field_count: 5
key_field_count: 3
fk_relationship_count: 3
---

# JEST — Individual Object Status

## Overview
JEST (Individual Object Status) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link JEST to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| OBJNR | Y | J_OBJNR | ONR00 | CHAR | 22 | 0 | Object number |
| STAT | Y | J_STATUS |  | CHAR | 5 | 0 | Object status |
| INACT |  | J_INACT |  | CHAR | 1 | 0 | Indicator: Status Is Inactive |
| CHGNR |  | J_CHGNR |  | NUMC | 3 | 0 | Change number |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| MANDT | JEST | MANDT | T000 | MANDT |
| OBJNR | JEST | MANDT | ONR00 | MANDT |
| OBJNR | JEST | OBJNR | ONR00 | OBJNR |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/jest.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
