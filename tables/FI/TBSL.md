---
table_name: TBSL
module: FI
short_description: "Posting Key"
source_url: https://leanx.eu/en/sap/table/tbsl.html
scraped_date: 2026-07-27
field_count: 10
key_field_count: 2
fk_relationship_count: 1
---

# TBSL — Posting Key

## Overview
TBSL (Posting Key) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link TBSL to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| BSCHL | Y | BSCHL |  | CHAR | 2 | 0 | Posting Key |
| SHKZG |  | SHKZG |  | CHAR | 1 | 0 | Debit/Credit Indicator |
| KOART |  | KOART |  | CHAR | 1 | 0 | Account Type |
| XUMSW |  | XUMSW_BSL |  | CHAR | 1 | 0 | Indicator: Sales-related item ? |
| FAUS1 |  | FAUS1 |  | CHAR | 50 | 0 | Account/Posting Key Field Selection |
| XZAHL |  | XZAHL |  | CHAR | 1 | 0 | Indicator: Is the posting key used in a payment transaction? |
| STBSL |  | STBSL |  | CHAR | 2 | 0 | Posting Key for Reversal/Reverse Entry |
| XSONU |  | XSONU |  | CHAR | 1 | 0 | Indicator: Posting key for special G/L transactions |
| FAUS2 |  | FAUS1 |  | CHAR | 50 | 0 | Account/Posting Key Field Selection |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| MANDT | TBSL | MANDT | T000 | MANDT |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/tbsl.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
