---
table_name: STXH
module: BASIS
short_description: "STXD SAPscript text file header"
source_url: https://leanx.eu/en/sap/table/stxh.html
scraped_date: 2026-07-27
field_count: 31
key_field_count: 5
fk_relationship_count: 1
---

# STXH — STXD SAPscript text file header

## Overview
STXH (STXD SAPscript text file header) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link STXH to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT |  | CLNT | 3 | 0 | Client |
| TDOBJECT | Y | TDOBJECT |  | CHAR | 10 | 0 | Texts: Application Object |
| TDNAME | Y | TDOBNAME |  | CHAR | 70 | 0 | Name |
| TDID | Y | TDID |  | CHAR | 4 | 0 | Text ID |
| TDSPRAS | Y | SPRAS |  | LANG | 1 | 0 | Language Key |
| TDTITLE |  | TDTITLE |  | CHAR | 50 | 0 | Title in dialog box |
| TDFRELES |  | TDFRELES |  | CHAR | 4 | 0 | Release |
| TDFUSER |  | TDFUSER |  | CHAR | 12 | 0 | Created by |
| TDFDATE |  | TDFDATE |  | DATS | 8 | 0 | Date created |
| TDFTIME |  | TDFTIME |  | TIMS | 6 | 0 | Time Created |
| TDLRELES |  | TDLRELES |  | CHAR | 4 | 0 | Last Changed in Release |
| TDLUSER |  | TDLUSER |  | CHAR | 12 | 0 | Last changed by |
| TDLDATE |  | TDLDATE |  | DATS | 8 | 0 | Changed On |
| TDLTIME |  | TDLTIME |  | TIMS | 6 | 0 | Last Changed at |
| TDVERSION |  | TDVERSION |  | NUMC | 5 | 0 | Version |
| TDSTYLE |  | TDSTYLE |  | CHAR | 8 | 0 | Style Name |
| TDFORM |  | TDFORM |  | CHAR | 16 | 0 | Form Name |
| TDHYPHENAT |  | TDHYPHENAT |  | CHAR | 1 | 0 | Hyphenation Active |
| TDTRANSTAT |  | TDTRANSTAT |  | NUMC | 1 | 0 | Translation status |
| TDOSPRAS |  | TDOSPRAS | T002 | LANG | 1 | 0 | Original language |
| TDMACODE1 |  | TDMACODE1 |  | CHAR | 16 | 0 | Short Title 1 |
| TDMACODE2 |  | TDMACODE2 |  | CHAR | 16 | 0 | Short Title 2 |
| TDTXTLINES |  | TDTXTLINES |  | NUMC | 5 | 0 | Number of Text Lines in Line Table |
| TDREF |  | TDREF |  | CHAR | 1 | 0 | Reference text |
| TDREFOBJ |  | TDREFOBJ |  | CHAR | 10 | 0 | Object of Referenced Text |
| TDREFNAME |  | TDREFNAME |  | CHAR | 70 | 0 | Name of Referenced Text |
| TDREFID |  | TDREFID |  | CHAR | 4 | 0 | ID of Referenced Text |
| TDTEXTTYPE |  | TDTEXTTYPE |  | CHAR | 6 | 0 | SAPscript: Format of Text |
| TDCOMPRESS |  | TDCOMPRESS |  | CHAR | 1 | 0 | SAPscript: Text is compressed |
| TDOCLASS |  | TDOCLASS |  | CHAR | 4 | 0 | SAPscript: Object Class |
| LOGSYS |  | LOGSYS |  | CHAR | 10 | 0 | Logical system |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| TDOSPRAS | STXH | TDOSPRAS | T002 | SPRAS |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/stxh.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
