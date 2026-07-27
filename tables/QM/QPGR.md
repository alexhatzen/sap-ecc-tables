---
table_name: QPGR
module: QM
short_description: "Inspection catalog code groups"
source_url: https://leanx.eu/en/sap/table/qpgr.html
scraped_date: 2026-07-27
field_count: 10
key_field_count: 3
fk_relationship_count: 3
---

# QPGR — Inspection catalog code groups

## Overview
QPGR (Inspection catalog code groups) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link QPGR to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| KATALOGART | Y | QKATART | TQ15 | CHAR | 1 | 0 | Catalog |
| CODEGRUPPE | Y | QCODEGRP |  | CHAR | 8 | 0 | Code Group |
| ERSTELLER |  | QERSTELLER |  | CHAR | 12 | 0 | Name of User Who Created the Data Record |
| E_DATUM |  | QDATUMERST |  | DATS | 8 | 0 | Date on Which the Data Record Was Created |
| AENDERER |  | QAENDERER |  | CHAR | 12 | 0 | Name of User who Most Recently Changed the Data Record |
| A_DATUM |  | QDATUMAEND |  | DATS | 8 | 0 | Date on Which Data Record Was Changed |
| VERWENDUNG |  | QVERW |  | CHAR | 1 | 0 | Data Record Is Used |
| INAKTIV |  | QINAK |  | CHAR | 1 | 0 | Status of Code Group or Code Record |
| STATUS |  | QLOESCHKZ1 |  | CHAR | 1 | 0 | Status of Master Record |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| KATALOGART | QPGR | MANDT | TQ15 | MANDT |
| KATALOGART | QPGR | KATALOGART | TQ15 | KATALOGART |
| MANDT | QPGR | MANDT | T000 | MANDT |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/qpgr.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
