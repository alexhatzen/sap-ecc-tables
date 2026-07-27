---
table_name: MARD
module: MM
short_description: "Storage Location Data for Material"
source_url: https://leanx.eu/en/sap/table/mard.html
scraped_date: 2026-07-27
field_count: 50
key_field_count: 4
fk_relationship_count: 14
---

# MARD — Storage Location Data for Material

## Overview
MARD (Storage Location Data for Material) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link MARD to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| MATNR | Y | MATNR | MARA | CHAR | 18 | 0 | Material Number |
| WERKS | Y | WERKS_D | MARC | CHAR | 4 | 0 | Plant |
| LGORT | Y | LGORT_D | T001L | CHAR | 4 | 0 | Storage Location |
| PSTAT |  | PSTAT_D |  | CHAR | 15 | 0 | Maintenance status |
| LVORM |  | LVOLG |  | CHAR | 1 | 0 | Flag Material for Deletion at Storage Location Level |
| LFGJA |  | LFGJA |  | NUMC | 4 | 0 | Fiscal Year of Current Period |
| LFMON |  | LFMON |  | NUMC | 2 | 0 | Current period (posting period) |
| SPERR |  | SPERR |  | CHAR | 1 | 0 | Physical Inventory Blocking Indicator |
| LABST |  | LABST |  | QUAN | 13 | 3 | Valuated Unrestricted-Use Stock |
| UMLME |  | UMLMD |  | QUAN | 13 | 3 | Stock in transfer (from one storage location to another) |
| INSME |  | INSME |  | QUAN | 13 | 3 | Stock in Quality Inspection |
| EINME |  | EINME |  | QUAN | 13 | 3 | Total Stock of All Restricted Batches |
| SPEME |  | SPEME |  | QUAN | 13 | 3 | Blocked Stock |
| RETME |  | RETME |  | QUAN | 13 | 3 | Blocked Stock Returns |
| VMLAB |  | VMLAB |  | QUAN | 13 | 3 | Valuated unrestricted-use stock in previous period |
| VMUML |  | VMUML |  | QUAN | 13 | 3 | Stock in Transfer in Previous Period |
| VMINS |  | VMINS |  | QUAN | 13 | 3 | Stock in Quality Inspection in Previous Period |
| VMEIN |  | VMEIN |  | QUAN | 13 | 3 | Restricted-Use Stock in Previous Period |
| VMSPE |  | VMSPE |  | QUAN | 13 | 3 | Blocked stock of previous period |
| VMRET |  | VMRET |  | QUAN | 13 | 3 | Blocked Stock Returns in Previous Period |
| KZILL |  | KZILL |  | CHAR | 3 | 0 | Physical inventory indicator for whse stock in current year |
| KZILQ |  | KZILQ |  | CHAR | 3 | 0 | Phys. inventory ind. f. stock in qual. insp. in current year |
| KZILE |  | KZILE |  | CHAR | 3 | 0 | Physical inventory indicator for restricted-use stock |
| KZILS |  | KZILS |  | CHAR | 3 | 0 | Physical inventory indicator for blocked stock |
| KZVLL |  | KZVLL |  | CHAR | 3 | 0 | Physical inventory indicator for stock in previous year |
| KZVLQ |  | KZVLQ |  | CHAR | 3 | 0 | Phys. inventory ind. f. stock in qual. insp. in prev. period |
| KZVLE |  | KZVLE |  | CHAR | 3 | 0 | Physical inventory ind. for restricted-use stock, prev.pd |
| KZVLS |  | KZVLS |  | CHAR | 3 | 0 | Phys. inventory indicator for blocked stock in prev. period |
| DISKZ |  | DISKZ |  | CHAR | 1 | 0 | Storage location MRP indicator |
| LSOBS |  | LSOBS | T460A | CHAR | 2 | 0 | Special procurement type at storage location level |
| LMINB |  | LMINB |  | QUAN | 13 | 3 | Reorder point for storage location MRP |
| LBSTF |  | LBSTF |  | QUAN | 13 | 3 | Replenishment quantity for storage location MRP |
| HERKL |  | HERKL | T005 | CHAR | 3 | 0 | Country of origin of the material |
| EXPPG |  | EXPPG |  | CHAR | 1 | 0 | Preference indicator (deactivated) |
| EXVER |  | EXVER |  | CHAR | 2 | 0 | Export indicator (deactivated) |
| LGPBE |  | LGPBE |  | CHAR | 10 | 0 | Storage Bin |
| KLABS |  | KLABS |  | QUAN | 13 | 3 | Unrestricted-Use Consignment Stock |
| KINSM |  | KINSM |  | QUAN | 13 | 3 | Consignment Stock in Quality Inspection |
| KEINM |  | KEINM |  | QUAN | 13 | 3 | Restricted-Use Consignment Stock |
| KSPEM |  | KSPEM |  | QUAN | 13 | 3 | Blocked Consignment Stock |
| DLINL |  | DLINL |  | DATS | 8 | 0 | Date of Last Posted Count for Unrestricted-Use Stock |
| PRCTL |  | PRCTR |  | CHAR | 10 | 0 | Profit Center |
| ERSDA |  | ERSDA |  | DATS | 8 | 0 | Created On |
| VKLAB |  | VKLAB |  | CURR | 13 | 2 | Stock value of a value-only material at sales price |
| VKUML |  | VKUML |  | CURR | 13 | 2 | Sales value in stock transfer (SLOc to SLoc) |
| LWMKB |  | MARD_KOBER |  | CHAR | 3 | 0 | Picking area for lean WM |
| BSKRF |  | BSKRF |  | FLTP | 16 | 16 | Inventory correction factor |
| MDRUE |  | MDRUE |  | CHAR | 1 | 0 | MARDH rec. already exists for per. before last of MARD per. |
| MDJIN |  | GJINV |  | NUMC | 4 | 0 | Fiscal year of current physical inventory indicator |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| HERKL | MARD | MANDT | T005 | MANDT |
| HERKL | MARD | HERKL | T005 | LAND1 |
| LGORT | MARD | MANDT | T001L | MANDT |
| LGORT | MARD | WERKS | T001L | WERKS |
| LGORT | MARD | LGORT | T001L | LGORT |
| LSOBS | MARD | MANDT | T460A | MANDT |
| LSOBS | MARD | WERKS | T460A | WERKS |
| LSOBS | MARD | LSOBS | T460A | SOBSL |
| MANDT | MARD | MANDT | T000 | MANDT |
| MATNR | MARD | MANDT | MARA | MANDT |
| MATNR | MARD | MATNR | MARA | MATNR |
| WERKS | MARD | MANDT | MARC | MANDT |
| WERKS | MARD | MATNR | MARC | MATNR |
| WERKS | MARD | WERKS | MARC | WERKS |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/mard.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
