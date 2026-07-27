---
table_name: MVER
module: MM
short_description: "Material Consumption"
source_url: https://leanx.eu/en/sap/table/mver.html
scraped_date: 2026-07-27
field_count: 58
key_field_count: 6
fk_relationship_count: 6
---

# MVER — Material Consumption

## Overview
MVER (Material Consumption) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link MVER to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| MATNR | Y | MATNR | MARA | CHAR | 18 | 0 | Material Number |
| WERKS | Y | WERKS_D | MARC | CHAR | 4 | 0 | Plant |
| GJAHR | Y | GJAHR |  | NUMC | 4 | 0 | Fiscal Year |
| PERKZ | Y | PERKZ |  | CHAR | 1 | 0 | Period Indicator |
| ZAHLR | Y | DZAHLR |  | NUMC | 2 | 0 | Number of follow-on records in Table MVER |
| GSV01 |  | GSVBR |  | QUAN | 13 | 3 | Total consumption |
| GSV02 |  | GSVBR |  | QUAN | 13 | 3 | Total consumption |
| GSV03 |  | GSVBR |  | QUAN | 13 | 3 | Total consumption |
| GSV04 |  | GSVBR |  | QUAN | 13 | 3 | Total consumption |
| GSV05 |  | GSVBR |  | QUAN | 13 | 3 | Total consumption |
| GSV06 |  | GSVBR |  | QUAN | 13 | 3 | Total consumption |
| GSV07 |  | GSVBR |  | QUAN | 13 | 3 | Total consumption |
| GSV08 |  | GSVBR |  | QUAN | 13 | 3 | Total consumption |
| GSV09 |  | GSVBR |  | QUAN | 13 | 3 | Total consumption |
| GSV10 |  | GSVBR |  | QUAN | 13 | 3 | Total consumption |
| GSV11 |  | GSVBR |  | QUAN | 13 | 3 | Total consumption |
| GSV12 |  | GSVBR |  | QUAN | 13 | 3 | Total consumption |
| GSV13 |  | GSVBR |  | QUAN | 13 | 3 | Total consumption |
| UNV01 |  | UNVBR |  | QUAN | 13 | 3 | Unplanned consumption |
| UNV02 |  | UNVBR |  | QUAN | 13 | 3 | Unplanned consumption |
| UNV03 |  | UNVBR |  | QUAN | 13 | 3 | Unplanned consumption |
| UNV04 |  | UNVBR |  | QUAN | 13 | 3 | Unplanned consumption |
| UNV05 |  | UNVBR |  | QUAN | 13 | 3 | Unplanned consumption |
| UNV06 |  | UNVBR |  | QUAN | 13 | 3 | Unplanned consumption |
| UNV07 |  | UNVBR |  | QUAN | 13 | 3 | Unplanned consumption |
| UNV08 |  | UNVBR |  | QUAN | 13 | 3 | Unplanned consumption |
| UNV09 |  | UNVBR |  | QUAN | 13 | 3 | Unplanned consumption |
| UNV10 |  | UNVBR |  | QUAN | 13 | 3 | Unplanned consumption |
| UNV11 |  | UNVBR |  | QUAN | 13 | 3 | Unplanned consumption |
| UNV12 |  | UNVBR |  | QUAN | 13 | 3 | Unplanned consumption |
| UNV13 |  | UNVBR |  | QUAN | 13 | 3 | Unplanned consumption |
| MGV01 |  | MGVBR |  | QUAN | 13 | 3 | Manually corrected total consumption |
| MGV02 |  | MGVBR |  | QUAN | 13 | 3 | Manually corrected total consumption |
| MGV03 |  | MGVBR |  | QUAN | 13 | 3 | Manually corrected total consumption |
| MGV04 |  | MGVBR |  | QUAN | 13 | 3 | Manually corrected total consumption |
| MGV05 |  | MGVBR |  | QUAN | 13 | 3 | Manually corrected total consumption |
| MGV06 |  | MGVBR |  | QUAN | 13 | 3 | Manually corrected total consumption |
| MGV07 |  | MGVBR |  | QUAN | 13 | 3 | Manually corrected total consumption |
| MGV08 |  | MGVBR |  | QUAN | 13 | 3 | Manually corrected total consumption |
| MGV09 |  | MGVBR |  | QUAN | 13 | 3 | Manually corrected total consumption |
| MGV10 |  | MGVBR |  | QUAN | 13 | 3 | Manually corrected total consumption |
| MGV11 |  | MGVBR |  | QUAN | 13 | 3 | Manually corrected total consumption |
| MGV12 |  | MGVBR |  | QUAN | 13 | 3 | Manually corrected total consumption |
| MGV13 |  | MGVBR |  | QUAN | 13 | 3 | Manually corrected total consumption |
| MUV01 |  | MUVBR |  | QUAN | 13 | 3 | Manually corrected unplanned consumption |
| MUV02 |  | MUVBR |  | QUAN | 13 | 3 | Manually corrected unplanned consumption |
| MUV03 |  | MUVBR |  | QUAN | 13 | 3 | Manually corrected unplanned consumption |
| MUV04 |  | MUVBR |  | QUAN | 13 | 3 | Manually corrected unplanned consumption |
| MUV05 |  | MUVBR |  | QUAN | 13 | 3 | Manually corrected unplanned consumption |
| MUV06 |  | MUVBR |  | QUAN | 13 | 3 | Manually corrected unplanned consumption |
| MUV07 |  | MUVBR |  | QUAN | 13 | 3 | Manually corrected unplanned consumption |
| MUV08 |  | MUVBR |  | QUAN | 13 | 3 | Manually corrected unplanned consumption |
| MUV09 |  | MUVBR |  | QUAN | 13 | 3 | Manually corrected unplanned consumption |
| MUV10 |  | MUVBR |  | QUAN | 13 | 3 | Manually corrected unplanned consumption |
| MUV11 |  | MUVBR |  | QUAN | 13 | 3 | Manually corrected unplanned consumption |
| MUV12 |  | MUVBR |  | QUAN | 13 | 3 | Manually corrected unplanned consumption |
| MUV13 |  | MUVBR |  | QUAN | 13 | 3 | Manually corrected unplanned consumption |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| MANDT | MVER | MANDT | T000 | MANDT |
| MATNR | MVER | MANDT | MARA | MANDT |
| MATNR | MVER | MATNR | MARA | MATNR |
| WERKS | MVER | MANDT | MARC | MANDT |
| WERKS | MVER | MATNR | MARC | MATNR |
| WERKS | MVER | WERKS | MARC | WERKS |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/mver.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
