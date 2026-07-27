---
table_name: VBFA
module: SD
short_description: "Sales Document Flow"
source_url: https://leanx.eu/en/sap/table/vbfa.html
scraped_date: 2026-07-27
field_count: 43
key_field_count: 6
fk_relationship_count: 26
---

# VBFA — Sales Document Flow

## Overview
VBFA (Sales Document Flow) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link VBFA to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| VBELV | Y | VBELN_VON | VBUK | CHAR | 10 | 0 | Preceding sales and distribution document |
| POSNV | Y | POSNR_VON | VBUP | NUMC | 6 | 0 | Preceding item of an SD document |
| VBELN | Y | VBELN_NACH | VBUK | CHAR | 10 | 0 | Subsequent sales and distribution document |
| POSNN | Y | POSNR_NACH | VBUP | NUMC | 6 | 0 | Subsequent item of an SD document |
| VBTYP_N | Y | VBTYP_N |  | CHAR | 1 | 0 | Document category of subsequent document |
| RFMNG |  | RFMNG |  | QUAN | 15 | 3 | Referenced quantity in base unit of measure |
| MEINS |  | MEINS | T006 | UNIT | 3 | 0 | Base Unit of Measure |
| RFWRT |  | RFWRT |  | CURR | 15 | 2 | Reference value |
| WAERS |  | WAERS_V | TCURC | CUKY | 5 | 0 | Statistics currency |
| VBTYP_V |  | VBTYP_V |  | CHAR | 1 | 0 | Document category of preceding SD document |
| PLMIN |  | PLMIN |  | CHAR | 1 | 0 | Quantity is calculated positively, negatively or not at all |
| TAQUI |  | TAQUI |  | CHAR | 1 | 0 | ID: MM-WM transfer order confirmed |
| ERDAT |  | ERDAT |  | DATS | 8 | 0 | Date on Which Record Was Created |
| ERZET |  | ERZET |  | TIMS | 6 | 0 | Entry time |
| MATNR |  | MATNR | MARA | CHAR | 18 | 0 | Material Number |
| BWART |  | BWART | T156 | CHAR | 3 | 0 | Movement Type (Inventory Management) |
| BDART |  | BDART |  | CHAR | 2 | 0 | Requirement type |
| PLART |  | PLART |  | CHAR | 1 | 0 | Planning type |
| STUFE |  | STUFE_VBFA |  | NUMC | 2 | 0 | Level of the document flow record |
| LGNUM |  | LGNUM | T300 | CHAR | 3 | 0 | Warehouse Number / Warehouse Complex |
| AEDAT |  | AEDAT |  | DATS | 8 | 0 | Changed On |
| FKTYP |  | FKTYP |  | CHAR | 1 | 0 | Billing category |
| BRGEW |  | BRGEW_15 |  | QUAN | 15 | 3 | Gross weight |
| GEWEI |  | GEWEI |  | UNIT | 3 | 0 | Weight Unit |
| VOLUM |  | VOLUM_15 |  | QUAN | 15 | 3 | Volume |
| VOLEH |  | VOLEH |  | UNIT | 3 | 0 | Volume unit |
| FPLNR |  | FPLNR | FPLA | CHAR | 10 | 0 | Billing plan number / invoicing plan number |
| FPLTR |  | FPLTR |  | NUMC | 6 | 0 | Item for billing plan/invoice plan/payment cards |
| RFMNG_FLO |  | RFMNG_FLTV |  | FLTP | 16 | 16 | Referenced quantity in sales unit (float) |
| RFMNG_FLT |  | RFMNG_FLT |  | FLTP | 16 | 16 | Referenced quantity in base unit of measure (float) |
| VRKME |  | VRKME | T006 | UNIT | 3 | 0 | Sales unit |
| ABGES |  | ABGES_CM |  | FLTP | 16 | 16 | Guaranteed (factor between 0 and 1) |
| SOBKZ |  | SOBKZ |  | CHAR | 1 | 0 | Special Stock Indicator |
| SONUM |  | LVS_SONUM |  | CHAR | 16 | 0 | Special Stock Number |
| KZBEF |  | LVS_KZBEF |  | CHAR | 1 | 0 | Indicator Inventory Management active |
| NTGEW |  | NTGEW |  | QUAN | 13 | 3 | Net Weight |
| LOGSYS |  | LOGSYS | TBDLS | CHAR | 10 | 0 | Logical system |
| WBSTA |  | WBSTA |  | CHAR | 1 | 0 | Goods movement status |
| CMETH |  | OIB_CMETH |  | CHAR | 1 | 0 | Quantity Conversion Method |
| MJAHR |  | MJAHR |  | NUMC | 4 | 0 | Material Document Year |
| VBTYPEXT_V |  | TDD_VBTYP_EXT_V |  | CHAR | 4 | 0 | Extension of SD document category of preceding document |
| VBTYPEXT_N |  | TDD_VBTYP_EXT_N |  | CHAR | 4 | 0 | Extension of Subsequent SD Document Category |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| BWART | VBFA | MANDT | T156 | MANDT |
| BWART | VBFA | BWART | T156 | BWART |
| FPLNR | VBFA | MANDT | FPLA | MANDT |
| FPLNR | VBFA | FPLNR | FPLA | FPLNR |
| LGNUM | VBFA | MANDT | T300 | MANDT |
| LGNUM | VBFA | LGNUM | T300 | LGNUM |
| LOGSYS | VBFA | LOGSYS | TBDLS | LOGSYS |
| MANDT | VBFA | MANDT | T000 | MANDT |
| MATNR | VBFA | MANDT | MARA | MANDT |
| MATNR | VBFA | MATNR | MARA | MATNR |
| MEINS | VBFA | MEINS | T006 | MSEHI |
| MEINS | VBFA | MANDT | T006 | MANDT |
| POSNN | VBFA | POSNN | VBUP | POSNR |
| POSNN | VBFA | MANDT | VBUP | MANDT |
| POSNN | VBFA | VBELN | VBUP | VBELN |
| POSNV | VBFA | MANDT | VBUP | MANDT |
| POSNV | VBFA | VBELV | VBUP | VBELN |
| POSNV | VBFA | POSNV | VBUP | POSNR |
| VBELN | VBFA | MANDT | VBUK | MANDT |
| VBELN | VBFA | VBELN | VBUK | VBELN |
| VBELV | VBFA | MANDT | VBUK | MANDT |
| VBELV | VBFA | VBELV | VBUK | VBELN |
| VRKME | VBFA | MANDT | T006 | MANDT |
| VRKME | VBFA | VRKME | T006 | MSEHI |
| WAERS | VBFA | MANDT | TCURC | MANDT |
| WAERS | VBFA | WAERS | TCURC | WAERS |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/vbfa.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
