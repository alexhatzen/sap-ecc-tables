---
table_name: MDKP
module: MM
short_description: "Header Data for MRP Document"
source_url: https://leanx.eu/en/sap/table/mdkp.html
scraped_date: 2026-07-27
field_count: 97
key_field_count: 5
fk_relationship_count: 41
---

# MDKP — Header Data for MRP Document

## Overview
MDKP (Header Data for MRP Document) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link MDKP to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT |  | CLNT | 3 | 0 | Client |
| DTART | Y | DTART |  | CHAR | 2 | 0 | Type of MRP list |
| MATNR | Y | MATNR | MARA | CHAR | 18 | 0 | Material Number |
| PLWRK | Y | WERKS_D | T001W | CHAR | 4 | 0 | Plant |
| PLSCN | Y | PLSCN | PLSC | NUMC | 3 | 0 | Planning Scenario of Long-Term Planning |
| DTNUM |  | DTNUM |  | NUMC | 10 | 0 | Number of material requirements planning table |
| DSDAT |  | DSDAT |  | DATS | 8 | 0 | MRP date |
| BDBKZ |  | BDBKZ |  | CHAR | 1 | 0 | Selection indicator for processed MRP lists |
| SLKZ1 |  | SLKZX |  | CHAR | 1 | 0 | Selection indicator for exception groups |
| SLKZ2 |  | SLKZX |  | CHAR | 1 | 0 | Selection indicator for exception groups |
| SLKZ3 |  | SLKZX |  | CHAR | 1 | 0 | Selection indicator for exception groups |
| SLKZ4 |  | SLKZX |  | CHAR | 1 | 0 | Selection indicator for exception groups |
| SLKZ5 |  | SLKZX |  | CHAR | 1 | 0 | Selection indicator for exception groups |
| SLKZ6 |  | SLKZX |  | CHAR | 1 | 0 | Selection indicator for exception groups |
| SLKZ7 |  | SLKZX |  | CHAR | 1 | 0 | Selection indicator for exception groups |
| SLKZ8 |  | SLKZX |  | CHAR | 1 | 0 | Selection indicator for exception groups |
| VRKZ1 |  | VRKZ1 |  | CHAR | 1 | 0 | Processing indicator 01 |
| VRKZ2 |  | VRKZ2 |  | CHAR | 1 | 0 | Processing indicator 02 |
| VRKZ3 |  | VRKZ3 |  | CHAR | 1 | 0 | Processing indicator - 03 |
| MTART |  | MTART | T134 | CHAR | 4 | 0 | Material Type |
| MEINS |  | MEINS | T006 | UNIT | 3 | 0 | Base Unit of Measure |
| DISST |  | DISST |  | CHAR | 3 | 0 | Low-Level Code |
| BESKZ |  | BESKZ |  | CHAR | 1 | 0 | Procurement Type |
| SOBSL |  | SOBSL | T460A | CHAR | 2 | 0 | Special procurement type |
| SOBES |  | SOBES |  | CHAR | 1 | 0 | Special procurement type |
| WRK02 |  | WRK02 | T001W | CHAR | 4 | 0 | Planning/production plant |
| DISMM |  | DISMM | T438A | CHAR | 2 | 0 | MRP Type |
| DISVF |  | DISVF |  | CHAR | 1 | 0 | MRP procedure |
| DISPO |  | DISPO | T024D | CHAR | 3 | 0 | MRP Controller (Materials Planner) |
| PLDIS |  | PLDIS | T024D | CHAR | 3 | 0 | Planning controller (no longer used) |
| EKGRP |  | EKGRP | T024 | CHAR | 3 | 0 | Purchasing Group |
| MTWZT |  | MTWZT |  | DEC | 3 | 0 | Material replenishment lead time |
| WEBAZ |  | WEBAZ |  | DEC | 3 | 0 | Goods Receipt Processing Time in Days |
| BEAZT |  | BEAZT |  | DEC | 3 | 0 | Processing time for purchase order proposal |
| FIXTR |  | FIXTR |  | DATS | 8 | 0 | End of planning time fence (date) |
| MFHKZ |  | MFHKZ |  | CHAR | 1 | 0 | Planning time fence set manually (MFXDT) |
| DISLS |  | DISLS | T439A | CHAR | 2 | 0 | Lot size (materials planning) |
| LOSVF |  | LOSVF |  | CHAR | 1 | 0 | Lot-sizing procedure for short-term period |
| LOSKZ |  | LOSKZ |  | CHAR | 1 | 0 | Lot-size indicator for the short-term period |
| PERAZ |  | PERAZ |  | DEC | 3 | 0 | Number of periods for the short-term area |
| EISBE |  | EISBE |  | QUAN | 13 | 3 | Safety Stock |
| MINBE |  | MINBE |  | QUAN | 13 | 3 | Reorder Point |
| HOEBE |  | MABST |  | QUAN | 13 | 3 | Maximum stock level |
| BSTMI |  | BSTMI |  | QUAN | 13 | 3 | Minimum Lot Size |
| BSTMA |  | BSTMA |  | QUAN | 13 | 3 | Maximum Lot Size |
| BSTFX |  | BSTFE |  | QUAN | 13 | 3 | Fixed lot size |
| BSTRF |  | BSTRF |  | QUAN | 13 | 3 | Rounding value for purchase order quantity |
| SUM01 |  | SUM01W |  | QUAN | 13 | 3 | Plant stock / only plant segment |
| SUM02 |  | NOUSE |  | QUAN | 13 | 3 | No longer used/do not use!! |
| SUM03 |  | NOUSE |  | QUAN | 13 | 3 | No longer used/do not use!! |
| SUM04 |  | NOUSE |  | QUAN | 13 | 3 | No longer used/do not use!! |
| SUM05 |  | NOUSE |  | QUAN | 13 | 3 | No longer used/do not use!! |
| NEGBS |  | NEGBS |  | QUAN | 13 | 3 | Negative stock |
| MSGID |  | MSGID |  | CHAR | 20 | 0 | Message identification |
| MSGAR |  | MSGTY |  | CHAR | 1 | 0 | Message Type |
| MSGNR |  | MSGNR | T100 | CHAR | 3 | 0 | Message number |
| MSGV1 |  | MSGV1 |  | CHAR | 50 | 0 | Message variable 01 |
| MSGV2 |  | MSGV2 |  | CHAR | 50 | 0 | Message variable 02 |
| MSGV3 |  | MSGV3 |  | CHAR | 50 | 0 | Message variable 03 |
| MSGV4 |  | MSGV4 |  | CHAR | 50 | 0 | Message variable 04 |
| DISGR |  | DISGR | T438M | CHAR | 4 | 0 | MRP Group |
| PERIV |  | PERIV | T009 | CHAR | 2 | 0 | Fiscal Year Variant |
| MRPPP |  | MRPPP | T439G | CHAR | 3 | 0 | PPC planning calendar |
| BDARF |  | BDARF |  | QUAN | 13 | 3 | Requirements quantity from material requirements planning |
| LFRHY |  | LFRHY | T439G | CHAR | 3 | 0 | Planning cycle |
| RDPRF |  | RDPRF |  | CHAR | 4 | 0 | Rounding Profile |
| BERW1 |  | BERW1 |  | DEC | 4 | 1 | Stock Days' Supply Without Receipts |
| BERW2 |  | BERW2 |  | DEC | 4 | 1 | First Receipt Days' Supply |
| KZAUS |  | KZAUS |  | CHAR | 1 | 0 | Discontinuation indicator |
| AUSDT |  | AUSDT |  | DATS | 8 | 0 | Effective-Out Date |
| NFMAT |  | NFMAT |  | CHAR | 18 | 0 | Follow-Up Material |
| AUSZ1 |  | AUSZX |  | CHAR | 2 | 0 | Exception group in the MRP list |
| AUSZ2 |  | AUSZX |  | CHAR | 2 | 0 | Exception group in the MRP list |
| AUSZ3 |  | AUSZX |  | CHAR | 2 | 0 | Exception group in the MRP list |
| AUSZ4 |  | AUSZX |  | CHAR | 2 | 0 | Exception group in the MRP list |
| AUSZ5 |  | AUSZX |  | CHAR | 2 | 0 | Exception group in the MRP list |
| AUSZ6 |  | AUSZX |  | CHAR | 2 | 0 | Exception group in the MRP list |
| AUSZ7 |  | AUSZX |  | CHAR | 2 | 0 | Exception group in the MRP list |
| AUSZ8 |  | AUSZX |  | CHAR | 2 | 0 | Exception group in the MRP list |
| BEADA |  | BEADA |  | DATS | 8 | 0 | MRP list processing date |
| NAUKZ |  | NAUKZ |  | CHAR | 1 | 0 | Indicator: new exception in the MRP list |
| SAUFT |  | SA_SAUFT |  | CHAR | 1 | 0 | Ind.: Repetitive mfg allowed |
| KZPROMO |  | KZPROMO |  | CHAR | 1 | 0 | Indicator: Material in promotion |
| SHFLG |  | SHFLG |  | CHAR | 1 | 0 | Safety time indicator (with or without safety time) |
| SHZET |  | SHZET |  | NUMC | 2 | 0 | Safety time (in workdays) |
| FABKZ |  | FABKZ |  | CHAR | 1 | 0 | Indicator: Item Relevant to JIT Delivery Schedules |
| MFXDT |  | MFXDT |  | DATS | 8 | 0 | Manual firming date |
| BSKFL |  | BSKFL |  | CHAR | 1 | 0 | Flag whether stock correction factors exist |
| MAABC |  | MAABC |  | CHAR | 1 | 0 | ABC Indicator |
| CFLAG |  | COMPMRPL |  | CHAR | 1 | 0 | Aggregated MRP list |
| GRREL |  | GRREL |  | CHAR | 1 | 0 | Relevant for requirements grouping for project stock |
| RWPRO |  | RWPRO |  | CHAR | 3 | 0 | Range of coverage profile |
| SHPRO |  | SHPRO |  | CHAR | 3 | 0 | Period Profile for Safety Time |
| AHDIS |  | AHDIS |  | CHAR | 1 | 0 | MRP relevancy for dependent requirements |
| BERW4 |  | BERW4 |  | DEC | 4 | 1 | Second Receipt Days' Supply |
| BADON |  | MD_BADI_ON |  | CHAR | 1 | 0 | Indicator: BAdI is Active |
| HANAON |  | PPH_HANA_ON |  | CHAR | 1 | 0 | HANA Optimizations Active / Inactive |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| DISGR | MDKP | MANDT | T438M | MANDT |
| DISGR | MDKP | PLWRK | T438M | WERKS |
| DISGR | MDKP | DISGR | T438M | MTART |
| DISLS | MDKP | MANDT | T439A | MANDT |
| DISLS | MDKP | DISLS | T439A | DISLS |
| DISMM | MDKP | MANDT | T438A | MANDT |
| DISMM | MDKP | DISMM | T438A | DISMM |
| DISPO | MDKP | DISPO | T024D | DISPO |
| DISPO | MDKP | MANDT | T024D | MANDT |
| DISPO | MDKP | PLWRK | T024D | WERKS |
| EKGRP | MDKP | MANDT | T024 | MANDT |
| EKGRP | MDKP | EKGRP | T024 | EKGRP |
| LFRHY | MDKP | MANDT | T439G | MANDT |
| LFRHY | MDKP | PLWRK | T439G | WERKS |
| LFRHY | MDKP | LFRHY | T439G | MRPPP |
| MATNR | MDKP | MANDT | MARA | MANDT |
| MATNR | MDKP | MATNR | MARA | MATNR |
| MEINS | MDKP | MANDT | T006 | MANDT |
| MEINS | MDKP | MEINS | T006 | MSEHI |
| MRPPP | MDKP | MANDT | T439G | MANDT |
| MRPPP | MDKP | PLWRK | T439G | WERKS |
| MRPPP | MDKP | MRPPP | T439G | MRPPP |
| MSGNR | MDKP | MSGNR | T100 | MSGNR |
| MSGNR | T100 | SPRSL | T100 | SPRSL |
| MSGNR | T100 | ARBGB | T100 | ARBGB |
| MTART | MDKP | MANDT | T134 | MANDT |
| MTART | MDKP | MTART | T134 | MTART |
| PERIV | MDKP | PERIV | T009 | PERIV |
| PERIV | MDKP | MANDT | T009 | MANDT |
| PLDIS | MDKP | MANDT | T024D | MANDT |
| PLDIS | MDKP | WRK02 | T024D | WERKS |
| PLDIS | MDKP | PLDIS | T024D | DISPO |
| PLSCN | MDKP | MANDT | PLSC | MANDT |
| PLSCN | MDKP | PLSCN | PLSC | PLSCN |
| PLWRK | MDKP | MANDT | T001W | MANDT |
| PLWRK | MDKP | PLWRK | T001W | WERKS |
| SOBSL | MDKP | MANDT | T460A | MANDT |
| SOBSL | MDKP | PLWRK | T460A | WERKS |
| SOBSL | MDKP | SOBSL | T460A | SOBSL |
| WRK02 | MDKP | MANDT | T001W | MANDT |
| WRK02 | MDKP | WRK02 | T001W | WERKS |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/mdkp.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
