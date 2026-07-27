---
table_name: MAPL
module: PP
short_description: "Assignment of Task Lists to Materials"
source_url: https://leanx.eu/en/sap/table/mapl.html
scraped_date: 2026-07-27
field_count: 25
key_field_count: 8
fk_relationship_count: 22
---

# MAPL — Assignment of Task Lists to Materials

## Overview
MAPL (Assignment of Task Lists to Materials) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link MAPL to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| MATNR | Y | MATNR | MARA | CHAR | 18 | 0 | Material Number |
| WERKS | Y | WERKS_D | T001W | CHAR | 4 | 0 | Plant |
| PLNTY | Y | PLNTY | TCA01 | CHAR | 1 | 0 | Task List Type |
| PLNNR | Y | PLNNR |  | CHAR | 8 | 0 | Key for Task List Group |
| PLNAL | Y | PLNAL |  | CHAR | 2 | 0 | Group Counter |
| ZKRIZ | Y | DZKRIZ |  | NUMC | 7 | 0 | Counter for additional criteria |
| ZAEHL | Y | CIM_COUNT |  | NUMC | 8 | 0 | Internal counter |
| DATUV |  | DATUV |  | DATS | 8 | 0 | Valid-From Date |
| TECHV |  | TECHV |  | CHAR | 12 | 0 | Technical status from |
| AENNR |  | AENNR | AENR | CHAR | 12 | 0 | Change Number |
| LOEKZ |  | LKENZ |  | CHAR | 1 | 0 | Deletion Indicator |
| PARKZ |  | PARKZ |  | CHAR | 1 | 0 | Indicator: inactive changes |
| ANDAT |  | ANDAT |  | DATS | 8 | 0 | Date record created on |
| ANNAM |  | ANNAM |  | CHAR | 12 | 0 | User who created record |
| AEDAT |  | AEDAT |  | DATS | 8 | 0 | Changed On |
| AENAM |  | AENAM |  | CHAR | 12 | 0 | Name of Person Who Changed Object |
| LIFNR |  | ELIFN | LFA1 | CHAR | 10 | 0 | Vendor Account Number |
| KUNR |  | CPKUNR | KNA1 | CHAR | 10 | 0 | Account number of customer |
| SUCHFELD |  | QSUCHFELD |  | CHAR | 20 | 0 | Search Field for Customer-Specific Task List Selection |
| VBELN |  | VBELN_VA | VBUK | CHAR | 10 | 0 | Sales Document |
| POSNR |  | POSNR_VA | VBUP | NUMC | 6 | 0 | Sales Document Item |
| PSPNR |  | CS_PSPNR |  | NUMC | 8 | 0 | Work breakdown structure element (WBS element) |
| MS_OBJECT |  | Q_MS_OBJECT | TQMS2 | CHAR | 30 | 0 | Object for Multiple Specifications |
| MS_OBJTYPE |  | Q_MS_OBJTYPE | TQMS1 | CHAR | 2 | 0 | Type of Object for Multiple Specifications |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| AENNR | MAPL | MANDT | AENR | MANDT |
| AENNR | MAPL | AENNR | AENR | AENNR |
| KUNR | MAPL | MANDT | KNA1 | MANDT |
| KUNR | MAPL | KUNR | KNA1 | KUNNR |
| LIFNR | MAPL | MANDT | LFA1 | MANDT |
| LIFNR | MAPL | LIFNR | LFA1 | LIFNR |
| MANDT | MAPL | MANDT | T000 | MANDT |
| MATNR | MAPL | MANDT | MARA | MANDT |
| MATNR | MAPL | MATNR | MARA | MATNR |
| MS_OBJECT | MAPL | MS_OBJECT | TQMS2 | OBJECT |
| MS_OBJECT | MAPL | MANDT | TQMS2 | MANDT |
| MS_OBJTYPE | MAPL | MANDT | TQMS1 | MANDT |
| MS_OBJTYPE | MAPL | MS_OBJTYPE | TQMS1 | OBJECTTYPE |
| PLNTY | MAPL | MANDT | TCA01 | MANDT |
| PLNTY | MAPL | PLNTY | TCA01 | PLNTY |
| POSNR | MAPL | MANDT | VBUP | MANDT |
| POSNR | MAPL | VBELN | VBUP | VBELN |
| POSNR | MAPL | POSNR | VBUP | POSNR |
| VBELN | MAPL | MANDT | VBUK | MANDT |
| VBELN | MAPL | VBELN | VBUK | VBELN |
| WERKS | MAPL | MANDT | T001W | MANDT |
| WERKS | MAPL | WERKS | T001W | WERKS |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/mapl.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
