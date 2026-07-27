---
table_name: TKA01
module: CO
short_description: "Controlling Areas"
source_url: https://leanx.eu/en/sap/table/tka01.html
scraped_date: 2026-07-27
field_count: 46
key_field_count: 2
fk_relationship_count: 37
---

# TKA01 — Controlling Areas

## Overview
TKA01 (Controlling Areas) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link TKA01 to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| KOKRS | Y | KOKRS |  | CHAR | 4 | 0 | Controlling Area |
| BEZEI |  | BEZEI |  | CHAR | 25 | 0 | Name of the controlling area |
| WAERS |  | WAERS | TCURC | CUKY | 5 | 0 | Currency Key |
| KTOPL |  | KTOPL | T004 | CHAR | 4 | 0 | Chart of Accounts |
| LMONA |  | PERIV | T009 | CHAR | 2 | 0 | Fiscal Year Variant |
| KOKFI |  | KOKFI |  | CHAR | 1 | 0 | Allocation Indicator |
| LOGSYSTEM |  | LOGSYSTEM | TBDLS | CHAR | 10 | 0 | Logical System |
| ALEMT |  | CO_ALEMT |  | CHAR | 2 | 0 | Cost center distribution method via ALE |
| MD_LOGSYSTEM |  | MASTERDATA_LOGSYSTEM | TBDLS | CHAR | 10 | 0 | Logical system for master data maintenance |
| KHINR |  | KSTHI |  | CHAR | 12 | 0 | Standard Hierarchy for Cost Centers |
| KOMP1 |  | KOMP1 |  | CHAR | 1 | 0 | Indicator: Revenue must be converted |
| KOMP0 |  | KOMP0 |  | CHAR | 1 | 0 | Productive indicator for controlling area |
| KOMP2 |  | KOMP2 |  | CHAR | 1 | 0 | Indicator: reserve (not used at present) |
| ERKRS |  | ERKRS | TKEB | CHAR | 4 | 0 | Operating concern |
| DPRCT |  | DPRCT | CEPC | CHAR | 10 | 0 | Dummy Profit Center |
| PHINR |  | PHINR |  | CHAR | 12 | 0 | Profit center area |
| PCLDG |  | PCLDG | T881 | CHAR | 2 | 0 | Profit center ledger |
| PCBEL |  | PCBEL |  | CHAR | 1 | 0 | Elimination of internal bus. volume for Profit Center Acctg |
| XWBUK |  | XWBUK |  | CHAR | 1 | 0 | Indicator: Different Company Code Currency is Allowed |
| BPHINR |  | CO_BPHINR |  | CHAR | 12 | 0 | Standard Hierarchy Area |
| XBPALE |  | XBPALE |  | CHAR | 1 | 0 | Indicator: ALE for active business process (process costs) |
| KSTAR_FIN |  | KSTAR_FIN | CSKA | CHAR | 10 | 0 | Cost element for vendor downpayments w/o purchase ord. ref. |
| KSTAR_FID |  | KSTAR_FID | CSKA | CHAR | 10 | 0 | Revenue type for debitor downpayments without sales ord. ref |
| PCACUR |  | PCACUR | TCURC | CUKY | 5 | 0 | Local Currency for Profit Center Accounting |
| PCACURTP |  | CURTPPC |  | CHAR | 2 | 0 | Currency type of the profit center report currency |
| PCATRCUR |  | PCATRCUR |  | CHAR | 1 | 0 | Store transaction currency in EC-PCA |
| CTYP |  | CO_CTYP |  | CHAR | 2 | 0 | Currency Type for Controlling Area |
| RCLAC |  | RCLACTIV |  | CHAR | 1 | 0 | Reconciliation Ledger Active |
| BLART |  | RCL_BLART | T003 | CHAR | 2 | 0 | Document Type for Reconcil. Postings From Reconcil. Ledger |
| FIKRS |  | FIKRS | FM01 | CHAR | 4 | 0 | Financial Management Area |
| RCL_PRIMAC |  | RCL_PRIMAC |  | CHAR | 1 | 0 | Reconciliation Ledger: Acct Determination for Primary CElms |
| PCA_ALEMT |  | PCA_ALEMT |  | CHAR | 2 | 0 | Method for Distributing Profit Centers Using ALE |
| PCA_VALU |  | VALUTYP |  | NUMC | 1 | 0 | Valuation View |
| CVPROF |  | CVPROF | TCVPROF | CHAR | 4 | 0 | Currency and Valuation Profile |
| CVACT |  | CVACT |  | CHAR | 1 | 0 | Ind.: Currency and Valuation Profile Active |
| VNAME |  | CO_VNAME | USR02 | CHAR | 12 | 0 | Person Responsible for the Controlling Area |
| PCA_ACC_DIFF |  | PCA_ACCOUNT_VAL_DIFF |  | CHAR | 1 | 0 | Account control when transferring valuation differences |
| TP_VALOHB |  | VALUTYP_OH_BASE |  | NUMC | 1 | 0 | Valuation View for Calculation Base |
| DEFPRCTR |  | FAGL_DEFPRCTR | CEPC | CHAR | 10 | 0 | Default Profit Center for Nonassigned Processes |
| AUTH_USE_NO_STD |  | AUTH_USE_NO_STD |  | CHAR | 1 | 0 | Do Not Use Standard Hierarchy for Authorizations |
| AUTH_USE_ADD1 |  | AUTH_USE_ADD1 |  | CHAR | 1 | 0 | Use First Alternative Hierarchy for Authorizations |
| AUTH_USE_ADD2 |  | AUTH_USE_ADD2 |  | CHAR | 1 | 0 | Use Second Alternative Hierarchy for Authorizations |
| AUTH_KE_NO_STD |  | AUTH_USE_NO_STD |  | CHAR | 1 | 0 | Do Not Use Standard Hierarchy for Authorizations |
| AUTH_KE_USE_ADD1 |  | AUTH_USE_ADD1 |  | CHAR | 1 | 0 | Use First Alternative Hierarchy for Authorizations |
| AUTH_KE_USE_ADD2 |  | AUTH_USE_ADD2 |  | CHAR | 1 | 0 | Use Second Alternative Hierarchy for Authorizations |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| BLART | TKA01 | MANDT | T003 | MANDT |
| BLART | TKA01 | BLART | T003 | BLART |
| CVPROF | TKA01 | CVPROF | TCVPROF | CVPROF |
| CVPROF | TKA01 | MANDT | TCVPROF | MANDT |
| DEFPRCTR | TKA01 | MANDT | CEPC | MANDT |
| DEFPRCTR | TKA01 | DEFPRCTR | CEPC | PRCTR |
| DEFPRCTR | * |  | CEPC | DATBI |
| DEFPRCTR | TKA01 | KOKRS | CEPC | KOKRS |
| DPRCT | * |  | CEPC | DATBI |
| DPRCT | TKA01 | KOKRS | CEPC | KOKRS |
| DPRCT | TKA01 | MANDT | CEPC | MANDT |
| DPRCT | TKA01 | DPRCT | CEPC | PRCTR |
| ERKRS | TKA01 | MANDT | TKEB | MANDT |
| ERKRS | TKA01 | ERKRS | TKEB | ERKRS |
| FIKRS | TKA01 | MANDT | FM01 | MANDT |
| FIKRS | TKA01 | FIKRS | FM01 | FIKRS |
| KSTAR_FID | TKA01 | MANDT | CSKA | MANDT |
| KSTAR_FID | TKA01 | KTOPL | CSKA | KTOPL |
| KSTAR_FID | TKA01 | KSTAR_FID | CSKA | KSTAR |
| KSTAR_FIN | TKA01 | MANDT | CSKA | MANDT |
| KSTAR_FIN | TKA01 | KTOPL | CSKA | KTOPL |
| KSTAR_FIN | TKA01 | KSTAR_FIN | CSKA | KSTAR |
| KTOPL | TKA01 | MANDT | T004 | MANDT |
| KTOPL | TKA01 | KTOPL | T004 | KTOPL |
| LMONA | TKA01 | LMONA | T009 | PERIV |
| LMONA | TKA01 | MANDT | T009 | MANDT |
| LOGSYSTEM | TKA01 | LOGSYSTEM | TBDLS | LOGSYS |
| MANDT | TKA01 | MANDT | T000 | MANDT |
| MD_LOGSYSTEM | TKA01 | MD_LOGSYSTEM | TBDLS | LOGSYS |
| PCACUR | TKA01 | MANDT | TCURC | MANDT |
| PCACUR | TKA01 | PCACUR | TCURC | WAERS |
| PCLDG | TKA01 | MANDT | T881 | MANDT |
| PCLDG | TKA01 | PCLDG | T881 | RLDNR |
| VNAME | TKA01 | MANDT | USR02 | MANDT |
| VNAME | TKA01 | VNAME | USR02 | BNAME |
| WAERS | TKA01 | MANDT | TCURC | MANDT |
| WAERS | TKA01 | WAERS | TCURC | WAERS |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/tka01.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
