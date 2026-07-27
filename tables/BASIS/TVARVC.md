---
table_name: TVARVC
module: BASIS
short_description: "Table of Variant Variables (Client-Specific)"
source_url: https://leanx.eu/en/sap/table/tvarvc.html
scraped_date: 2026-07-27
field_count: 9
key_field_count: 4
fk_relationship_count: 0
---

# TVARVC — Table of Variant Variables (Client-Specific)

## Overview
TVARVC (Table of Variant Variables (Client-Specific)) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link TVARVC to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | SYMANDT |  | CLNT | 3 | 0 | Client ID |
| NAME | Y | RVARI_VNAM |  | CHAR | 30 | 0 | ABAP: Name of Variant Variable |
| TYPE | Y | RSSCR_KIND |  | CHAR | 1 | 0 | ABAP: Type of selection |
| NUMB | Y | TVARV_NUMB |  | NUMC | 4 | 0 | ABAP: Current selection number |
| SIGN |  | TVARV_SIGN |  | CHAR | 1 | 0 | ABAP: ID: I/E (include/exclude values) |
| OPTI |  | TVARV_OPTI |  | CHAR | 2 | 0 | ABAP: Selection option (EQ/BT/CP/...) |
| LOW |  | TVARV_LOW |  | CHAR | 255 | 0 | Low Field TVARV |
| HIGH |  | TVARV_HGH |  | CHAR | 255 | 0 | High Field TVARV |
| CLIE_INDEP |  | SYCHAR01 |  | CHAR | 1 | 0 | CHAR01 data element for SYST |

## Foreign Key Relationships

No foreign key relationships documented on the source page.

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/tvarvc.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
