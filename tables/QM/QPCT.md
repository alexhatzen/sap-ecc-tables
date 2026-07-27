---
table_name: QPCT
module: QM
short_description: "Code texts"
source_url: https://leanx.eu/en/sap/table/qpct.html
scraped_date: 2026-07-27
field_count: 11
key_field_count: 6
fk_relationship_count: 12
---

# QPCT — Code texts

## Overview
QPCT (Code texts) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link QPCT to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| KATALOGART | Y | QKATART | TQ15 | CHAR | 1 | 0 | Catalog |
| CODEGRUPPE | Y | QCODEGRP | QPGR | CHAR | 8 | 0 | Code Group |
| CODE | Y | QCODE | QPCD | CHAR | 4 | 0 | Code |
| SPRACHE | Y | SPRAS | T002 | LANG | 1 | 0 | Language Key |
| VERSION | Y | QVERSNR |  | CHAR | 6 | 0 | Version Number |
| GUELTIGAB |  | DATUV |  | DATS | 8 | 0 | Valid-From Date |
| KURZTEXT |  | QTXT_CODE |  | CHAR | 40 | 0 | Short Text for Code (Up to 40 Characters in Length) |
| LTEXTV |  | QLTEXTCODE |  | CHAR | 1 | 0 | Long Text Exists for the Code |
| INAKTIV |  | QINAK |  | CHAR | 1 | 0 | Status of Code Group or Code Record |
| GELOESCHT |  | QGEL |  | CHAR | 1 | 0 | Data Record Was Deleted |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| CODE | QPCT | MANDT | QPCD | MANDT |
| CODE | QPCT | KATALOGART | QPCD | KATALOGART |
| CODE | QPCT | CODEGRUPPE | QPCD | CODEGRUPPE |
| CODE | QPCT | CODE | QPCD | CODE |
| CODE | QPCT | VERSION | QPCD | VERSION |
| CODEGRUPPE | QPCT | KATALOGART | QPGR | KATALOGART |
| CODEGRUPPE | QPCT | CODEGRUPPE | QPGR | CODEGRUPPE |
| CODEGRUPPE | QPCT | MANDT | QPGR | MANDT |
| KATALOGART | QPCT | KATALOGART | TQ15 | KATALOGART |
| KATALOGART | QPCT | MANDT | TQ15 | MANDT |
| MANDT | QPCT | MANDT | T000 | MANDT |
| SPRACHE | QPCT | SPRACHE | T002 | SPRAS |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/qpct.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
