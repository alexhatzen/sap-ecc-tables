---
table_name: MSPR
module: MM
short_description: "Project Stock"
source_url: https://leanx.eu/en/sap/table/mspr.html
scraped_date: 2026-07-27
field_count: 31
key_field_count: 7
fk_relationship_count: 18
---

# MSPR — Project Stock

## Overview
MSPR (Project Stock) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link MSPR to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| MATNR | Y | MATNR | MARA | CHAR | 18 | 0 | Material Number |
| WERKS | Y | WERKS_D | MARC | CHAR | 4 | 0 | Plant |
| LGORT | Y | LGORT_D | MARD | CHAR | 4 | 0 | Storage Location |
| CHARG | Y | CHARG_D | MCHA | CHAR | 10 | 0 | Batch Number |
| SOBKZ | Y | SOBKZ | T148 | CHAR | 1 | 0 | Special Stock Indicator |
| PSPNR | Y | PS_PSP_PNR | PRPS | NUMC | 8 | 0 | Work Breakdown Structure Element (WBS Element) |
| LFGJA |  | LFGJA |  | NUMC | 4 | 0 | Fiscal Year of Current Period |
| LFMON |  | LFMON |  | NUMC | 2 | 0 | Current period (posting period) |
| PRSPR |  | SPERR |  | CHAR | 1 | 0 | Physical Inventory Blocking Indicator |
| PRLAB |  | LABST |  | QUAN | 13 | 3 | Valuated Unrestricted-Use Stock |
| PRINS |  | INSME |  | QUAN | 13 | 3 | Stock in Quality Inspection |
| PRSPE |  | SPEME |  | QUAN | 13 | 3 | Blocked Stock |
| PRVLA |  | VMLAB |  | QUAN | 13 | 3 | Valuated unrestricted-use stock in previous period |
| PRVIN |  | VMINS |  | QUAN | 13 | 3 | Stock in Quality Inspection in Previous Period |
| PRVSP |  | VMSPE |  | QUAN | 13 | 3 | Blocked stock of previous period |
| PRILL |  | KZILL |  | CHAR | 3 | 0 | Physical inventory indicator for whse stock in current year |
| PRILQ |  | KZILQ |  | CHAR | 3 | 0 | Phys. inventory ind. f. stock in qual. insp. in current year |
| PRILS |  | KZILS |  | CHAR | 3 | 0 | Physical inventory indicator for blocked stock |
| PRVLL |  | KZVLL |  | CHAR | 3 | 0 | Physical inventory indicator for stock in previous year |
| PRVLQ |  | KZVLQ |  | CHAR | 3 | 0 | Phys. inventory ind. f. stock in qual. insp. in prev. period |
| PRVLS |  | KZVLS |  | CHAR | 3 | 0 | Phys. inventory indicator for blocked stock in prev. period |
| PRFLL |  | KZFLL |  | CHAR | 3 | 0 | Physical inventory indicator for stock in following year |
| PRFLQ |  | KZFLQ |  | CHAR | 3 | 0 | Physical inventory indicator, quality insp.stck, follow.yr. |
| PRFLS |  | KZFLS |  | CHAR | 3 | 0 | Phys. inventory ind. for blocked stock in following period |
| PRDLL |  | DLINL |  | DATS | 8 | 0 | Date of Last Posted Count for Unrestricted-Use Stock |
| PREIN |  | EINME |  | QUAN | 13 | 3 | Total Stock of All Restricted Batches |
| PRVEI |  | VMEIN |  | QUAN | 13 | 3 | Restricted-Use Stock in Previous Period |
| ERSDA |  | ERSDA |  | DATS | 8 | 0 | Created On |
| PRJIN |  | GJINV |  | NUMC | 4 | 0 | Fiscal year of current physical inventory indicator |
| PRRUE |  | SBRUE |  | CHAR | 1 | 0 | MxxxH rec. already exists for per. before last of Mxxx per. |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| CHARG | MSPR | WERKS | MCHA | WERKS |
| CHARG | MSPR | CHARG | MCHA | CHARG |
| CHARG | MSPR | MANDT | MCHA | MANDT |
| CHARG | MSPR | MATNR | MCHA | MATNR |
| LGORT | MSPR | MATNR | MARD | MATNR |
| LGORT | MSPR | WERKS | MARD | WERKS |
| LGORT | MSPR | LGORT | MARD | LGORT |
| LGORT | MSPR | MANDT | MARD | MANDT |
| MANDT | MSPR | MANDT | T000 | MANDT |
| MATNR | MSPR | MANDT | MARA | MANDT |
| MATNR | MSPR | MATNR | MARA | MATNR |
| PSPNR | MSPR | MANDT | PRPS | MANDT |
| PSPNR | MSPR | PSPNR | PRPS | PSPNR |
| SOBKZ | MSPR | MANDT | T148 | MANDT |
| SOBKZ | MSPR | SOBKZ | T148 | SOBKZ |
| WERKS | MSPR | MANDT | MARC | MANDT |
| WERKS | MSPR | MATNR | MARC | MATNR |
| WERKS | MSPR | WERKS | MARC | WERKS |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/mspr.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
