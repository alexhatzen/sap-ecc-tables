---
table_name: TCURX
module: BASIS
short_description: "Decimal Places in Currencies"
source_url: https://leanx.eu/en/sap/table/tcurx.html
scraped_date: 2026-07-27
field_count: 2
key_field_count: 1
fk_relationship_count: 0
---

# TCURX — Decimal Places in Currencies

## Overview
TCURX (Decimal Places in Currencies) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link TCURX to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| CURRKEY | Y | SYCURR |  | CUKY | 5 | 0 | Currency Key |
| CURRDEC |  | CURRDEC |  | INT1 | 3 | 0 | Number of decimal places |

## Foreign Key Relationships

No foreign key relationships documented on the source page.

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/tcurx.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
