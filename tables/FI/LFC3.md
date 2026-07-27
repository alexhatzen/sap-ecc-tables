---
table_name: LFC3
module: FI
short_description: "Vendor master (special G/L transaction figures)"
source_url: https://leanx.eu/en/sap/table/lfc3.html
scraped_date: 2026-07-27
field_count: 8
key_field_count: 5
fk_relationship_count: 5
---

# LFC3 — Vendor master (special G/L transaction figures)

## Overview
LFC3 (Vendor master (special G/L transaction figures)) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link LFC3 to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| LIFNR | Y | LIFNR | LFA1 | CHAR | 10 | 0 | Account Number of Vendor or Creditor |
| BUKRS | Y | BUKRS | T001 | CHAR | 4 | 0 | Company Code |
| GJAHR | Y | GJAHR |  | NUMC | 4 | 0 | Fiscal Year |
| SHBKZ | Y | UMSKZ |  | CHAR | 1 | 0 | Special G/L Indicator |
| SALDV |  | SALDV |  | CURR | 15 | 2 | Balance Carried Forward in Local Currency |
| SOLLL |  | SOLLL |  | CURR | 15 | 2 | Total of the Debit Postings in the Current Year |
| HABNL |  | HABNL |  | CURR | 15 | 2 | Credit Postings Total in the Current Year |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| BUKRS | LFC3 | MANDT | T001 | MANDT |
| BUKRS | LFC3 | BUKRS | T001 | BUKRS |
| LIFNR | LFC3 | MANDT | LFA1 | MANDT |
| LIFNR | LFC3 | LIFNR | LFA1 | LIFNR |
| MANDT | LFC3 | MANDT | T000 | MANDT |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/lfc3.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
