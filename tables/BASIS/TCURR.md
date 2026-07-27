---
table_name: TCURR
module: BASIS
short_description: "Exchange Rates"
source_url: https://leanx.eu/en/sap/table/tcurr.html
scraped_date: 2026-07-27
field_count: 8
key_field_count: 5
fk_relationship_count: 7
---

# TCURR — Exchange Rates

## Overview
TCURR (Exchange Rates) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link TCURR to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| KURST | Y | KURST_CURR | TCURV | CHAR | 4 | 0 | Exchange Rate Type |
| FCURR | Y | FCURR_CURR | TCURC | CUKY | 5 | 0 | From currency |
| TCURR | Y | TCURR_CURR | TCURC | CUKY | 5 | 0 | To-currency |
| GDATU | Y | GDATU_INV |  | CHAR | 8 | 0 | Date As of Which the Exchange Rate Is Effective |
| UKURS |  | UKURS_CURR |  | DEC | 9 | 5 | Exchange Rate |
| FFACT |  | FFACT_CURR |  | DEC | 9 | 0 | Ratio for the "From" Currency Units |
| TFACT |  | TFACT_CURR |  | DEC | 9 | 0 | Ratio for the "To" Currency Units |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| FCURR | TCURR | MANDT | TCURC | MANDT |
| FCURR | TCURR | FCURR | TCURC | WAERS |
| KURST | TCURR | KURST | TCURV | KURST |
| KURST | TCURR | MANDT | TCURV | MANDT |
| MANDT | TCURR | MANDT | T000 | MANDT |
| TCURR | TCURR | MANDT | TCURC | MANDT |
| TCURR | TCURR | TCURR | TCURC | WAERS |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/tcurr.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
