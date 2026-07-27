---
table_name: STXL
module: BASIS
short_description: "STXD SAPscript text file lines"
source_url: https://leanx.eu/en/sap/table/stxl.html
scraped_date: 2026-07-27
field_count: 9
key_field_count: 7
fk_relationship_count: 0
---

# STXL — STXD SAPscript text file lines

## Overview
STXL (STXD SAPscript text file lines) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link STXL to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT |  | CLNT | 3 | 0 | Client |
| RELID | Y | SYCHAR02 |  | CHAR | 2 | 0 | CHAR02 data element for SYST |
| TDOBJECT | Y | TDOBJECT |  | CHAR | 10 | 0 | Texts: Application Object |
| TDNAME | Y | TDOBNAME |  | CHAR | 70 | 0 | Name |
| TDID | Y | TDID |  | CHAR | 4 | 0 | Text ID |
| TDSPRAS | Y | SPRAS |  | LANG | 1 | 0 | Language Key |
| SRTF2 | Y | SYBIN1 |  | INT1 | 3 | 0 | BIN1 data element for SYST |
| CLUSTR |  | SYBIN2 |  | INT2 | 5 | 0 | BIN2 data element for SYST |
| CLUSTD |  | STXLDUMMY2 |  | LRAW | 7902 | 0 | SAPscript: LONG RAW field for table STXL |

## Foreign Key Relationships

No foreign key relationships documented on the source page.

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/stxl.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
