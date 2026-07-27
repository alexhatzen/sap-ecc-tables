---
table_name: SKB1
module: FI
short_description: "G/L account master (company code)"
source_url: https://leanx.eu/en/sap/table/skb1.html
scraped_date: 2026-07-27
field_count: 42
key_field_count: 3
fk_relationship_count: 43
---

# SKB1 — G/L account master (company code)

## Overview
SKB1 (G/L account master (company code)) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link SKB1 to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| BUKRS | Y | BUKRS | T001 | CHAR | 4 | 0 | Company Code |
| SAKNR | Y | SAKNR | SKA1 | CHAR | 10 | 0 | G/L Account Number |
| BEGRU |  | BRGRU |  | CHAR | 4 | 0 | Authorization Group |
| BUSAB |  | BUSAB | T001S | CHAR | 2 | 0 | Accounting clerk |
| DATLZ |  | DATLZ |  | DATS | 8 | 0 | Date of the last interest calculation run |
| ERDAT |  | ERDAT_RF |  | DATS | 8 | 0 | Date on which the Record Was Created |
| ERNAM |  | ERNAM_RF |  | CHAR | 12 | 0 | Name of Person who Created the Object |
| FDGRV |  | FDGRV | T035 | CHAR | 10 | 0 | Planning group |
| FDLEV |  | FDLEV | T036 | CHAR | 2 | 0 | Planning level |
| FIPLS |  | FIPLS |  | NUMC | 3 | 0 | Financial Budget Item |
| FSTAG |  | FSTAG | T004F | CHAR | 4 | 0 | Field status group |
| HBKID |  | HBKID | T012 | CHAR | 5 | 0 | Short Key for a House Bank |
| HKTID |  | HKTID | T012K | CHAR | 5 | 0 | ID for account details |
| KDFSL |  | KDFSL | T030S | CHAR | 4 | 0 | Key for Exchange Rate Differences in Foreign Currency Accts |
| MITKZ |  | MITKZ |  | CHAR | 1 | 0 | Account is reconciliation account |
| MWSKZ |  | SMWSK |  | CHAR | 2 | 0 | Tax Category in Account Master Record |
| STEXT |  | STEXT_SKB1 |  | CHAR | 50 | 0 | G/L account additional text |
| VZSKZ |  | VZSKZ | T056 | CHAR | 2 | 0 | Interest calculation indicator |
| WAERS |  | WAERS_SKB1 | TCURC | CUKY | 5 | 0 | Account currency |
| WMETH |  | WMETH |  | CHAR | 2 | 0 | Indicator: account managed in external system |
| XGKON |  | XGKON |  | CHAR | 1 | 0 | Cash receipt account / cash disbursement account |
| XINTB |  | XINTB |  | CHAR | 1 | 0 | Indicator: Is account only posted to automatically? |
| XKRES |  | XKRES |  | CHAR | 1 | 0 | Indicator: Can Line Items Be Displayed by Account? |
| XLOEB |  | XLOEV |  | CHAR | 1 | 0 | Indicator: Account marked for deletion? |
| XNKON |  | XNKON |  | CHAR | 1 | 0 | Indicator: Supplement for automatic postings ? |
| XOPVW |  | XOPVW |  | CHAR | 1 | 0 | Indicator: Open item management? |
| XSPEB |  | XSPEB |  | CHAR | 1 | 0 | Indicator: Is Account Blocked for Posting? |
| ZINDT |  | DZINDT |  | DATS | 8 | 0 | Key date of the last interest calculation |
| ZINRT |  | DZINRT |  | NUMC | 2 | 0 | Interest calculation frequency in months |
| ZUAWA |  | DZUAWA | TZUN | CHAR | 3 | 0 | Key for sorting according to assignment numbers |
| ALTKT |  | ALTKT_SKB1 |  | CHAR | 10 | 0 | Alternative account number in company code |
| XMITK |  | XMITK |  | CHAR | 1 | 0 | Indicator: Reconcil.acct ready for input at time of posting? |
| RECID |  | JV_RECIND | T8JJ | CHAR | 2 | 0 | Recovery Indicator |
| FIPOS |  | FIPOS |  | CHAR | 14 | 0 | Commitment Item |
| XMWNO |  | XMWNO |  | CHAR | 1 | 0 | Indicator: Tax code is not a required field |
| XSALH |  | XSALH |  | CHAR | 1 | 0 | Indicator: Only Manage Balances in Local Currency |
| BEWGP |  | BEWGP |  | CHAR | 10 | 0 | Valuation Group |
| INFKY |  | J_1AIFSKS | J_1AINFSKS | CHAR | 8 | 0 | Inflation Key |
| TOGRU |  | TOGRU_S | T043S | CHAR | 4 | 0 | Tolerance Group for G/L Accounts |
| XLGCLR |  | XLGCLR |  | CHAR | 1 | 0 | Clearing Specific to Ledger Groups |
| MCAKEY |  | GLE_DTE_MCA_MCAKEY | GLE_MCA_TMCAKEY | CHAR | 5 | 0 | MCA Key |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| BUKRS | SKB1 | MANDT | T001 | MANDT |
| BUKRS | SKB1 | BUKRS | T001 | BUKRS |
| BUSAB | SKB1 | MANDT | T001S | MANDT |
| BUSAB | SKB1 | BUKRS | T001S | BUKRS |
| BUSAB | SKB1 | BUSAB | T001S | BUSAB |
| FDGRV | SKB1 | MANDT | T035 | MANDT |
| FDGRV | SKB1 | FDGRV | T035 | GRUPP |
| FDLEV | SKB1 | MANDT | T036 | MANDT |
| FDLEV | SKB1 | FDLEV | T036 | EBENE |
| FSTAG | SKB1 | FSTAG | T004F | FSTAG |
| FSTAG | SKB1 | MANDT | T004F | MANDT |
| FSTAG | T001 | FSTVA | T004F | BUKRS |
| HBKID | SKB1 | MANDT | T012 | MANDT |
| HBKID | SKB1 | BUKRS | T012 | BUKRS |
| HBKID | SKB1 | HBKID | T012 | HBKID |
| HKTID | SKB1 | HBKID | T012K | HBKID |
| HKTID | SKB1 | HKTID | T012K | HKTID |
| HKTID | SKB1 | MANDT | T012K | MANDT |
| HKTID | SKB1 | BUKRS | T012K | BUKRS |
| INFKY | SKB1 | MANDT | J_1AINFSKS | MANDT |
| INFKY | T001 | LAND1 | J_1AINFSKS | LAND1 |
| INFKY | SKB1 | INFKY | J_1AINFSKS | J_1AIFSKS |
| KDFSL | * |  | T030S | CURTP |
| KDFSL | SKB1 | MANDT | T030S | MANDT |
| KDFSL | SKA1 | KTOPL | T030S | KTOPL |
| KDFSL | SKB1 | KDFSL | T030S | KDFSL |
| MANDT | SKB1 | MANDT | T000 | MANDT |
| MCAKEY | SKB1 | MANDT | GLE_MCA_TMCAKEY | .INCLUDE |
| MCAKEY | SKB1 | MCAKEY | GLE_MCA_TMCAKEY | MANDT |
| RECID | SKB1 | BUKRS | T8JJ | BUKRS |
| RECID | SKB1 | RECID | T8JJ | RECID |
| RECID | SKB1 | MANDT | T8JJ | MANDT |
| SAKNR | T001 | KTOPL | SKA1 | KTOPL |
| SAKNR | SKB1 | SAKNR | SKA1 | SAKNR |
| SAKNR | SKB1 | MANDT | SKA1 | MANDT |
| TOGRU | SKB1 | MANDT | T043S | MANDT |
| TOGRU | SKB1 | BUKRS | T043S | BUKRS |
| TOGRU | SKB1 | TOGRU | T043S | TOGRU |
| VZSKZ | SKB1 | MANDT | T056 | MANDT |
| VZSKZ | SKB1 | VZSKZ | T056 | VZSKZ |
| WAERS | SKB1 | MANDT | TCURC | MANDT |
| WAERS | SKB1 | WAERS | TCURC | WAERS |
| ZUAWA | SKB1 | ZUAWA | TZUN | ZUAWA |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/skb1.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
