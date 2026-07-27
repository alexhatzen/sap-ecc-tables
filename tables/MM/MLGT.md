---
table_name: MLGT
module: MM
short_description: "Material Data for Each Storage Type"
source_url: https://leanx.eu/en/sap/table/mlgt.html
scraped_date: 2026-07-27
field_count: 12
key_field_count: 4
fk_relationship_count: 17
---

# MLGT — Material Data for Each Storage Type

## Overview
MLGT (Material Data for Each Storage Type) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link MLGT to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| MATNR | Y | MATNR | MARA | CHAR | 18 | 0 | Material Number |
| LGNUM | Y | LGNUM | MLGN | CHAR | 3 | 0 | Warehouse Number / Warehouse Complex |
| LGTYP | Y | LGTYP | T301 | CHAR | 3 | 0 | Storage Type |
| LVORM |  | LVOLT |  | CHAR | 1 | 0 | Deletion flag for all material data of a storage type |
| LGPLA |  | LGPLA | LAGP | CHAR | 10 | 0 | Storage Bin |
| LPMAX |  | MLGT_LPMAX |  | QUAN | 13 | 3 | Maximum storage bin quantity |
| LPMIN |  | MLGT_LPMIN |  | QUAN | 13 | 3 | Minimum storage bin quantity |
| MAMNG |  | MLGT_MAMNG |  | QUAN | 13 | 3 | Control quantity |
| NSMNG |  | MLGT_NSMNG |  | QUAN | 13 | 3 | Replenishment quantity |
| KOBER |  | KOBER | T30A | CHAR | 3 | 0 | Picking Area |
| RDMNG |  | MLGT_RDMNG |  | QUAN | 13 | 3 | Rounding qty |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| KOBER | MLGT | KOBER | T30A | KOBER |
| KOBER | SYST | MANDT | T30A | MANDT |
| KOBER | MLGT | LGNUM | T30A | LGNUM |
| KOBER | MLGT | LGTYP | T30A | LGTYP |
| LGNUM | MLGT | MANDT | MLGN | MANDT |
| LGNUM | MLGT | MATNR | MLGN | MATNR |
| LGNUM | MLGT | LGNUM | MLGN | LGNUM |
| LGPLA | MLGT | MANDT | LAGP | MANDT |
| LGPLA | MLGN | LGNUM | LAGP | LGNUM |
| LGPLA | MLGT | LGTYP | LAGP | LGTYP |
| LGPLA | MLGT | LGPLA | LAGP | LGPLA |
| LGTYP | MLGT | LGNUM | T301 | LGNUM |
| LGTYP | MLGT | LGTYP | T301 | LGTYP |
| LGTYP | MLGT | MANDT | T301 | MANDT |
| MANDT | MLGT | MANDT | T000 | MANDT |
| MATNR | MLGT | MANDT | MARA | MANDT |
| MATNR | MLGT | MATNR | MARA | MATNR |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/mlgt.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
