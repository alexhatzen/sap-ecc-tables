---
table_name: COBK
module: CO
short_description: "CO Object: Document Header"
source_url: https://leanx.eu/en/sap/table/cobk.html
scraped_date: 2026-07-27
field_count: 42
key_field_count: 3
fk_relationship_count: 17
---

# COBK — CO Object: Document Header

## Overview
COBK (CO Object: Document Header) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link COBK to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| KOKRS | Y | KOKRS | TKA01 | CHAR | 4 | 0 | Controlling Area |
| BELNR | Y | CO_BELNR |  | CHAR | 10 | 0 | Document Number |
| GJAHR |  | GJAHR |  | NUMC | 4 | 0 | Fiscal Year |
| VERSN |  | VERSN_COBK | TKA09 | CHAR | 3 | 0 | Version in CO Document Header |
| VRGNG |  | CO_VORGANG | TJ01 | CHAR | 4 | 0 | CO Business Transaction |
| TIMESTMP |  | RKE_HZSTMP |  | DEC | 16 | 0 | Time created (Greenwich Meantime) |
| PERAB |  | CO_PERAB |  | NUMC | 3 | 0 | From Period |
| PERBI |  | CO_PERBI |  | NUMC | 3 | 0 | To period |
| BLDAT |  | CO_BLDAT |  | DATS | 8 | 0 | Document Date |
| BUDAT |  | CO_BUDAT |  | DATS | 8 | 0 | Posting Date |
| CPUDT |  | CO_CPUDT |  | DATS | 8 | 0 | Date Document Was Created |
| USNAM |  | SYUNAME |  | CHAR | 12 | 0 | User Name |
| BLTXT |  | CO_BLTXT |  | CHAR | 50 | 0 | Document Header Text |
| STFLG |  | CO_STFLG |  | CHAR | 1 | 0 | Identifier for reversal document |
| STOKZ |  | CO_STOKZ |  | CHAR | 1 | 0 | Indicator: Document Has Been Reversed |
| REFBT |  | CO_REFBT |  | CHAR | 1 | 0 | Document type of reference document |
| REFBN |  | CO_REFBN |  | CHAR | 10 | 0 | Reference Document Number |
| REFBK |  | CO_REFBK | T001 | CHAR | 4 | 0 | Company code of FI document |
| REFGJ |  | CO_REFGJ |  | NUMC | 4 | 0 | Fiscal year of reference document |
| BLART |  | CO_REFBA | T003 | CHAR | 2 | 0 | Document type of FI reference document |
| ORGVG |  | CO_ORGVG | T022 | CHAR | 4 | 0 | Original CO business transaction |
| SUMBZ |  | CO_SUMBZ |  | NUMC | 3 | 0 | Number of posting lines for local objects |
| DELBZ |  | CO_DELBZ |  | NUMC | 3 | 0 | Number of deleted line items |
| WSDAT |  | WSDAT |  | DATS | 8 | 0 | Value Date for Currency Translation |
| KURST |  | KURST | TCURV | CHAR | 4 | 0 | Exchange Rate Type |
| VARNR |  | CO_VARNR |  | CHAR | 5 | 0 | CO actual postings fast input: Variant |
| KWAER |  | KWAER | TCURC | CUKY | 5 | 0 | Controlling area currency |
| CTYP1 |  | CO_CTYP1 |  | CHAR | 2 | 0 | Currency Type 1 in CO Standard Ledger |
| CTYP2 |  | CO_CTYP2 |  | CHAR | 2 | 0 | Currency Type 2 in CO Standard Ledger |
| CTYP3 |  | CO_CTYP3 |  | CHAR | 2 | 0 | Currency Type 3 in CO Standard Ledger |
| CTYP4 |  | CO_CTYP4 |  | CHAR | 2 | 0 | Currency Type 4 in CO Standard Ledger |
| AWTYP |  | AWTYP |  | CHAR | 5 | 0 | Reference Transaction |
| AWORG |  | AWORG |  | CHAR | 10 | 0 | Reference Organizational Units |
| LOGSYSTEM |  | LOGSYSTEM | TBDLS | CHAR | 10 | 0 | Logical System |
| CPUTM |  | CPUTM |  | TIMS | 6 | 0 | Time of Entry |
| ALEBZ |  | CO_ALEBZ |  | NUMC | 3 | 0 | Number of posting rows sent to external systems |
| ALEBN |  | CO_ALEBN |  | CHAR | 10 | 0 | For ALE: CO Document Number in Generating System |
| AWSYS |  | AWSYS |  | CHAR | 10 | 0 | Logical system of source document |
| AWREF_REV |  | AWREF_REV |  | CHAR | 10 | 0 | Reversal: Reverse Document Reference Document Number |
| AWORG_REV |  | AWORG_REV |  | CHAR | 10 | 0 | Reversal: Reverse Document Reference Organization |
| VALDT |  | CO_VALDT |  | DATS | 8 | 0 | Special Valuation Date for Cost Accounting |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| BLART | COBK_KEY | MANDT | T003 | MANDT |
| BLART | COBK | BLART | T003 | BLART |
| KOKRS | COBK | MANDT | TKA01 | MANDT |
| KOKRS | COBK | KOKRS | TKA01 | KOKRS |
| KURST | COBK_KEY | MANDT | TCURV | MANDT |
| KURST | COBK | KURST | TCURV | KURST |
| KWAER | COBK_KEY | MANDT | TCURC | MANDT |
| KWAER | COBK | KWAER | TCURC | WAERS |
| LOGSYSTEM | COBK | LOGSYSTEM | TBDLS | LOGSYS |
| MANDT | COBK | MANDT | T000 | MANDT |
| ORGVG | COBK | ORGVG | T022 | ACTIVITY |
| REFBK | COBK_KEY | MANDT | T001 | MANDT |
| REFBK | COBK | REFBK | T001 | BUKRS |
| VERSN | COBK | VERSN | TKA09 | VERSN |
| VERSN | COBK | MANDT | TKA09 | MANDT |
| VERSN | COBK | KOKRS | TKA09 | KOKRS |
| VRGNG | COBK | VRGNG | TJ01 | VRGNG |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/cobk.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
