---
table_name: MOFF
module: MM
short_description: "Outstanding Material Master Records"
source_url: https://leanx.eu/en/sap/table/moff.html
scraped_date: 2026-07-27
field_count: 14
key_field_count: 12
fk_relationship_count: 26
---

# MOFF — Outstanding Material Master Records

## Overview
MOFF (Outstanding Material Master Records) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link MOFF to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT |  | CLNT | 3 | 0 | Client |
| STATM | Y | STATM | T132 | CHAR | 1 | 0 | Maintenance status of material master record |
| ERSDA | Y | ERSDA |  | DATS | 8 | 0 | Created On |
| WERKS | Y | WERKS_D | T001W | CHAR | 4 | 0 | Plant |
| VKORG | Y | VKORG | TVKO | CHAR | 4 | 0 | Sales Organization |
| VTWEG | Y | VTWEG | TVTW | CHAR | 2 | 0 | Distribution Channel |
| EKORG | Y | EKORG | T024E | CHAR | 4 | 0 | Purchasing Organization |
| BWKEY | Y | BWKEY | T001K | CHAR | 4 | 0 | Valuation Area |
| MATNR | Y | MATNR | MARA | CHAR | 18 | 0 | Material Number |
| LGORT | Y | LGORT_D | T001L | CHAR | 4 | 0 | Storage Location |
| LGNUM | Y | LGNUM | T300 | CHAR | 3 | 0 | Warehouse Number / Warehouse Complex |
| LGTYP | Y | LGTYP | T301 | CHAR | 3 | 0 | Storage Type |
| MTART |  | MTART | T134 | CHAR | 4 | 0 | Material Type |
| MBRSH |  | MBRSH | T137 | CHAR | 1 | 0 | Industry sector |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| BWKEY | MOFF | MANDT | T001K | MANDT |
| BWKEY | MOFF | BWKEY | T001K | BWKEY |
| EKORG | MOFF | MANDT | T024E | MANDT |
| EKORG | MOFF | EKORG | T024E | EKORG |
| LGNUM | MOFF | MANDT | T300 | MANDT |
| LGNUM | MOFF | LGNUM | T300 | LGNUM |
| LGORT | MOFF | LGORT | T001L | LGORT |
| LGORT | MOFF | MANDT | T001L | MANDT |
| LGORT | MOFF | WERKS | T001L | WERKS |
| LGTYP | MOFF | MANDT | T301 | MANDT |
| LGTYP | MOFF | LGNUM | T301 | LGNUM |
| LGTYP | MOFF | LGTYP | T301 | LGTYP |
| MATNR | MOFF | MANDT | MARA | MANDT |
| MATNR | MOFF | MATNR | MARA | MATNR |
| MBRSH | MOFF | MBRSH | T137 | MBRSH |
| MBRSH | MOFF | MANDT | T137 | MANDT |
| MTART | MOFF | MANDT | T134 | MANDT |
| MTART | MOFF | MTART | T134 | MTART |
| STATM | MOFF | MANDT | T132 | MANDT |
| STATM | MOFF | STATM | T132 | STATM |
| VKORG | MOFF | MANDT | TVKO | MANDT |
| VKORG | MOFF | VKORG | TVKO | VKORG |
| VTWEG | MOFF | MANDT | TVTW | MANDT |
| VTWEG | MOFF | VTWEG | TVTW | VTWEG |
| WERKS | MOFF | MANDT | T001W | MANDT |
| WERKS | MOFF | WERKS | T001W | WERKS |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/moff.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
