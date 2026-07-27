---
table_name: TVAP
module: SD
short_description: "Sales Document: Item Categories"
source_url: https://leanx.eu/en/sap/table/tvap.html
scraped_date: 2026-07-27
field_count: 68
key_field_count: 2
fk_relationship_count: 49
---

# TVAP — Sales Document: Item Categories

## Overview
TVAP (Sales Document: Item Categories) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link TVAP to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| PSTYV | Y | PSTYV | TVPT | CHAR | 4 | 0 | Sales document item category |
| FKREL |  | FKREL |  | CHAR | 1 | 0 | Relevant for Billing |
| PRSFD |  | PRSFD |  | CHAR | 1 | 0 | Carry out pricing |
| POSGR |  | BIFGR | TVHB | CHAR | 4 | 0 | Screen sequence group for document header & item |
| PARGR |  | PARGR | TVPG | CHAR | 4 | 0 | Partner Determination Procedure |
| PSGRP |  | CAPID | TC04 | CHAR | 4 | 0 | Application |
| STULI |  | STULI |  | CHAR | 1 | 0 | Material structure |
| ASWPA |  | ASWPA |  | CHAR | 1 | 0 | Manual selection for BOM alternatives |
| STRUM |  | STRUM |  | CHAR | 1 | 0 | Structural scope of a material with bill of material |
| EVRWR |  | EVRWR |  | CHAR | 1 | 0 | Determine cost |
| KOWRR |  | KOWRR |  | CHAR | 1 | 0 | Statistical values |
| FELDP |  | FELDP | TVHF | CHAR | 4 | 0 | Field selection for item |
| FAKSP |  | FAKSP | TVFS | CHAR | 2 | 0 | Block |
| SHELL |  | SHELL |  | CHAR | 1 | 0 | Bill of material in foreground |
| ERLRE |  | ERLRE |  | CHAR | 1 | 0 | Completion rule for quotation / contract |
| TXN08 |  | TXN08 |  | CHAR | 8 | 0 | Number of the standard text |
| DIAFM |  | DIAFM |  | CHAR | 1 | 0 | Dialog for short quantity |
| KDERL |  | KDERL |  | CHAR | 1 | 0 | Business data allowed at item level? |
| TXTGR |  | TXTGR | TTXG | CHAR | 2 | 0 | Text determination procedure |
| POSAR |  | POSAR |  | CHAR | 1 | 0 | Item type |
| LFREL |  | LFREL_AP |  | CHAR | 1 | 0 | Item is relevant for delivery |
| ERNAM |  | ERNAM |  | CHAR | 12 | 0 | Name of Person who Created the Object |
| ETERL |  | ETERL |  | CHAR | 1 | 0 | Schedule lines allowed |
| GWREL |  | GWREL |  | CHAR | 1 | 0 | Relevant for weight/volume |
| KOMPP |  | KOMPP |  | CHAR | 1 | 0 | Form delivery group and correlate BOM components |
| FEHGR |  | FEHGR | TVUV | CHAR | 2 | 0 | Incompletion procedure for sales document |
| SHKZG |  | SHKZG_VA |  | CHAR | 1 | 0 | Returns Item |
| EQMAT |  | EQMAT |  | CHAR | 1 | 0 | Material block indicator |
| STGAP |  | STGAP | TVSF | CHAR | 2 | 0 | Statistics group for the item category |
| KALSM |  | KALSMBP | T683 | CHAR | 6 | 0 | Procedure for item output |
| SOBKZ |  | SOBKZ | T148 | CHAR | 1 | 0 | Special Stock Indicator |
| CMPNT |  | CMPNT |  | CHAR | 1 | 0 | ID: Item with active credit function / relevant for credit |
| STRAT |  | STRATCON | T476 | CHAR | 2 | 0 | Form of configuration processing |
| STSMA |  | J_STSMA | TJ20 | CHAR | 8 | 0 | Status Profile |
| MENG1 |  | MENG1 |  | CHAR | 1 | 0 | Order quantiy for each item is limited to 1 |
| ALEKZ |  | ALEKZ |  | CHAR | 1 | 0 | Create purchase order automatically |
| FPART |  | FPART | TFPLA | CHAR | 2 | 0 | Billing/Invoicing Plan Type |
| CHAUT |  | CHAUT |  | CHAR | 1 | 0 | Automatic batch determination |
| EXCOP |  | EXCOP |  | CHAR | 1 | 0 | Carry out legal control for item category |
| SVGNG |  | SVGNG |  | CHAR | 4 | 0 | Activity category for controlling of technical objects |
| TYPFD |  | TYPFD |  | CHAR | 1 | 0 | Carry out variant matching |
| LTYPA |  | LTYPA |  | CHAR | 1 | 0 | Action when material variant determined during configuration |
| LTYPV |  | LTYPV |  | CHAR | 1 | 0 | Run ATP check on material variants |
| WKMAT |  | WKMAT | MARA | CHAR | 18 | 0 | Value contract material |
| RKTIO |  | RKTIO |  | CHAR | 1 | 0 | Response on reaching release order value in value contract |
| SEGAL |  | SEGAL | T609A | CHAR | 2 | 0 | Exclusion/Inclusion indicator for declara. to authorities |
| STDTE |  | STDTE |  | CHAR | 1 | 0 | Determine date for bill of materials configuration |
| RDERL |  | RDERL |  | CHAR | 1 | 0 | Rounding permitted? |
| EFFEC |  | EFFEC |  | CHAR | 1 | 0 | Indicator: Assign values for parameter effectivities |
| FFPRF |  | AD01PROFNR | AD01C_PROF | CHAR | 8 | 0 | Dynamic Item Processor Profile |
| SCHEME_RMA |  | RMA_SCHEMA | TVRMAS | CHAR | 4 | 0 | Repair procedure: Procedure |
| SCHEME_VF |  | VF_SCHEMA | TVVFS | CHAR | 4 | 0 | Variant matching procedure: procedure |
| FAKTF |  | FAKTF |  | CHAR | 2 | 0 | Billing form |
| RRREL |  | RR_RELTYP |  | CHAR | 1 | 0 | Revenue recognition category |
| ACDATV |  | RR_ACDATV |  | CHAR | 1 | 0 | Proposed start date for accrual period |
| UVEIB |  | UVEIB | T609B | CHAR | 3 | 0 | Doc. pricing procedure for incomplete export/import data |
| OIBOM |  | OIB_BOM |  | CHAR | 1 | 0 | Use of item category as part of an Oil bill of material(BOM) |
| OIBCST |  | OIB_CST |  | CHAR | 1 | 0 | Oil BoM cost.(X=..from BoM header;' '=..from BoM components) |
| OIUSEREXIT |  | GRPNO |  | NUMC | 3 | 0 | Number of the routine used for copying |
| REVSP |  | RR_REVSP |  | CHAR | 1 | 0 | Revenue Distribution Type |
| REVEVTYP |  | RR_REVEVTYP_CUST |  | CHAR | 1 | 0 | Revenue Event Type (Customizing) |
| MILL_BATCH_REF |  | MILL_BATCH_REF |  | CHAR | 1 | 0 | MP Returns with Batch Reference |
| MILL_BATCH_SEL_D |  | MILL_BATCH_SEL_DEF |  | CHAR | 1 | 0 | Default Value for Indicator: Batch Selction Control |
| RBACONTROL |  | RBACONTROL |  | CHAR | 1 | 0 | Control of Rules-Based ATP Check |
| LVART |  | LVART |  | CHAR | 2 | 0 | Bill of services type |
| ISM_SE_PLANNING |  | ISMPLANNING |  | CHAR | 2 | 0 | IS-M: Planning Data |
| MILL_SE_KKNMT |  | MILL_SE_KKNMT |  | CHAR | 1 | 0 | Indicator for characteristic transfer frm cust-mat-info-rcd |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| FAKSP | TVAP | MANDT | TVFS | MANDT |
| FAKSP | TVAP | FAKSP | TVFS | FAKSP |
| FEHGR | TVAP | MANDT | TVUV | MANDT |
| FEHGR | TVAP | FEHGR | TVUV | FEHGR |
| FELDP | TVAP | MANDT | TVHF | MANDT |
| FELDP | TTAB | OBJEKT_BCF | TVHF | OBJEKT |
| FELDP | TVAP | FELDP | TVHF | FAWGR |
| FFPRF | TVAP | MANDT | AD01C_PROF | MANDT |
| FFPRF | TVAP | FFPRF | AD01C_PROF | PROFNR |
| FFPRF | * |  | AD01C_PROF | DPUS |
| FPART | TVAP | MANDT | TFPLA | MANDT |
| FPART | TVAP | FPART | TFPLA | FPART |
| KALSM | TVAP | MANDT | T683 | MANDT |
| KALSM | 'B' |  | T683 | KVEWE |
| KALSM | 'V1' |  | T683 | KAPPL |
| KALSM | TVAP | KALSM | T683 | KALSM |
| MANDT | TVAP | MANDT | T000 | MANDT |
| PARGR | TVAP | PARGR | TVPG | PARGR |
| PARGR | TVAP | MANDT | TVPG | MANDT |
| POSGR | TTAB | OBJEKT_BCF | TVHB | OBJEKT |
| POSGR | TVAP | POSGR | TVHB | BIFGR |
| POSGR | TVAP | MANDT | TVHB | MANDT |
| PSGRP | TVAP | MANDT | TC04 | MANDT |
| PSGRP | TVAP | PSGRP | TC04 | CAPID |
| PSTYV | TVAP | MANDT | TVPT | MANDT |
| PSTYV | TVAP | PSTYV | TVPT | PSTYV |
| SCHEME_RMA | TVAP | MANDT | TVRMAS | MANDT |
| SCHEME_RMA | TVAP | SCHEME_RMA | TVRMAS | SCHEME |
| SCHEME_VF | TVAP | SCHEME_VF | TVVFS | SCHEME |
| SCHEME_VF | TVAP | MANDT | TVVFS | MANDT |
| SEGAL | TVAP | MANDT | T609A | MANDT |
| SEGAL | TVAP | SEGAL | T609A | SEGAL |
| SOBKZ | TVAP | MANDT | T148 | MANDT |
| SOBKZ | TVAP | SOBKZ | T148 | SOBKZ |
| STGAP | TVAP | MANDT | TVSF | MANDT |
| STGAP | TVAP | STGAP | TVSF | STGVB |
| STRAT | TVAP | MANDT | T476 | MANDT |
| STRAT | 'V' |  | T476 | SICHT |
| STRAT | TVAP | STRAT | T476 | STRAT |
| STSMA | TVAP | MANDT | TJ20 | MANDT |
| STSMA | TVAP | STSMA | TJ20 | STSMA |
| TXTGR | 'VBBP' |  | TTXG | TDOBJECT |
| TXTGR | TVAP | TXTGR | TTXG | TXTGR |
| TXTGR | TVAP | MANDT | TTXG | MANDT |
| UVEIB | TVAP | MANDT | T609B | MANDT |
| UVEIB | 'B' |  | T609B | KPEXI |
| UVEIB | TVAP | UVEIB | T609B | UVEIB |
| WKMAT | TVAP | MANDT | MARA | MANDT |
| WKMAT | TVAP | WKMAT | MARA | MATNR |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/tvap.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
