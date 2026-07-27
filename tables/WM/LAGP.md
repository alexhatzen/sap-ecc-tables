---
table_name: LAGP
module: WM
short_description: "Storage bins"
source_url: https://leanx.eu/en/sap/table/lagp.html
scraped_date: 2026-07-27
field_count: 47
key_field_count: 4
fk_relationship_count: 24
---

# LAGP — Storage bins

## Overview
LAGP (Storage bins) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link LAGP to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT |  | CLNT | 3 | 0 | Client |
| LGNUM | Y | LGNUM | T300 | CHAR | 3 | 0 | Warehouse Number / Warehouse Complex |
| LGTYP | Y | LGTYP | T301 | CHAR | 3 | 0 | Storage Type |
| LGPLA | Y | LGPLA |  | CHAR | 10 | 0 | Storage Bin |
| LGBER |  | LGBER | T302 | CHAR | 3 | 0 | Storage Section |
| LPTYP |  | LVS_LPTYP | T303 | CHAR | 2 | 0 | Storage bin type |
| PLAUF |  | LVS_PLAUF |  | CHAR | 1 | 0 | Section of a storage bin |
| SKZUA |  | LAGP_SKZUA |  | CHAR | 1 | 0 | Blocking Indicator: For Stock Removals (User) |
| SKZUE |  | LAGP_SKZUE |  | CHAR | 1 | 0 | Blocking indicator: for putaways (user) |
| SKZSA |  | LAGP_SKZSA |  | CHAR | 1 | 0 | Blocking Indicator: Current Stock Removal (System) |
| SKZSE |  | LAGP_SKZSE |  | CHAR | 1 | 0 | Blocking indicator: current stock placement (system) |
| SKZSI |  | LAGP_SKZSI |  | CHAR | 1 | 0 | Blocking indicator: current inventory (system) |
| SPGRU |  | LVS_SPGRU | T330 | CHAR | 1 | 0 | Blocking reason |
| ANZQU |  | LAGP_ANZQU |  | DEC | 7 | 0 | Number of quants in storage bin |
| MAXQU |  | LAGP_MAXQU |  | DEC | 7 | 0 | Maximum number of quants in storage bin |
| ANZLE |  | LAGP_ANZLE |  | DEC | 9 | 3 | Number of storage units in storage bin |
| MAXLE |  | LAGP_MAXLE |  | DEC | 5 | 0 | Maximum number of storage units in storage bin |
| KZDYN |  | LVS_KZDYN |  | CHAR | 1 | 0 | Indicator: dynamic storage bin |
| LGEWI |  | LAGP_LGEWI |  | DEC | 11 | 3 | Load Capacity of Storage Bin |
| GEWEI |  | GEWEI | T006 | UNIT | 3 | 0 | Weight Unit |
| MGEWI |  | LAGP_MGEWI |  | DEC | 11 | 3 | Weight of materials in storage bin |
| BDATU |  | LAGP_BDATU |  | DATS | 8 | 0 | Date of last movement |
| BZEIT |  | LAGP_BZEIT |  | TIMS | 6 | 0 | Time of last movement |
| BTANR |  | LAGP_BTANR |  | NUMC | 10 | 0 | Transfer order number of last stock transfer |
| BTAPS |  | LAGP_BTAPS |  | NUMC | 4 | 0 | Item in transfer order of last stock transfer |
| RDATU |  | LAGP_RDATU |  | DATS | 8 | 0 | Date of last bin clearing |
| RZEIT |  | LAGP_RZEIT |  | TIMS | 6 | 0 | Time of last clearing |
| KZINV |  | LVS_KZINV |  | CHAR | 2 | 0 | Inventory method |
| IDATU |  | LAGP_IDATU |  | DATS | 8 | 0 | Date of last inventory for this storage bin |
| IVNUM |  | LVS_IVNUM |  | CHAR | 10 | 0 | Number of system inventory record |
| IVPOS |  | LVS_IVPOS |  | NUMC | 4 | 0 | Item number in inventory document |
| IVIVO |  | LVS_IVIVO |  | CHAR | 1 | 0 | Inventory in preparation |
| KZLER |  | LAGP_KZLER |  | CHAR | 1 | 0 | Indicator whether storage bin is empty |
| KZVOL |  | LAGP_KZVOL |  | CHAR | 1 | 0 | Indicator whether storage bin is full |
| SORLP |  | LAGP_SORLP |  | CHAR | 6 | 0 | Sort field for storage bin (cross-line storage) |
| BRAND |  | LVS_BRAND | T309 | CHAR | 2 | 0 | Fire-containment section |
| UNAME |  | LAGP_UNAME |  | CHAR | 12 | 0 | Last changed by |
| LAEDT |  | LAGP_LAEDT |  | DATS | 8 | 0 | Date of last change |
| LKAPV |  | LAGP_LKAPV |  | DEC | 11 | 3 | Total capacity of storage bin |
| RKAPV |  | LAGP_RKAPV |  | DEC | 11 | 3 | Available capacity in storage bin |
| KOBER |  | KOBER | T30A | CHAR | 3 | 0 | Picking Area |
| REIHF |  | LAGP_REIHF |  | CHAR | 6 | 0 | Sort field for storage bin (TO items, picking) |
| VERIF |  | LAGP_VERIF |  | CHAR | 10 | 0 | Verification Field for Mobile Data Entry |
| LZONE |  | LAGP_LZONE |  | CHAR | 10 | 0 | Zone |
| XCORD |  | LAGP_XCORD |  | QUAN | 10 | 3 | X Coordinate |
| YCORD |  | LAGP_YCORD |  | QUAN | 10 | 3 | Y Coordinate |
| ZCORD |  | LAGP_ZCORD |  | QUAN | 10 | 3 | Z Coordinate |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| BRAND | LAGP | BRAND | T309 | BRAND |
| BRAND | LAGP | MANDT | T309 | MANDT |
| BRAND | LAGP | LGNUM | T309 | LGNUM |
| GEWEI | LAGP | MANDT | T006 | MANDT |
| GEWEI | LAGP | GEWEI | T006 | MSEHI |
| KOBER | LAGP | MANDT | T30A | MANDT |
| KOBER | LAGP | LGNUM | T30A | LGNUM |
| KOBER | LAGP | LGTYP | T30A | LGTYP |
| KOBER | LAGP | KOBER | T30A | KOBER |
| LGBER | LAGP | MANDT | T302 | MANDT |
| LGBER | LAGP | LGNUM | T302 | LGNUM |
| LGBER | LAGP | LGTYP | T302 | LGTYP |
| LGBER | LAGP | LGBER | T302 | LGBER |
| LGNUM | LAGP | MANDT | T300 | MANDT |
| LGNUM | LAGP | LGNUM | T300 | LGNUM |
| LGTYP | LAGP | LGTYP | T301 | LGTYP |
| LGTYP | LAGP | MANDT | T301 | MANDT |
| LGTYP | LAGP | LGNUM | T301 | LGNUM |
| LPTYP | LAGP | MANDT | T303 | MANDT |
| LPTYP | LAGP | LGNUM | T303 | LGNUM |
| LPTYP | LAGP | LPTYP | T303 | LPTYP |
| SPGRU | LAGP | LGNUM | T330 | LGNUM |
| SPGRU | LAGP | SPGRU | T330 | SPGRU |
| SPGRU | LAGP | MANDT | T330 | MANDT |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/lagp.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
