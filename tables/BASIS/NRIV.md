---
table_name: NRIV
module: BASIS
short_description: "Number Range Intervals"
source_url: https://leanx.eu/en/sap/table/nriv.html
scraped_date: 2026-07-27
field_count: 9
key_field_count: 5
fk_relationship_count: 2
---

# NRIV — Number Range Intervals

## Overview
NRIV (Number Range Intervals) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link NRIV to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| CLIENT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| OBJECT | Y | NROBJ | TNRO | CHAR | 10 | 0 | Name of number range object |
| SUBOBJECT | Y | NRSOBJ |  | CHAR | 6 | 0 | Number range object subobject value |
| NRRANGENR | Y | NRNR |  | CHAR | 2 | 0 | Number range number |
| TOYEAR | Y | NRYEAR |  | NUMC | 4 | 0 | To fiscal year |
| FROMNUMBER |  | NRFROM |  | CHAR | 20 | 0 | From number |
| TONUMBER |  | NRTO |  | CHAR | 20 | 0 | To number |
| NRLEVEL |  | NRLEVEL |  | NUMC | 20 | 0 | Number range status |
| EXTERNIND |  | NRIND |  | CHAR | 1 | 0 | Internal (' ') or external ('X') number range flag |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| CLIENT | NRIV | CLIENT | T000 | MANDT |
| OBJECT | NRIV | OBJECT | TNRO | OBJECT |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/nriv.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
