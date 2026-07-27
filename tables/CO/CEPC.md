---
table_name: CEPC
module: CO
short_description: "Profit Center Master Data Table"
source_url: https://leanx.eu/en/sap/table/cepc.html
scraped_date: 2026-07-27
field_count: 48
key_field_count: 4
fk_relationship_count: 40
---

# CEPC — Profit Center Master Data Table

## Overview
CEPC (Profit Center Master Data Table) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link CEPC to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| PRCTR | Y | PRCTR |  | CHAR | 10 | 0 | Profit Center |
| DATBI | Y | DATBI |  | DATS | 8 | 0 | Valid To Date |
| KOKRS | Y | KOKRS | TKA01 | CHAR | 4 | 0 | Controlling Area |
| DATAB |  | DATAB |  | DATS | 8 | 0 | Valid-From Date |
| ERSDA |  | ERFDT |  | DATS | 8 | 0 | Created on |
| USNAM |  | ERFNM |  | CHAR | 12 | 0 | Entered by |
| MERKMAL |  | FDMERKMAL |  | CHAR | 30 | 0 | Field name of CO-PA characteristic |
| ABTEI |  | ABTEIL |  | CHAR | 12 | 0 | Department |
| VERAK |  | VERAPC |  | CHAR | 20 | 0 | Person Responsible for Profit Center |
| VERAK_USER |  | VERAPC_USER | USR02 | CHAR | 12 | 0 | User Responsible for the Profit Center |
| WAERS |  | WAERS | TCURC | CUKY | 5 | 0 | Currency Key |
| NPRCTR |  | NPRCTR |  | CHAR | 10 | 0 | Successor profit center |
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
| SPRAS |  | SPRAS | T002 | LANG | 1 | 0 | Language Key |
| TELBX |  | TELBX |  | CHAR | 15 | 0 | Telebox number |
| TELF1 |  | TELF1 |  | CHAR | 16 | 0 | First telephone number |
| TELF2 |  | TELF2 |  | CHAR | 16 | 0 | Second telephone number |
| TELFX |  | TELFX |  | CHAR | 31 | 0 | Fax Number |
| TELTX |  | TELTX |  | CHAR | 30 | 0 | Teletex number |
| TELX1 |  | TELX1 |  | CHAR | 30 | 0 | Telex number |
| DATLT |  | DATLT |  | CHAR | 14 | 0 | Data communication line no. |
| DRNAM |  | PCDNAM |  | CHAR | 4 | 0 | Printer name for profit center |
| KHINR |  | PHINR |  | CHAR | 12 | 0 | Profit center area |
| BUKRS |  | BUKRS | T001 | CHAR | 4 | 0 | Company Code |
| VNAME |  | JV_NAME | T8JV | CHAR | 6 | 0 | Joint Venture |
| RECID |  | JV_RECIND | T8JJ | CHAR | 2 | 0 | Recovery Indicator |
| ETYPE |  | JV_ETYPE | T8JE | CHAR | 3 | 0 | Equity type |
| TXJCD |  | TXJCD | TTXJ | CHAR | 15 | 0 | Tax Jurisdiction |
| REGIO |  | REGIO | T005S | CHAR | 3 | 0 | Region (State, Province, County) |
| KVEWE |  | KVEWE | T681V | CHAR | 1 | 0 | Usage of the condition table |
| KAPPL |  | KAPPL | T681A | CHAR | 2 | 0 | Application |
| KALSM |  | KALSM_D | T683 | CHAR | 6 | 0 | Procedure (Pricing, Output Control, Acct. Det., Costing,...) |
| LOGSYSTEM |  | LOGSYSTEM | TBDLS | CHAR | 10 | 0 | Logical System |
| LOCK_IND |  | LOCK_IND |  | CHAR | 1 | 0 | Lock indicator |
| PCA_TEMPLATE |  | PCA_TEMPLATE | COTPL | CHAR | 10 | 0 | Template for Formula Planning in Profit Centers |
| SEGMENT |  | FB_SEGMENT | FAGL_SEGM | CHAR | 10 | 0 | Segment for Segmental Reporting |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| BUKRS | CEPC | MANDT | T001 | MANDT |
| BUKRS | CEPC | BUKRS | T001 | BUKRS |
| ETYPE | CEPC | BUKRS | T8JE | BUKRS |
| ETYPE | CEPC | ETYPE | T8JE | ETYPE |
| ETYPE | CEPC | MANDT | T8JE | MANDT |
| KALSM | CEPC | MANDT | T683 | MANDT |
| KALSM | CEPC | KVEWE | T683 | KVEWE |
| KALSM | CEPC | KAPPL | T683 | KAPPL |
| KALSM | CEPC | KALSM | T683 | KALSM |
| KAPPL | CEPC | KAPPL | T681A | KAPPL |
| KOKRS | CEPC | MANDT | TKA01 | MANDT |
| KOKRS | CEPC | KOKRS | TKA01 | KOKRS |
| KVEWE | CEPC | KVEWE | T681V | KVEWE |
| LAND1 | CEPC | LAND1 | T005 | LAND1 |
| LAND1 | CEPC | MANDT | T005 | MANDT |
| LOGSYSTEM | CEPC | LOGSYSTEM | TBDLS | LOGSYS |
| MANDT | CEPC | MANDT | T000 | MANDT |
| PCA_TEMPLATE | CEPC | MANDT | COTPL | MANDT |
| PCA_TEMPLATE | CEPC | KOKRS | COTPL | KOKRS |
| PCA_TEMPLATE | 'PCA' |  | COTPL | CLASS |
| PCA_TEMPLATE | CEPC | PCA_TEMPLATE | COTPL | TEMPLATE |
| RECID | CEPC | MANDT | T8JJ | MANDT |
| RECID | CEPC | BUKRS | T8JJ | BUKRS |
| RECID | CEPC | RECID | T8JJ | RECID |
| REGIO | CEPC | MANDT | T005S | MANDT |
| REGIO | CEPC | LAND1 | T005S | LAND1 |
| REGIO | CEPC | REGIO | T005S | BLAND |
| SEGMENT | CEPC | MANDT | FAGL_SEGM | MANDT |
| SEGMENT | CEPC | SEGMENT | FAGL_SEGM | SEGMENT |
| SPRAS | CEPC | SPRAS | T002 | SPRAS |
| TXJCD | CEPC | MANDT | TTXJ | MANDT |
| TXJCD | CEPC | KALSM | TTXJ | KALSM |
| TXJCD | CEPC | TXJCD | TTXJ | TXJCD |
| VERAK_USER | * |  | USR02 | MANDT |
| VERAK_USER | CEPC | VERAK_USER | USR02 | BNAME |
| VNAME | CEPC | MANDT | T8JV | MANDT |
| VNAME | CEPC | BUKRS | T8JV | BUKRS |
| VNAME | CEPC | VNAME | T8JV | VNAME |
| WAERS | CEPC | WAERS | TCURC | WAERS |
| WAERS | CEPC | MANDT | TCURC | MANDT |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/cepc.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
