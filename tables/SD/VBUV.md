---
table_name: VBUV
module: SD
short_description: "Sales Document: Incompletion Log"
source_url: https://leanx.eu/en/sap/table/vbuv.html
scraped_date: 2026-07-27
field_count: 10
key_field_count: 8
fk_relationship_count: 16
---

# VBUV — Sales Document: Incompletion Log

## Overview
VBUV (Sales Document: Incompletion Log) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link VBUV to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| VBELN | Y | VBELN | VBUK | CHAR | 10 | 0 | Sales and Distribution Document Number |
| POSNR | Y | POSNR | VBUP | NUMC | 6 | 0 | Item number of the SD document |
| ETENR | Y | ETENR | VBEP | NUMC | 4 | 0 | Delivery Schedule Line Number |
| PARVW | Y | PARVW | TPAR | CHAR | 2 | 0 | Partner Function |
| TDID | Y | TDID |  | CHAR | 4 | 0 | Text ID |
| TBNAM | Y | TBNAM_VB |  | CHAR | 30 | 0 | Table for documents in sales and distribution |
| FDNAM | Y | FDNAM_VB |  | CHAR | 30 | 0 | Document field name |
| FEHGR |  | FEHGR | TVUV | CHAR | 2 | 0 | Incompletion procedure for sales document |
| STATG |  | STATG | TVUVS | CHAR | 2 | 0 | Status group |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| ETENR | VBUV | MANDT | VBEP | MANDT |
| ETENR | VBUV | VBELN | VBEP | VBELN |
| ETENR | VBUV | POSNR | VBEP | POSNR |
| ETENR | VBUV | ETENR | VBEP | ETENR |
| FEHGR | VBUV | MANDT | TVUV | MANDT |
| FEHGR | VBUV | FEHGR | TVUV | FEHGR |
| MANDT | VBUV | MANDT | T000 | MANDT |
| PARVW | VBUV | MANDT | TPAR | MANDT |
| PARVW | VBUV | PARVW | TPAR | PARVW |
| POSNR | VBUV | MANDT | VBUP | MANDT |
| POSNR | VBUV | VBELN | VBUP | VBELN |
| POSNR | VBUV | POSNR | VBUP | POSNR |
| STATG | VBUV | STATG | TVUVS | STATG |
| STATG | VBUV | MANDT | TVUVS | MANDT |
| VBELN | VBUV | MANDT | VBUK | MANDT |
| VBELN | VBUV | VBELN | VBUK | VBELN |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/vbuv.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
