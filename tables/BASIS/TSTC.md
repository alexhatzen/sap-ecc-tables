---
table_name: TSTC
module: BASIS
short_description: "SAP Transaction Codes"
source_url: https://leanx.eu/en/sap/table/tstc.html
scraped_date: 2026-07-27
field_count: 6
key_field_count: 1
fk_relationship_count: 0
---

# TSTC — SAP Transaction Codes

## Overview
TSTC (SAP Transaction Codes) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link TSTC to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| TCODE | Y | TCODE |  | CHAR | 20 | 0 | Transaction Code |
| PGMNA |  | PROGRAM_ID |  | CHAR | 40 | 0 | Program Name |
| DYPNO |  | DYNPRONR |  | NUMC | 4 | 0 | Screen number |
| MENUE |  | SYCHAR05 |  | CHAR | 5 | 0 | CHAR05 data element for SYST |
| CINFO |  | SYHEX01 |  | RAW | 1 | 0 | HEX01 data element for SYST |
| ARBGB |  | MSGID |  | CHAR | 20 | 0 | Message identification |

## Foreign Key Relationships

No foreign key relationships documented on the source page.

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/tstc.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
