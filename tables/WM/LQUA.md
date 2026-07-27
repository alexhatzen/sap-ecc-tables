---
table_name: LQUA
module: WM
short_description: "Quants"
source_url: https://leanx.eu/en/sap/table/lqua.html
scraped_date: 2026-07-27
field_count: 57
key_field_count: 3
fk_relationship_count: 26
---

# LQUA — Quants

## Overview
LQUA (Quants) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link LQUA to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT |  | CLNT | 3 | 0 | Client |
| LGNUM | Y | LGNUM | T300 | CHAR | 3 | 0 | Warehouse Number / Warehouse Complex |
| LQNUM | Y | LVS_LQNUM |  | NUMC | 10 | 0 | Quant |
| MATNR |  | MATNR | MARA | CHAR | 18 | 0 | Material Number |
| WERKS |  | WERKS_D | T001W | CHAR | 4 | 0 | Plant |
| CHARG |  | CHARG_D |  | CHAR | 10 | 0 | Batch Number |
| BESTQ |  | BESTQ |  | CHAR | 1 | 0 | Stock Category in the Warehouse Management System |
| SOBKZ |  | SOBKZ | T148 | CHAR | 1 | 0 | Special Stock Indicator |
| SONUM |  | LVS_SONUM |  | CHAR | 16 | 0 | Special Stock Number |
| LGTYP |  | LGTYP | T301 | CHAR | 3 | 0 | Storage Type |
| LGPLA |  | LGPLA | LAGP | CHAR | 10 | 0 | Storage Bin |
| PLPOS |  | LVS_PLPOS |  | CHAR | 2 | 0 | Position in storage bin |
| SKZUE |  | LQUA_SKZUE |  | CHAR | 1 | 0 | Blocking indicator: for putaways (user) |
| SKZUA |  | LQUA_SKZUA |  | CHAR | 1 | 0 | Blocking Indicator: For Stock Removals (User) |
| SKZSE |  | LQUA_SKZSE |  | CHAR | 1 | 0 | Blocking indicator: current placement into stock (system) |
| SKZSA |  | LQUA_SKZSA |  | CHAR | 1 | 0 | Blocking Indicator: Current Stock Removal (System) |
| SKZSI |  | LQUA_SKZSI |  | CHAR | 1 | 0 | Blocking Indicator: Current Inventory (System) |
| SPGRU |  | LVS_SPGRU | T330 | CHAR | 1 | 0 | Blocking reason |
| ZEUGN |  | LVS_ZEUGN |  | CHAR | 10 | 0 | Certificate Number |
| BDATU |  | LQUA_BDATU |  | DATS | 8 | 0 | Date of last movement |
| BZEIT |  | LQUA_BZEIT |  | TIMS | 6 | 0 | Time of last movement |
| BTANR |  | LQUA_BTANR |  | NUMC | 10 | 0 | Document Number of Last Stock Change in Quant |
| BTAPS |  | LQUA_BTAPS |  | NUMC | 4 | 0 | Item in transfer order of last stock transfer |
| EDATU |  | LQUA_EDATU |  | DATS | 8 | 0 | Date of last placement into stock |
| EZEIT |  | LQUA_EZEIT |  | TIMS | 6 | 0 | Time of last placement into stock |
| ADATU |  | LQUA_ADATU |  | DATS | 8 | 0 | Date of last stock removal |
| AZEIT |  | LQUA_AZEIT |  | TIMS | 6 | 0 | Time of last stock removal |
| ZDATU |  | LQUA_ZDATU |  | DATS | 8 | 0 | Date of last addition to existing stock |
| WDATU |  | LVS_WDATU |  | DATS | 8 | 0 | Date of Goods Receipt |
| WENUM |  | LVS_WENUM |  | CHAR | 10 | 0 | Goods Receipt Number |
| WEPOS |  | LVS_WEPOS |  | NUMC | 4 | 0 | Goods receipt item |
| LETYP |  | LVS_LETYP | T307 | CHAR | 3 | 0 | Storage Unit Type |
| MEINS |  | MEINS |  | UNIT | 3 | 0 | Base Unit of Measure |
| GESME |  | LQUA_GESME |  | QUAN | 13 | 3 | Total Quantity |
| VERME |  | LQUA_VERME |  | QUAN | 13 | 3 | Available stock |
| EINME |  | LQUA_EINME |  | QUAN | 13 | 3 | Stock for putaway |
| AUSME |  | LQUA_AUSME |  | QUAN | 13 | 3 | Quantity to remove |
| MGEWI |  | LQUA_MGEWI |  | DEC | 11 | 3 | Weight of material |
| GEWEI |  | GEWEI |  | UNIT | 3 | 0 | Weight Unit |
| TBNUM |  | TBNUM |  | NUMC | 10 | 0 | Transfer Requirement Number |
| IVNUM |  | LVS_IVNUM |  | CHAR | 10 | 0 | Number of system inventory record |
| IVPOS |  | LVS_IVPOS |  | NUMC | 4 | 0 | Item number in inventory document |
| BETYP |  | LVS_BETYP |  | CHAR | 1 | 0 | Requirement Type |
| BENUM |  | LVS_BENUM |  | CHAR | 10 | 0 | Requirement Number |
| LENUM |  | LENUM | LEIN | CHAR | 20 | 0 | Storage Unit Number |
| QPLOS |  | QPLOS |  | NUMC | 12 | 0 | Inspection Lot Number |
| VFDAT |  | VFDAT |  | DATS | 8 | 0 | Shelf Life Expiration or Best-Before Date |
| QKAPV |  | LQUA_QKAPV |  | DEC | 11 | 3 | Capacity usage of quant |
| KOBER |  | KOBER |  | CHAR | 3 | 0 | Picking Area |
| LGORT |  | LGORT_D | T001L | CHAR | 4 | 0 | Storage Location |
| VIRGO |  | LQUA_VIRGO |  | CHAR | 1 | 0 | Quant does not contain GR data |
| TRAME |  | LQUA_TRAME |  | QUAN | 13 | 3 | Open Transfer Quantity |
| KZHUQ |  | LQUA_KZHUQ |  | CHAR | 1 | 0 | Indicator: Quant is on a handling unit |
| VBELN |  | VBELN_VL |  | CHAR | 10 | 0 | Delivery |
| POSNR |  | POSNR_VL |  | NUMC | 6 | 0 | Delivery Item |
| IDATU |  | LQUA_IDATU |  | DATS | 8 | 0 | Date of last inventory of quant |
| MSR_INSP_GUID |  | MSR_INSP_GUID |  | RAW | 16 | 0 | Inspection GUID |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| LENUM | LQUA | MANDT | LEIN | MANDT |
| LENUM | LQUA | LENUM | LEIN | LENUM |
| LETYP | LQUA | LETYP | T307 | LETYP |
| LETYP | LQUA | MANDT | T307 | MANDT |
| LETYP | LQUA | LGNUM | T307 | LGNUM |
| LGNUM | LQUA | LGNUM | T300 | LGNUM |
| LGNUM | LQUA | MANDT | T300 | MANDT |
| LGORT | LQUA | MANDT | T001L | MANDT |
| LGORT | LQUA | WERKS | T001L | WERKS |
| LGORT | LQUA | LGORT | T001L | LGORT |
| LGPLA | LQUA | MANDT | LAGP | MANDT |
| LGPLA | LQUA | LGNUM | LAGP | LGNUM |
| LGPLA | LQUA | LGTYP | LAGP | LGTYP |
| LGPLA | LQUA | LGPLA | LAGP | LGPLA |
| LGTYP | LQUA | MANDT | T301 | MANDT |
| LGTYP | LQUA | LGNUM | T301 | LGNUM |
| LGTYP | LQUA | LGTYP | T301 | LGTYP |
| MATNR | LQUA | MANDT | MARA | MANDT |
| MATNR | LQUA | MATNR | MARA | MATNR |
| SOBKZ | LQUA | MANDT | T148 | MANDT |
| SOBKZ | LQUA | SOBKZ | T148 | SOBKZ |
| SPGRU | LQUA | MANDT | T330 | MANDT |
| SPGRU | LQUA | LGNUM | T330 | LGNUM |
| SPGRU | LQUA | SPGRU | T330 | SPGRU |
| WERKS | LQUA | MANDT | T001W | MANDT |
| WERKS | LQUA | WERKS | T001W | WERKS |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/lqua.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
