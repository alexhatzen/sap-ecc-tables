---
table_name: SKA1
module: FI
short_description: "G/L Account Master (Chart of Accounts)"
source_url: https://leanx.eu/en/sap/table/ska1.html
scraped_date: 2026-07-27
field_count: 18
key_field_count: 3
fk_relationship_count: 16
---

# SKA1 — G/L Account Master (Chart of Accounts)

## Overview
SKA1 (G/L Account Master (Chart of Accounts)) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link SKA1 to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| KTOPL | Y | KTOPL | T004 | CHAR | 4 | 0 | Chart of Accounts |
| SAKNR | Y | SAKNR |  | CHAR | 10 | 0 | G/L Account Number |
| XBILK |  | XBILK |  | CHAR | 1 | 0 | Indicator: Account is a balance sheet account? |
| SAKAN |  | SAKAN |  | CHAR | 10 | 0 | G/L account number, significant length |
| BILKT |  | BILKT | SKA1 | CHAR | 10 | 0 | Group Account Number |
| ERDAT |  | ERDAT_RF |  | DATS | 8 | 0 | Date on which the Record Was Created |
| ERNAM |  | ERNAM_RF |  | CHAR | 12 | 0 | Name of Person who Created the Object |
| GVTYP |  | GVTYP |  | CHAR | 2 | 0 | P&L statement account type |
| KTOKS |  | KTOKS | T077S | CHAR | 4 | 0 | G/L Account Group |
| MUSTR |  | MUSTR | SKM1 | CHAR | 10 | 0 | Number of the sample account |
| VBUND |  | RASSC | T880 | CHAR | 6 | 0 | Company ID of trading partner |
| XLOEV |  | XLOEV |  | CHAR | 1 | 0 | Indicator: Account marked for deletion? |
| XSPEA |  | XSPEA |  | CHAR | 1 | 0 | Indicator: account is blocked for creation ? |
| XSPEB |  | XSPEB |  | CHAR | 1 | 0 | Indicator: Is Account Blocked for Posting? |
| XSPEP |  | XSPEP |  | CHAR | 1 | 0 | Indicator: account blocked for planning ? |
| MCOD1 |  | MCODF |  | CHAR | 25 | 0 | Search Term for Using Matchcode |
| FUNC_AREA |  | FKBER | TFKB | CHAR | 16 | 0 | Functional Area |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| BILKT | SKA1 | MANDT | SKA1 | MANDT |
| BILKT | T004 | KKTPL | SKA1 | KTOPL |
| BILKT | SKA1 | BILKT | SKA1 | SAKNR |
| FUNC_AREA | SKA1 | MANDT | TFKB | MANDT |
| FUNC_AREA | SKA1 | FUNC_AREA | TFKB | FKBER |
| KTOKS | SKA1 | KTOKS | T077S | KTOKS |
| KTOKS | SKA1 | MANDT | T077S | MANDT |
| KTOKS | SKA1 | KTOPL | T077S | KTOPL |
| KTOPL | SKA1 | MANDT | T004 | MANDT |
| KTOPL | SKA1 | KTOPL | T004 | KTOPL |
| MANDT | SKA1 | MANDT | T000 | MANDT |
| MUSTR | SKA1 | MANDT | SKM1 | MANDT |
| MUSTR | SKA1 | KTOPL | SKM1 | KTOPL |
| MUSTR | SKA1 | MUSTR | SKM1 | MUSTR |
| VBUND | SKA1 | MANDT | T880 | MANDT |
| VBUND | SKA1 | VBUND | T880 | RCOMP |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/ska1.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
