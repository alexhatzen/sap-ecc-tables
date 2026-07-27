---
table_name: EQUZ
module: PM
short_description: "Equipment time segment"
source_url: https://leanx.eu/en/sap/table/equz.html
scraped_date: 2026-07-27
field_count: 46
key_field_count: 4
fk_relationship_count: 25
---

# EQUZ — Equipment time segment

## Overview
EQUZ (Equipment time segment) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link EQUZ to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| EQUNR | Y | EQUNR | EQUI | CHAR | 18 | 0 | Equipment Number |
| DATBI | Y | DATBI |  | DATS | 8 | 0 | Valid To Date |
| EQLFN | Y | EQLFN |  | NUMC | 3 | 0 | Consecutive numbering of EquipUsagePeriods on same day |
| EQUZN |  | EQNNR |  | NUMC | 3 | 0 | Number of next EquipUsagePeriod on same day |
| ERDAT |  | ERDAT |  | DATS | 8 | 0 | Date on Which Record Was Created |
| ERNAM |  | ERNAM |  | CHAR | 12 | 0 | Name of Person who Created the Object |
| AEDAT |  | AEDAT |  | DATS | 8 | 0 | Changed On |
| AENAM |  | AENAM |  | CHAR | 12 | 0 | Name of Person Who Changed Object |
| TIMBI |  | TIMBI |  | TIMS | 6 | 0 | Equipment usage period time stamp |
| ESTAI |  | RESERVE_CHAR_001 |  | CHAR | 1 | 0 | SAP Development Reserve: Format CHAR, Length 1 |
| ESTAE |  | RESERVE_CHAR_004 |  | CHAR | 4 | 0 | SAP Development reserve: Format CHAR, length 4 |
| STNAM |  | RESERVE_CHAR_012 |  | CHAR | 12 | 0 | SAP Development Reserve: Format CHAR, Length 12 |
| LVORM |  | RESERVE_CHAR_001 |  | CHAR | 1 | 0 | SAP Development Reserve: Format CHAR, Length 1 |
| DATAB |  | DATAB |  | DATS | 8 | 0 | Valid-From Date |
| IWERK |  | IWERK | T399I | CHAR | 4 | 0 | Maintenance Planning Plant |
| IWERKI |  | INHER |  | CHAR | 1 | 0 | Data origin indicator |
| SUBMT |  | SUBMT | MARA | CHAR | 18 | 0 | Construction type material of the object |
| MAPAR |  | MAPAR |  | CHAR | 30 | 0 | Manufacturer part number |
| HEQUI |  | HEQUI | EQUI | CHAR | 18 | 0 | Superordinate Equipment |
| HEQNR |  | HEQNR |  | CHAR | 4 | 0 | Equipment position at InstallLoc (Superior Equip./FunctLoc) |
| INGRP |  | INGRP | T024I | CHAR | 3 | 0 | Planner Group for Customer Service and Plant Maintenance |
| INGRPI |  | INHER |  | CHAR | 1 | 0 | Data origin indicator |
| PM_OBJTY |  | PM_OBJTY |  | CHAR | 2 | 0 | Object Type of CIM Resources for Work Center |
| GEWRK |  | LGWID | CRID | NUMC | 8 | 0 | Object ID of the Work Center |
| GEWRKI |  | INHER |  | CHAR | 1 | 0 | Data origin indicator |
| TIDNR |  | TIDNR |  | CHAR | 25 | 0 | Technical identification number |
| TIDNRI |  | INHER |  | CHAR | 1 | 0 | Data origin indicator |
| ILOAN |  | ILOAN | ILOA | CHAR | 12 | 0 | Location and account assignment for technical object |
| KUND1 |  | KUND1 | KNA1 | CHAR | 10 | 0 | Customer number |
| KUND2 |  | KUND2 | KNA1 | CHAR | 10 | 0 | End customer number |
| KUND3 |  | KUND3 | KNA1 | CHAR | 10 | 0 | Operator |
| LIZNR |  | LIZNR |  | CHAR | 20 | 0 | Equipment license number |
| RBNR |  | RBNR | T352B | CHAR | 9 | 0 | Catalog Profile |
| EZDAT |  | EQDAT |  | DATS | 8 | 0 | Date, intended for SAP internal use |
| EZBER |  | EQBER |  | CHAR | 30 | 0 | Technical information, intended for SAP internal use |
| EZNUM |  | EQNUM |  | NUMC | 9 | 0 | Numerical field, intended for SAP internal use |
| RBNR_I |  | INHER |  | CHAR | 1 | 0 | Data origin indicator |
| IBLNR |  | IBLNR |  | CHAR | 10 | 0 | Physical Inventory Document |
| BLDAT |  | BLDAT |  | DATS | 8 | 0 | Document Date in Document |
| PVS_FOCUS |  | PVS_GUID_CCC |  | RAW | 16 | 0 | Internal Identification for PVS Objects |
| PPEGUID |  | PVS_GUID_CCC |  | RAW | 16 | 0 | Internal Identification for PVS Objects |
| TECHS |  | TECHS |  | CHAR | 12 | 0 | Parameter Variant/Standard Variant |
| FUNCID |  | CCC_FUNCID |  | CHAR | 40 | 0 | Function Identifier |
| FRCFIT |  | CCC_FRCFIT |  | CHAR | 1 | 0 | Indicator: Forced Installation/Dismantling |
| FRCRMV |  | CCC_FRCRMV |  | CHAR | 1 | 0 | Force Dismantling Flag |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| EQUNR | EQUZ | MANDT | EQUI | MANDT |
| EQUNR | EQUZ | EQUNR | EQUI | EQUNR |
| GEWRK | EQUZ | MANDT | CRID | MANDT |
| GEWRK | EQUZ | PM_OBJTY | CRID | OBJTY |
| GEWRK | EQUZ | GEWRK | CRID | OBJID |
| HEQUI | EQUZ | HEQUI | EQUI | EQUNR |
| HEQUI | EQUZ | MANDT | EQUI | MANDT |
| ILOAN | EQUZ | MANDT | ILOA | MANDT |
| ILOAN | EQUZ | ILOAN | ILOA | ILOAN |
| INGRP | EQUZ | MANDT | T024I | MANDT |
| INGRP | EQUZ | IWERK | T024I | IWERK |
| INGRP | EQUZ | INGRP | T024I | INGRP |
| IWERK | EQUZ | MANDT | T399I | MANDT |
| IWERK | EQUZ | IWERK | T399I | IWERK |
| KUND1 | EQUZ | MANDT | KNA1 | MANDT |
| KUND1 | EQUZ | KUND1 | KNA1 | KUNNR |
| KUND2 | EQUZ | MANDT | KNA1 | MANDT |
| KUND2 | EQUZ | KUND2 | KNA1 | KUNNR |
| KUND3 | EQUZ | MANDT | KNA1 | MANDT |
| KUND3 | EQUZ | KUND3 | KNA1 | KUNNR |
| MANDT | EQUZ | MANDT | T000 | MANDT |
| RBNR | EQUZ | RBNR | T352B | RBNR |
| RBNR | EQUZ | MANDT | T352B | MANDT |
| SUBMT | EQUZ | SUBMT | MARA | MATNR |
| SUBMT | EQUZ | MANDT | MARA | MANDT |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/equz.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
