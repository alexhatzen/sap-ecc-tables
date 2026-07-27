---
table_name: USR04
module: BASIS
short_description: "User master authorizations"
source_url: https://leanx.eu/en/sap/table/usr04.html
scraped_date: 2026-07-27
field_count: 7
key_field_count: 2
fk_relationship_count: 0
---

# USR04 — User master authorizations

## Overview
USR04 (User master authorizations) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link USR04 to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT |  | CLNT | 3 | 0 | Client |
| BNAME | Y | XUBNAME |  | CHAR | 12 | 0 | User Name in User Master Record |
| MODDA |  | XUMODDATE |  | DATS | 8 | 0 | Modification date |
| MODTI |  | XUMODTIME |  | TIMS | 6 | 0 | Modification time |
| MODBE |  | XUMODIFIER |  | CHAR | 12 | 0 | Last Changed By |
| NRPRO |  | XUNUMBER |  | INT2 | 5 | 0 | Number of profiles or authorizations |
| PROFS |  | XUPROFS |  | LCHR | 3750 | 0 | User profiles |

## Foreign Key Relationships

No foreign key relationships documented on the source page.

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/usr04.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
