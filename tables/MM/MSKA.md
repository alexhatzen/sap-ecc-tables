---
table_name: MSKA
module: MM
short_description: "Sales Order Stock"
source_url: https://leanx.eu/en/sap/table/mska.html
scraped_date: 2026-07-27
field_count: 32
key_field_count: 8
fk_relationship_count: 21
---

# MSKA — Sales Order Stock

## Overview
MSKA (Sales Order Stock) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link MSKA to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| MATNR | Y | MATNR | MARA | CHAR | 18 | 0 | Material Number |
| WERKS | Y | WERKS_D | MARC | CHAR | 4 | 0 | Plant |
| LGORT | Y | LGORT_D | MARD | CHAR | 4 | 0 | Storage Location |
| CHARG | Y | CHARG_D | MCHA | CHAR | 10 | 0 | Batch Number |
| SOBKZ | Y | SOBKZ | T148 | CHAR | 1 | 0 | Special Stock Indicator |
| VBELN | Y | VBELN | VBUK | CHAR | 10 | 0 | Sales and Distribution Document Number |
| POSNR | Y | POSNR | VBUP | NUMC | 6 | 0 | Item number of the SD document |
| LFGJA |  | LFGJA |  | NUMC | 4 | 0 | Fiscal Year of Current Period |
| LFMON |  | LFMON |  | NUMC | 2 | 0 | Current period (posting period) |
| KASPR |  | SPERR |  | CHAR | 1 | 0 | Physical Inventory Blocking Indicator |
| KALAB |  | LABST |  | QUAN | 13 | 3 | Valuated Unrestricted-Use Stock |
| KAINS |  | INSME |  | QUAN | 13 | 3 | Stock in Quality Inspection |
| KASPE |  | SPEME |  | QUAN | 13 | 3 | Blocked Stock |
| KAVLA |  | VMLAB |  | QUAN | 13 | 3 | Valuated unrestricted-use stock in previous period |
| KAVIN |  | VMINS |  | QUAN | 13 | 3 | Stock in Quality Inspection in Previous Period |
| KAVSP |  | VMSPE |  | QUAN | 13 | 3 | Blocked stock of previous period |
| KAILL |  | KZILL |  | CHAR | 3 | 0 | Physical inventory indicator for whse stock in current year |
| KAILQ |  | KZILQ |  | CHAR | 3 | 0 | Phys. inventory ind. f. stock in qual. insp. in current year |
| KAILS |  | KZILS |  | CHAR | 3 | 0 | Physical inventory indicator for blocked stock |
| KAVLL |  | KZVLL |  | CHAR | 3 | 0 | Physical inventory indicator for stock in previous year |
| KAVLQ |  | KZVLQ |  | CHAR | 3 | 0 | Phys. inventory ind. f. stock in qual. insp. in prev. period |
| KAVLS |  | KZVLS |  | CHAR | 3 | 0 | Phys. inventory indicator for blocked stock in prev. period |
| KAFLL |  | KZFLL |  | CHAR | 3 | 0 | Physical inventory indicator for stock in following year |
| KAFLQ |  | KZFLQ |  | CHAR | 3 | 0 | Physical inventory indicator, quality insp.stck, follow.yr. |
| KAFLS |  | KZFLS |  | CHAR | 3 | 0 | Phys. inventory ind. for blocked stock in following period |
| KADLL |  | DLINL |  | DATS | 8 | 0 | Date of Last Posted Count for Unrestricted-Use Stock |
| KAEIN |  | EINME |  | QUAN | 13 | 3 | Total Stock of All Restricted Batches |
| KAVEI |  | VMEIN |  | QUAN | 13 | 3 | Restricted-Use Stock in Previous Period |
| ERSDA |  | ERSDA |  | DATS | 8 | 0 | Created On |
| KAJIN |  | GJINV |  | NUMC | 4 | 0 | Fiscal year of current physical inventory indicator |
| KARUE |  | SBRUE |  | CHAR | 1 | 0 | MxxxH rec. already exists for per. before last of Mxxx per. |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| CHARG | MSKA | WERKS | MCHA | WERKS |
| CHARG | MSKA | CHARG | MCHA | CHARG |
| CHARG | MSKA | MANDT | MCHA | MANDT |
| CHARG | MSKA | MATNR | MCHA | MATNR |
| LGORT | MSKA | MATNR | MARD | MATNR |
| LGORT | MSKA | WERKS | MARD | WERKS |
| LGORT | MSKA | LGORT | MARD | LGORT |
| LGORT | MSKA | MANDT | MARD | MANDT |
| MANDT | MSKA | MANDT | T000 | MANDT |
| MATNR | MSKA | MANDT | MARA | MANDT |
| MATNR | MSKA | MATNR | MARA | MATNR |
| POSNR | MSKA | MANDT | VBUP | MANDT |
| POSNR | MSKA | VBELN | VBUP | VBELN |
| POSNR | MSKA | POSNR | VBUP | POSNR |
| SOBKZ | MSKA | MANDT | T148 | MANDT |
| SOBKZ | MSKA | SOBKZ | T148 | SOBKZ |
| VBELN | MSKA | MANDT | VBUK | MANDT |
| VBELN | MSKA | VBELN | VBUK | VBELN |
| WERKS | MSKA | MANDT | MARC | MANDT |
| WERKS | MSKA | MATNR | MARC | MATNR |
| WERKS | MSKA | WERKS | MARC | WERKS |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/mska.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
