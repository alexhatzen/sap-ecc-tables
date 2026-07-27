---
table_name: USR01
module: BASIS
short_description: "User master record (runtime data)"
source_url: https://leanx.eu/en/sap/table/usr01.html
scraped_date: 2026-07-27
field_count: 18
key_field_count: 2
fk_relationship_count: 1
---

# USR01 — User master record (runtime data)

## Overview
USR01 (User master record (runtime data)) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link USR01 to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT |  | CLNT | 3 | 0 | Client |
| BNAME | Y | XUBNAME |  | CHAR | 12 | 0 | User Name in User Master Record |
| STCOD |  | XUSTCOD |  | CHAR | 20 | 0 | Start menu (old, replaced by XUSTART) |
| SPLD |  | RSPOPNAME | TSP03 | CHAR | 4 | 0 | Spool: Output device |
| SPLG |  | XUSPLG |  | CHAR | 1 | 0 | Print parameter 1 |
| SPDB |  | XUSPDB |  | CHAR | 1 | 0 | Print parameter 2 |
| SPDA |  | XUSPDA |  | CHAR | 1 | 0 | Print parameter 3 |
| DATFM |  | XUDATFM |  | CHAR | 1 | 0 | Date format |
| DCPFM |  | XUDCPFM |  | CHAR | 1 | 0 | Decimal Format |
| HDEST |  | XUHDEST |  | CHAR | 8 | 0 | Host destination |
| HMAND |  | XUHMAND |  | CLNT | 3 | 0 | Default host client |
| HNAME |  | XUHNAME |  | CHAR | 12 | 0 | Default host user name |
| MENON |  | XUMENON |  | CHAR | 1 | 0 | Automatic Start |
| MENUE |  | XUMENUE |  | CHAR | 20 | 0 | Menu name |
| STRTT |  | XUSTCOD |  | CHAR | 20 | 0 | Start menu (old, replaced by XUSTART) |
| LANGU |  | XULANGU |  | LANG | 1 | 0 | Logon Language |
| CATTKENNZ |  | XUCATT |  | CHAR | 1 | 0 | CATT: Test Status |
| TIMEFM |  | XUTIMEFM |  | CHAR | 1 | 0 | Time Format (12-/24-Hour Specification) |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| SPLD | USR01 | SPLD | TSP03 | PADEST |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/usr01.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
