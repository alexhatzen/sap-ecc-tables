---
table_name: IFLOT
module: PM
short_description: "Functional Location (Table)"
source_url: https://leanx.eu/en/sap/table/iflot.html
scraped_date: 2026-07-27
field_count: 59
key_field_count: 2
fk_relationship_count: 38
---

# IFLOT — Functional Location (Table)

## Overview
IFLOT (Functional Location (Table)) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link IFLOT to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| TPLNR | Y | TPLNR |  | CHAR | 30 | 0 | Functional Location |
| MLANG |  | MLANG | T002 | LANG | 1 | 0 | Primary language for object texts |
| TPLKZ |  | TPLKZ | T370S | CHAR | 5 | 0 | Functional location structure indicator |
| FLTYP |  | FLTYP | T370F | CHAR | 1 | 0 | Functional location category |
| TPLMA |  | TPLMA | IFLOT | CHAR | 30 | 0 | Superior functional location |
| ERDAT |  | ICRDT |  | DATS | 8 | 0 | Date on which the object was created |
| ERNAM |  | ICRNA |  | CHAR | 12 | 0 | Name of User Who Created the Object |
| AEDAT |  | IUPDT |  | DATS | 8 | 0 | Date on which the object was last changed |
| AENAM |  | IUPNA |  | CHAR | 12 | 0 | Name of the user who last changed the object |
| DATAB |  | ILOM_DATAB |  | DATS | 8 | 0 | Start-up Date of the Technical Object |
| BEGRU |  | IAUTG | T370B | CHAR | 4 | 0 | Technical object authorization group |
| TRPNR |  | TRPNR | IRLOT | CHAR | 30 | 0 | Reference functional location |
| PSTAE |  | RESERVE_CHAR_004 |  | CHAR | 4 | 0 | SAP Development reserve: Format CHAR, length 4 |
| STNAM |  | RESERVE_CHAR_012 |  | CHAR | 12 | 0 | SAP Development Reserve: Format CHAR, Length 12 |
| LVORM |  | RESERVE_CHAR_001 |  | CHAR | 1 | 0 | SAP Development Reserve: Format CHAR, Length 1 |
| SUBMT |  | SUBMT | MARA | CHAR | 18 | 0 | Construction type material of the object |
| SUBMTI |  | INH_SUBMTI |  | CHAR | 1 | 0 | Data origin for construction type field |
| MAPAR |  | MAPAR |  | CHAR | 30 | 0 | Manufacturer part number |
| MAPARI |  | RESERVE_CHAR_001 |  | CHAR | 1 | 0 | SAP Development Reserve: Format CHAR, Length 1 |
| IEQUI |  | IEQUI |  | CHAR | 1 | 0 | Installation of equipment allowed at the functional location |
| IEQUII |  | INH_IEQUII |  | CHAR | 1 | 0 | Data origin for equip. inst. allowed field |
| EINZL |  | EINZL |  | CHAR | 1 | 0 | Single equipment installation at functional location |
| EINZLI |  | INH_BEGRUI |  | CHAR | 1 | 0 | Data origin for authorization group field |
| IWERK |  | IWERK | T399I | CHAR | 4 | 0 | Maintenance Planning Plant |
| IWERKI |  | INH_IWERKI |  | CHAR | 1 | 0 | Data origin for planning plant field |
| INGRP |  | INGRP | T024I | CHAR | 3 | 0 | Planner Group for Customer Service and Plant Maintenance |
| INGRPI |  | INH_INGRPI |  | CHAR | 1 | 0 | Data origin for maintenance planner group field |
| PM_OBJTY |  | PM_OBJTY |  | CHAR | 2 | 0 | Object Type of CIM Resources for Work Center |
| LGWID |  | LGWID | CRID | NUMC | 8 | 0 | Object ID of the Work Center |
| LGWIDI |  | INH_LGWIDI |  | CHAR | 1 | 0 | Data Origin for the Field 'Work Center' |
| RBNR |  | RBNR | T352B | CHAR | 9 | 0 | Catalog Profile |
| RBNR_I |  | INH_RBNR_I |  | CHAR | 1 | 0 | Data origin for maintenance catalog field |
| ILOAN |  | ILOAN | ILOA | CHAR | 12 | 0 | Location and account assignment for technical object |
| OBJNR |  | J_OBJNR | ONR00 | CHAR | 22 | 0 | Object number |
| POSNR |  | ILOM_POSNR |  | CHAR | 4 | 0 | Position in superior technical object |
| ISTYP |  | ILOM_ISTYP |  | CHAR | 1 | 0 | Object category for Industry Solutions (IS) |
| PREMS |  | ILOM_PREMS |  | CHAR | 10 | 0 | Premise |
| EQART |  | EQART | T370K | CHAR | 10 | 0 | Type of Technical Object |
| INVNR |  | INVNR |  | CHAR | 25 | 0 | Inventory number |
| GROES |  | GROSS |  | CHAR | 18 | 0 | Size/dimension |
| BRGEW |  | BRGEW |  | QUAN | 13 | 3 | Gross Weight |
| GEWEI |  | GEWEI | T006 | UNIT | 3 | 0 | Weight Unit |
| ANSWT |  | ANSWT |  | CURR | 13 | 2 | Acquisition Value |
| WAERS |  | WAERS | TCURC | CUKY | 5 | 0 | Currency Key |
| ANSDT |  | ANDTI |  | DATS | 8 | 0 | Acquisition date |
| HERST |  | HERST |  | CHAR | 30 | 0 | Manufacturer of asset |
| HERLD |  | HERLD | T005 | CHAR | 3 | 0 | Country of manufacture |
| BAUJJ |  | BAUJJ |  | CHAR | 4 | 0 | Year of construction |
| BAUMM |  | BAUMM |  | CHAR | 2 | 0 | Month of construction |
| TYPBZ |  | TYPBZ |  | CHAR | 20 | 0 | Manufacturer model number |
| EMATN |  | EMATN |  | CHAR | 18 | 0 | Material Number Corresponding to Manufacturer Part Number |
| SERGE |  | SERGE |  | CHAR | 30 | 0 | Manufacturer serial number |
| HANDLE |  | ITOBTMP_TSEGGUID |  | CHAR | 22 | 0 | SAP Development Reserve: Integration of Date Segment (Key) |
| TSEGTP |  | ITOBTMP_TSEGTEMPLA |  | CHAR | 10 | 0 | SAP Development Reserve: Integration Date Segment (Tempate) |
| FLLB_DUTY |  | DIACL_DUTY |  | CHAR | 1 | 0 | Logbook Duty |
| FLLB_HIDE |  | DIACL_HIDE |  | CHAR | 1 | 0 | Hide Logbook Display |
| IFLOT_SRTYPE |  | ILOM_SR_SRTYPE |  | CHAR | 10 | 0 | Shift Report Type for Object |
| IFLOT_SNTYPE |  | ILOM_SN_SNTYPE | TQ80 | CHAR | 2 | 0 | Notification Type for Shift Note for Object |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| BEGRU | IFLOT | MANDT | T370B | MANDT |
| BEGRU | IFLOT | BEGRU | T370B | BEGRU |
| EQART | SY | MANDT | T370K | MANDT |
| EQART | IFLOT | EQART | T370K | EQART |
| FLTYP | IFLOT | FLTYP | T370F | FLTYP |
| FLTYP | IFLOT | MANDT | T370F | MANDT |
| GEWEI | SY | MANDT | T006 | MANDT |
| GEWEI | IFLOT | GEWEI | T006 | MSEHI |
| HERLD | IFLOT | HERLD | T005 | LAND1 |
| HERLD | SY | MANDT | T005 | MANDT |
| IFLOT_SNTYPE | SYST | MANDT | TQ80 | MANDT |
| IFLOT_SNTYPE | IFLOT | IFLOT_SNTYPE | TQ80 | QMART |
| ILOAN | IFLOT | ILOAN | ILOA | ILOAN |
| ILOAN | IFLOT | MANDT | ILOA | MANDT |
| INGRP | IFLOT | MANDT | T024I | MANDT |
| INGRP | IFLOT | IWERK | T024I | IWERK |
| INGRP | IFLOT | INGRP | T024I | INGRP |
| IWERK | IFLOT | MANDT | T399I | MANDT |
| IWERK | IFLOT | IWERK | T399I | IWERK |
| LGWID | IFLOT | MANDT | CRID | MANDT |
| LGWID | IFLOT | PM_OBJTY | CRID | OBJTY |
| LGWID | IFLOT | LGWID | CRID | OBJID |
| MANDT | IFLOT | MANDT | T000 | MANDT |
| MLANG | IFLOT | MLANG | T002 | SPRAS |
| OBJNR | IFLOT | MANDT | ONR00 | MANDT |
| OBJNR | IFLOT | OBJNR | ONR00 | OBJNR |
| RBNR | IFLOT | MANDT | T352B | MANDT |
| RBNR | IFLOT | RBNR | T352B | RBNR |
| SUBMT | IFLOT | MANDT | MARA | MANDT |
| SUBMT | IFLOT | SUBMT | MARA | MATNR |
| TPLKZ | IFLOT | MANDT | T370S | MANDT |
| TPLKZ | IFLOT | TPLKZ | T370S | TPLKZ |
| TPLMA | IFLOT | MANDT | IFLOT | MANDT |
| TPLMA | IFLOT | TPLMA | IFLOT | TPLNR |
| TRPNR | IFLOT | MANDT | IRLOT | MANDT |
| TRPNR | IFLOT | TRPNR | IRLOT | TRPNR |
| WAERS | SY | MANDT | TCURC | MANDT |
| WAERS | IFLOT | WAERS | TCURC | WAERS |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/iflot.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
