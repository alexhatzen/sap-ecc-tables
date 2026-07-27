---
table_name: SKAT
module: FI
short_description: "G/L Account Master Record (Chart of Accounts: Description)"
source_url: https://leanx.eu/en/sap/table/skat.html
scraped_date: 2026-07-27
field_count: 7
key_field_count: 4
fk_relationship_count: 7
---

# SKAT — G/L Account Master Record (Chart of Accounts: Description)

## Overview
SKAT (G/L Account Master Record (Chart of Accounts: Description)) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link SKAT to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| SPRAS | Y | SPRAS | T002 | LANG | 1 | 0 | Language Key |
| KTOPL | Y | KTOPL | T004 | CHAR | 4 | 0 | Chart of Accounts |
| SAKNR | Y | SAKNR | SKA1 | CHAR | 10 | 0 | G/L Account Number |
| TXT20 |  | TXT20_SKAT |  | CHAR | 20 | 0 | G/L account short text |
| TXT50 |  | TXT50_SKAT |  | CHAR | 50 | 0 | G/L Account Long Text |
| MCOD1 |  | MCDS1 |  | CHAR | 25 | 0 | Search Term for Matchcode Search |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| KTOPL | SKAT | KTOPL | T004 | KTOPL |
| KTOPL | SKAT | MANDT | T004 | MANDT |
| MANDT | SKAT | MANDT | T000 | MANDT |
| SAKNR | SKAT | MANDT | SKA1 | MANDT |
| SAKNR | SKAT | KTOPL | SKA1 | KTOPL |
| SAKNR | SKAT | SAKNR | SKA1 | SAKNR |
| SPRAS | SKAT | SPRAS | T002 | SPRAS |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/skat.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
