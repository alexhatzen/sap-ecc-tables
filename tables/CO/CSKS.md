---
table_name: CSKS
module: CO
short_description: "Cost Center Master Data"
source_url: https://leanx.eu/en/sap/table/csks.html
scraped_date: 2026-07-27
field_count: 73
key_field_count: 4
fk_relationship_count: 70
---

# CSKS — Cost Center Master Data

## Overview
CSKS (Cost Center Master Data) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link CSKS to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT |  | CLNT | 3 | 0 | Client |
| KOKRS | Y | KOKRS | TKA01 | CHAR | 4 | 0 | Controlling Area |
| KOSTL | Y | KOSTL |  | CHAR | 10 | 0 | Cost Center |
| DATBI | Y | DATBI |  | DATS | 8 | 0 | Valid To Date |
| DATAB |  | DATAB |  | DATS | 8 | 0 | Valid-From Date |
| BKZKP |  | BKZKP |  | CHAR | 1 | 0 | Lock Indicator for Actual Primary Postings |
| PKZKP |  | PKZKP |  | CHAR | 1 | 0 | Lock Indicator for Plan Primary Costs |
| BUKRS |  | BUKRS | T001 | CHAR | 4 | 0 | Company Code |
| GSBER |  | GSBER | TGSB | CHAR | 4 | 0 | Business Area |
| KOSAR |  | KOSAR | TKA05 | CHAR | 1 | 0 | Cost Center Category |
| VERAK |  | VERAK |  | CHAR | 20 | 0 | Person Responsible |
| VERAK_USER |  | VERAK_USER | USR02 | CHAR | 12 | 0 | User Responsible |
| WAERS |  | WAERS | TCURC | CUKY | 5 | 0 | Currency Key |
| KALSM |  | AUFKALSM | T683 | CHAR | 6 | 0 | Costing Sheet |
| TXJCD |  | TXJCD | TTXJ | CHAR | 15 | 0 | Tax Jurisdiction |
| PRCTR |  | PRCTR |  | CHAR | 10 | 0 | Profit Center |
| WERKS |  | WERKS_D | T001W | CHAR | 4 | 0 | Plant |
| LOGSYSTEM |  | LOGSYSTEM | TBDLS | CHAR | 10 | 0 | Logical System |
| ERSDA |  | ERFDT |  | DATS | 8 | 0 | Created on |
| USNAM |  | ERFNM |  | CHAR | 12 | 0 | Entered by |
| BKZKS |  | BKZKS |  | CHAR | 1 | 0 | Lock Indicator for Actual Secondary Costs |
| BKZER |  | BKZER |  | CHAR | 1 | 0 | Lock Indicator for Actual Revenue Postings |
| BKZOB |  | BKZOB |  | CHAR | 1 | 0 | Lock Indicator for Commitment Update |
| PKZKS |  | PKZKS |  | CHAR | 1 | 0 | Lock Indicator for Plan Secondary Costs |
| PKZER |  | PKZER |  | CHAR | 1 | 0 | Lock Indicator for Planning Revenues |
| VMETH |  | VMETH |  | CHAR | 2 | 0 | Indicator for Allowed Allocation Methods |
| MGEFL |  | MGEFL |  | CHAR | 1 | 0 | Indicator for Recording Consumption Quantities |
| ABTEI |  | ABTEI |  | CHAR | 12 | 0 | Department |
| NKOST |  | NKOST |  | CHAR | 10 | 0 | Subsequent cost center |
| KVEWE |  | KVEWE | T681V | CHAR | 1 | 0 | Usage of the condition table |
| KAPPL |  | KAPPL | T681A | CHAR | 2 | 0 | Application |
| KOSZSCHL |  | KOSZSCHL |  | CHAR | 6 | 0 | CO-CCA Overhead Key |
| LAND1 |  | LAND1 | T005 | CHAR | 3 | 0 | Country Key |
| ANRED |  | ANRED |  | CHAR | 15 | 0 | Title |
| NAME1 |  | NAME1_GP |  | CHAR | 35 | 0 | Name 1 |
| NAME2 |  | NAME2_GP |  | CHAR | 35 | 0 | Name 2 |
| NAME3 |  | NAME3_GP |  | CHAR | 35 | 0 | Name 3 |
| NAME4 |  | NAME4_GP |  | CHAR | 35 | 0 | Name 4 |
| ORT01 |  | ORT01_GP |  | CHAR | 35 | 0 | City |
| ORT02 |  | ORT02_GP |  | CHAR | 35 | 0 | District |
| STRAS |  | STRAS_GP |  | CHAR | 35 | 0 | House number and street |
| PFACH |  | PFACH |  | CHAR | 10 | 0 | PO Box |
| PSTLZ |  | PSTLZ |  | CHAR | 10 | 0 | Postal Code |
| PSTL2 |  | PSTL2 |  | CHAR | 10 | 0 | P.O. Box Postal Code |
| REGIO |  | REGIO | T005S | CHAR | 3 | 0 | Region (State, Province, County) |
| SPRAS |  | SPRAS | T002 | LANG | 1 | 0 | Language Key |
| TELBX |  | TELBX |  | CHAR | 15 | 0 | Telebox number |
| TELF1 |  | TELF1 |  | CHAR | 16 | 0 | First telephone number |
| TELF2 |  | TELF2 |  | CHAR | 16 | 0 | Second telephone number |
| TELFX |  | TELFX |  | CHAR | 31 | 0 | Fax Number |
| TELTX |  | TELTX |  | CHAR | 30 | 0 | Teletex number |
| TELX1 |  | TELX1 |  | CHAR | 30 | 0 | Telex number |
| DATLT |  | DATLT |  | CHAR | 14 | 0 | Data communication line no. |
| DRNAM |  | KDNAM |  | CHAR | 4 | 0 | Printer destination for CCtr report |
| KHINR |  | KHINR |  | CHAR | 12 | 0 | Standard Hierarchy Area |
| CCKEY |  | CCKEY |  | CHAR | 23 | 0 | Cost collector key |
| KOMPL |  | KSKOM |  | CHAR | 1 | 0 | Completion flag for the cost center master record |
| STAKZ |  | STAKZ |  | CHAR | 1 | 0 | Indicator. object is statistical |
| OBJNR |  | J_OBJNR | ONR00 | CHAR | 22 | 0 | Object number |
| FUNKT |  | FUNKT_DLK |  | CHAR | 3 | 0 | Function of cost center |
| AFUNK |  | AFUNK_DLK |  | CHAR | 3 | 0 | Alternative function of cost center |
| CPI_TEMPL |  | CCA_TEMPL_CPI | COTPL | CHAR | 10 | 0 | Template for Activity-Independent Formula Planning |
| CPD_TEMPL |  | CCA_TEMPL_CPD | COTPL | CHAR | 10 | 0 | Template for Activity-Dependent Formula Planning |
| FUNC_AREA |  | FKBER | TFKB | CHAR | 16 | 0 | Functional Area |
| SCI_TEMPL |  | CCA_TEMPL_SCI | COTPL | CHAR | 10 | 0 | Template: Activity-Independent Allocation to Cost Center |
| SCD_TEMPL |  | CCA_TEMPL_SCD | COTPL | CHAR | 10 | 0 | Template: Activity-Dependent Allocation to Cost Center |
| VNAME |  | JV_NAME | T8JV | CHAR | 6 | 0 | Joint Venture |
| RECID |  | JV_RECIND | T8JJ | CHAR | 2 | 0 | Recovery Indicator |
| ETYPE |  | JV_ETYPE | T8JG | CHAR | 3 | 0 | Equity type |
| JV_OTYPE |  | JV_OTYPE |  | CHAR | 4 | 0 | Joint Venture Object Type |
| JV_JIBCL |  | JV_JIBCL | T8J6A | CHAR | 3 | 0 | JIB/JIBE Class |
| JV_JIBSA |  | JV_JIBSA | T8J6C | CHAR | 5 | 0 | JIB/JIBE Subclass A |
| FERC_IND |  | FE_IND | FERC_C7 | CHAR | 4 | 0 | Regulatory indicator |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| BUKRS | CSKS | MANDT | T001 | MANDT |
| BUKRS | CSKS | BUKRS | T001 | BUKRS |
| CPD_TEMPL | SY | MANDT | COTPL | MANDT |
| CPD_TEMPL | CSKSZ | KOKRS | COTPL | KOKRS |
| CPD_TEMPL | 'CPD' |  | COTPL | CLASS |
| CPD_TEMPL | CSKS | CPD_TEMPL | COTPL | TEMPLATE |
| CPI_TEMPL | 'CPI' |  | COTPL | CLASS |
| CPI_TEMPL | CSKS | CPI_TEMPL | COTPL | TEMPLATE |
| CPI_TEMPL | SY | MANDT | COTPL | MANDT |
| CPI_TEMPL | CSKSZ | KOKRS | COTPL | KOKRS |
| ETYPE | SYST | MANDT | T8JG | MANDT |
| ETYPE | GJV_OBJDAT | BUKRS | T8JG | BUKRS |
| ETYPE | CSKS | VNAME | T8JG | VNAME |
| ETYPE | CSKS | ETYPE | T8JG | ETYPE |
| ETYPE | * |  | T8JG | FDATE |
| FERC_IND | CSKS | MANDT | FERC_C7 | MANDT |
| FERC_IND | CSKS | FERC_IND | FERC_C7 | IND |
| FUNC_AREA | SY | MANDT | TFKB | MANDT |
| FUNC_AREA | CSKS | FUNC_AREA | TFKB | FKBER |
| GSBER | CSKS | MANDT | TGSB | MANDT |
| GSBER | CSKS | GSBER | TGSB | GSBER |
| JV_JIBCL | CSKS | JV_JIBCL | T8J6A | CLASS |
| JV_JIBCL | SYST | MANDT | T8J6A | MANDT |
| JV_JIBCL | GJV_OBJDAT | BUKRS | T8J6A | BUKRS |
| JV_JIBSA | SYST | MANDT | T8J6C | MANDT |
| JV_JIBSA | GJV_OBJDAT | BUKRS | T8J6C | BUKRS |
| JV_JIBSA | CSKS | JV_JIBCL | T8J6C | CLASS |
| JV_JIBSA | CSKS | JV_JIBSA | T8J6C | SUBCLASS |
| KALSM | CSKS | MANDT | T683 | MANDT |
| KALSM | 'A' |  | T683 | KVEWE |
| KALSM | 'KA' |  | T683 | KAPPL |
| KALSM | CSKS | KALSM | T683 | KALSM |
| KAPPL | CSKS | KAPPL | T681A | KAPPL |
| KOKRS | CSKS | MANDT | TKA01 | MANDT |
| KOKRS | CSKS | KOKRS | TKA01 | KOKRS |
| KOSAR | CSKS | KOSAR | TKA05 | KOSAR |
| KOSAR | CSKS | MANDT | TKA05 | MANDT |
| KVEWE | CSKS | KVEWE | T681V | KVEWE |
| LAND1 | CSKS | MANDT | T005 | MANDT |
| LAND1 | CSKS | LAND1 | T005 | LAND1 |
| LOGSYSTEM | CSKS | LOGSYSTEM | TBDLS | LOGSYS |
| OBJNR | CSKS | MANDT | ONR00 | MANDT |
| OBJNR | CSKS | OBJNR | ONR00 | OBJNR |
| RECID | SYST | MANDT | T8JJ | MANDT |
| RECID | GJV_OBJDAT | BUKRS | T8JJ | BUKRS |
| RECID | CSKS | RECID | T8JJ | RECID |
| REGIO | CSKS | MANDT | T005S | MANDT |
| REGIO | CSKS | LAND1 | T005S | LAND1 |
| REGIO | CSKS | REGIO | T005S | BLAND |
| SCD_TEMPL | CSKS | SCD_TEMPL | COTPL | TEMPLATE |
| SCD_TEMPL | SY | MANDT | COTPL | MANDT |
| SCD_TEMPL | CSKSZ | KOKRS | COTPL | KOKRS |
| SCD_TEMPL | 'SCD' |  | COTPL | CLASS |
| SCI_TEMPL | SY | MANDT | COTPL | MANDT |
| SCI_TEMPL | CSKSZ | KOKRS | COTPL | KOKRS |
| SCI_TEMPL | 'SCI' |  | COTPL | CLASS |
| SCI_TEMPL | CSKS | SCI_TEMPL | COTPL | TEMPLATE |
| SPRAS | CSKS | SPRAS | T002 | SPRAS |
| TXJCD | CSKS | MANDT | TTXJ | MANDT |
| TXJCD | CSKS | KALSM | TTXJ | KALSM |
| TXJCD | CSKS | TXJCD | TTXJ | TXJCD |
| VERAK_USER | * |  | USR02 | MANDT |
| VERAK_USER | CSKS | VERAK_USER | USR02 | BNAME |
| VNAME | SYST | MANDT | T8JV | MANDT |
| VNAME | GJV_OBJDAT | BUKRS | T8JV | BUKRS |
| VNAME | CSKS | VNAME | T8JV | VNAME |
| WAERS | CSKS | MANDT | TCURC | MANDT |
| WAERS | CSKS | WAERS | TCURC | WAERS |
| WERKS | CSKS | MANDT | T001W | MANDT |
| WERKS | CSKS | WERKS | T001W | WERKS |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/csks.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
