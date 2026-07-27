---
table_name: LFBK
module: FI
short_description: "Vendor Master (Bank Details)"
source_url: https://leanx.eu/en/sap/table/lfbk.html
scraped_date: 2026-07-27
field_count: 14
key_field_count: 5
fk_relationship_count: 5
---

# LFBK — Vendor Master (Bank Details)

## Overview
LFBK (Vendor Master (Bank Details)) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link LFBK to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| LIFNR | Y | LIFNR | LFA1 | CHAR | 10 | 0 | Account Number of Vendor or Creditor |
| BANKS | Y | BANKS | T005 | CHAR | 3 | 0 | Bank country key |
| BANKL | Y | BANKK |  | CHAR | 15 | 0 | Bank Keys |
| BANKN | Y | BANKN |  | CHAR | 18 | 0 | Bank account number |
| BKONT |  | BKONT |  | CHAR | 2 | 0 | Bank Control Key |
| BVTYP |  | BVTYP |  | CHAR | 4 | 0 | Partner Bank Type |
| XEZER |  | XEZER |  | CHAR | 1 | 0 | Indicator: Is there collection authorization ? |
| BKREF |  | BKREF |  | CHAR | 20 | 0 | Reference specifications for bank details |
| KOINH |  | KOINH_FI |  | CHAR | 60 | 0 | Account Holder Name |
| EBPP_ACCNAME |  | EBPP_ACCNAME |  | CHAR | 40 | 0 | User-Defined Name of Bank Details |
| EBPP_BVSTATUS |  | EBPP_BVSTATUS |  | CHAR | 1 | 0 | Status of Bank Details in Biller Direct |
| KOVON |  | KOVON |  | DATS | 8 | 0 | Bank Details Valid From |
| KOBIS |  | KOBIS |  | DATS | 8 | 0 | Bank details valid to |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| BANKS | LFBK | MANDT | T005 | MANDT |
| BANKS | LFBK | BANKS | T005 | LAND1 |
| LIFNR | LFBK | MANDT | LFA1 | MANDT |
| LIFNR | LFBK | LIFNR | LFA1 | LIFNR |
| MANDT | LFBK | MANDT | T000 | MANDT |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/lfbk.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
