---
table_name: TFDIR
module: BASIS
short_description: "Function Module"
source_url: https://leanx.eu/en/sap/table/tfdir.html
scraped_date: 2026-07-27
field_count: 10
key_field_count: 1
fk_relationship_count: 0
---

# TFDIR — Function Module

## Overview
TFDIR (Function Module) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link TFDIR to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| FUNCNAME | Y | RS38L_FNAM |  | CHAR | 30 | 0 | Name of Function Module |
| PNAME |  | PNAME |  | CHAR | 40 | 0 | Program Name |
| INCLUDE |  | INCLUDENR |  | CHAR | 2 | 0 | INCLUDE number of function module |
| FREEDATE |  | FREEDATE |  | DATS | 8 | 0 | Release date of function module |
| APPL |  | RS38L_APPL |  | CHAR | 1 | 0 | Application to which function module is assigned |
| MAND |  | MANDT |  | CLNT | 3 | 0 | Client |
| FMODE |  | FMODE |  | CHAR | 1 | 0 | Type of function module (local, remote, ...) |
| HOST |  |  |  | CHAR | 8 | 0 |  |
| UTASK |  | UTASK |  | CHAR | 1 | 0 | Update |
| PNAME_MAIN |  | PNAME |  | CHAR | 40 | 0 | Program Name |

## Foreign Key Relationships

No foreign key relationships documented on the source page.

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/tfdir.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
