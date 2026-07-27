---
table_name: BSEC
module: FI
short_description: "One-Time Account Data Document Segment"
source_url: https://leanx.eu/en/sap/table/bsec.html
scraped_date: 2026-07-27
field_count: 43
key_field_count: 5
fk_relationship_count: 20
---

# BSEC — One-Time Account Data Document Segment

## Overview
BSEC (One-Time Account Data Document Segment) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link BSEC to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| BUKRS | Y | BUKRS | T001 | CHAR | 4 | 0 | Company Code |
| BELNR | Y | BELNR_D |  | CHAR | 10 | 0 | Accounting Document Number |
| GJAHR | Y | GJAHR |  | NUMC | 4 | 0 | Fiscal Year |
| BUZEI | Y | BUZEI |  | NUMC | 3 | 0 | Number of Line Item Within Accounting Document |
| NAME1 |  | NAME1_GP |  | CHAR | 35 | 0 | Name 1 |
| NAME2 |  | NAME2_GP |  | CHAR | 35 | 0 | Name 2 |
| NAME3 |  | NAME3_GP |  | CHAR | 35 | 0 | Name 3 |
| NAME4 |  | NAME4_GP |  | CHAR | 35 | 0 | Name 4 |
| PSTLZ |  | PSTLZ |  | CHAR | 10 | 0 | Postal Code |
| ORT01 |  | ORT01_GP |  | CHAR | 35 | 0 | City |
| LAND1 |  | LAND1_GP | T005 | CHAR | 3 | 0 | Country Key |
| STRAS |  | STRAS_GP |  | CHAR | 35 | 0 | House number and street |
| PFACH |  | PFACH |  | CHAR | 10 | 0 | PO Box |
| PSTL2 |  | PSTL2 |  | CHAR | 10 | 0 | P.O. Box Postal Code |
| PSKTO |  | PSKTO |  | CHAR | 16 | 0 | Account Number of Bank Account At Post Office |
| BANKN |  | BANKN |  | CHAR | 18 | 0 | Bank account number |
| BANKL |  | BANKK |  | CHAR | 15 | 0 | Bank Keys |
| BANKS |  | BANKS | T005 | CHAR | 3 | 0 | Bank country key |
| STCD1 |  | STCD1 |  | CHAR | 16 | 0 | Tax Number 1 |
| STCD2 |  | STCD2 |  | CHAR | 11 | 0 | Tax Number 2 |
| STKZU |  | STKZU |  | CHAR | 1 | 0 | Liable for VAT |
| STKZA |  | STKZA |  | CHAR | 1 | 0 | Indicator: Business Partner Subject to Equalization Tax? |
| REGIO |  | REGIO | T005S | CHAR | 3 | 0 | Region (State, Province, County) |
| BKONT |  | BKONT |  | CHAR | 2 | 0 | Bank Control Key |
| DTAWS |  | DTAWS |  | CHAR | 2 | 0 | Instruction key for data medium exchange |
| DTAMS |  | DTAMS |  | CHAR | 1 | 0 | Indicator for Data Medium Exchange |
| XCPDK |  | XCPDK |  | CHAR | 1 | 0 | Indicator: Is the account a one-time account? |
| EMPFG |  | EMPFG |  | CHAR | 16 | 0 | Payee code |
| SPRAS |  | SPRAS | T002 | LANG | 1 | 0 | Language Key |
| FITYP |  | J_1AFITP_D | J_1AFITP | CHAR | 2 | 0 | Tax type |
| STCDT |  | J_1ATOID | J_1ATODC | CHAR | 2 | 0 | Tax Number Type |
| STKZN |  | STKZN |  | CHAR | 1 | 0 | Natural Person |
| STCD3 |  | STCD3 |  | CHAR | 18 | 0 | Tax Number 3 |
| STCD4 |  | STCD4 |  | CHAR | 18 | 0 | Tax Number 4 |
| BKREF |  | BKREF |  | CHAR | 20 | 0 | Reference specifications for bank details |
| J_1KFREPRE |  | REPRES |  | CHAR | 10 | 0 | Name of Representative |
| J_1KFTBUS |  | GESTYP | BUSTYPE | CHAR | 30 | 0 | Type of Business |
| J_1KFTIND |  | INDTYP | INDUSTYPE | CHAR | 30 | 0 | Type of Industry |
| ANRED |  | ANRED |  | CHAR | 15 | 0 | Title |
| ADRNR |  | ADRNR |  | CHAR | 10 | 0 | Address |
| XRGUH |  | XRGUH |  | CHAR | 1 | 0 | Indicator: Bank Details from REGUH |
| PO_BOX_NUM |  | AD_POBXNUM |  | CHAR | 1 | 0 | Flag: PO Box Without Number |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| BANKS | BSEC | MANDT | T005 | MANDT |
| BANKS | BSEC | BANKS | T005 | LAND1 |
| BUKRS | BSEC | BUKRS | T001 | BUKRS |
| BUKRS | BSEC | MANDT | T001 | MANDT |
| FITYP | BSEC | FITYP | J_1AFITP | J_1AFITP |
| FITYP | BSEC | MANDT | J_1AFITP | MANDT |
| FITYP | BSEG | KOART | J_1AFITP | KOART |
| J_1KFTBUS | BSEC | MANDT | BUSTYPE | MANDT |
| J_1KFTBUS | BSEC | J_1KFTBUS | BUSTYPE | GESTYP |
| J_1KFTIND | BSEC | MANDT | INDUSTYPE | MANDT |
| J_1KFTIND | BSEC | J_1KFTIND | INDUSTYPE | INDTYPE |
| LAND1 | BSEC | LAND1 | T005 | LAND1 |
| LAND1 | BSEC | MANDT | T005 | MANDT |
| MANDT | BSEC | MANDT | T000 | MANDT |
| REGIO | BSEC | MANDT | T005S | MANDT |
| REGIO | BSEC | LAND1 | T005S | LAND1 |
| REGIO | BSEC | REGIO | T005S | BLAND |
| SPRAS | BSEC | SPRAS | T002 | SPRAS |
| STCDT | BSEC | MANDT | J_1ATODC | MANDT |
| STCDT | BSEC | STCDT | J_1ATODC | J_1ATODC |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/bsec.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
