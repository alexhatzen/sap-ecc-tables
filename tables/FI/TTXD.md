---
table_name: TTXD
module: FI
short_description: "Description of Tax Jurisdiction Code Structure"
source_url: https://leanx.eu/en/sap/table/ttxd.html
scraped_date: 2026-07-27
field_count: 12
key_field_count: 2
fk_relationship_count: 1
---

# TTXD — Description of Tax Jurisdiction Code Structure

## Overview
TTXD (Description of Tax Jurisdiction Code Structure) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link TTXD to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| KALSM | Y | TAX_KALSM |  | CHAR | 6 | 0 | Costing Sheet |
| LENG1 |  | LENGX_TXD |  | NUMC | 2 | 0 | Length of the Nth Part of the Tax Jurisdiction Code |
| LENG2 |  | LENGX_TXD |  | NUMC | 2 | 0 | Length of the Nth Part of the Tax Jurisdiction Code |
| LENG3 |  | LENGX_TXD |  | NUMC | 2 | 0 | Length of the Nth Part of the Tax Jurisdiction Code |
| LENG4 |  | LENGX_TXD |  | NUMC | 2 | 0 | Length of the Nth Part of the Tax Jurisdiction Code |
| XEXTN |  | XEXTN_TXD |  | CHAR | 1 | 0 | Indicator: External tax system active |
| XTXIT |  | XTXIT_TXD |  | CHAR | 1 | 0 | Indicator: Determine taxes line-by-line |
| INTVERSION |  | TAX_INT_VERSION |  | CHAR | 10 | 0 | Tax interface version |
| RFCDEST |  | RFCDEST |  | CHAR | 32 | 0 | Logical Destination (Specified in Function Call) |
| XCORRECT |  | TEST_CORRECT |  | CHAR | 1 | 0 | Indicator: Redetermine wrong Jurisdiction Codes |
| RFCDEST_UD |  | RFCDEST_UD |  | CHAR | 32 | 0 | Logical destination for the UPDATE of an external tax system |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| MANDT | TTXD | MANDT | T000 | MANDT |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/ttxd.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
