---
table_name: MKPF
module: MM
short_description: "Header: Material Document"
source_url: https://leanx.eu/en/sap/table/mkpf.html
scraped_date: 2026-07-27
field_count: 35
key_field_count: 3
fk_relationship_count: 6
---

# MKPF — Header: Material Document

## Overview
MKPF (Header: Material Document) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link MKPF to other SAP tables.

Table MKPF contains all material document headers. A material document is created whenever a material movement occurs within the organisation. A material document contains a header and one or more line items. Header data is stored in table MKPF. Line items are stored in table MSEG . The link between MKPF and MSEG is made on fields MBLNR and MJAHR

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| MBLNR | Y | MBLNR |  | CHAR | 10 | 0 | Number of Material Document |
| MJAHR | Y | MJAHR |  | NUMC | 4 | 0 | Material Document Year |
| VGART |  | VGART | T158V | CHAR | 2 | 0 | Transaction/Event Type |
| BLART |  | BLART | T003 | CHAR | 2 | 0 | Document Type |
| BLAUM |  | BLAUM | T003 | CHAR | 2 | 0 | Document type of revaluation document |
| BLDAT |  | BLDAT |  | DATS | 8 | 0 | Document Date in Document |
| BUDAT |  | BUDAT |  | DATS | 8 | 0 | Posting Date in the Document |
| CPUDT |  | CPUDT |  | DATS | 8 | 0 | Day On Which Accounting Document Was Entered |
| CPUTM |  | CPUTM |  | TIMS | 6 | 0 | Time of Entry |
| AEDAT |  | AEDAT |  | DATS | 8 | 0 | Changed On |
| USNAM |  | USNAM |  | CHAR | 12 | 0 | User name |
| TCODE |  | CHAR4 |  | CHAR | 4 | 0 | Not More Closely Defined Area, Possibly Used for Patchlevels |
| XBLNR |  | XBLNR1 |  | CHAR | 16 | 0 | Reference Document Number |
| BKTXT |  | BKTXT |  | CHAR | 25 | 0 | Document Header Text |
| FRATH |  | FRATH |  | CURR | 13 | 2 | Unplanned delivery costs |
| FRBNR |  | FRBNR1 |  | CHAR | 16 | 0 | Number of Bill of Lading at Time of Goods Receipt |
| WEVER |  | WEVER |  | CHAR | 1 | 0 | Version for Printing GR/GI Slip |
| XABLN |  | XABLN |  | CHAR | 10 | 0 | Goods Receipt/Issue Slip Number |
| AWSYS |  | LOGSYSTEM |  | CHAR | 10 | 0 | Logical System |
| BLA2D |  | BLA2D |  | CHAR | 2 | 0 | Doc. type for additional doc. in purchase account management |
| TCODE2 |  | TCODE |  | CHAR | 20 | 0 | Transaction Code |
| BFWMS |  | BFWMS |  | CHAR | 1 | 0 | Control posting for external WMS |
| EXNUM |  | EXNUM |  | CHAR | 10 | 0 | Number of foreign trade data in MM and SD documents |
| SPE_BUDAT_UHR |  | WAUHR |  | TIMS | 6 | 0 | Time of Goods Issue (Local, Relating to a Plant) |
| SPE_BUDAT_ZONE |  | TZNZONE |  | CHAR | 6 | 0 | Time Zone |
| LE_VBELN |  | VBELN_VL |  | CHAR | 10 | 0 | Delivery |
| SPE_LOGSYS |  | /SPE/_LOGSYS_MD |  | CHAR | 10 | 0 | Logical System of EWM Material Document |
| SPE_MDNUM_EWM |  | /SPE/MDNUM_EWM |  | CHAR | 16 | 0 | Number of Material Document in EWM |
| GTS_CUSREF_NO |  | /SAPSLL/SCREF_SPI |  | CHAR | 35 | 0 | Customs Reference Number for Scrapping |
| FLS_RSTO |  | FLS_RSTO |  | CHAR | 1 | 0 | Store Return with Inbound and Outbound Delivery |
| MSR_ACTIVE |  | MSR_ACTIVE |  | CHAR | 1 | 0 | Advanced Returns Management Active |
| KNUMV |  | KNUMV |  | CHAR | 10 | 0 | Number of the document condition |
| LFSNR |  | LFSNR1 |  | CHAR | 16 | 0 | Number of External Delivery Note |
| OIB_BLTIME |  | OIB_BLTIME |  | TIMS | 6 | 0 | Posting time in the document |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| BLART | MKPF | MANDT | T003 | MANDT |
| BLART | MKPF | BLART | T003 | BLART |
| BLAUM | MKPF | MANDT | T003 | MANDT |
| BLAUM | MKPF | BLAUM | T003 | BLART |
| MANDT | MKPF | MANDT | T000 | MANDT |
| VGART | MKPF | VGART | T158V | VGART |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/mkpf.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
