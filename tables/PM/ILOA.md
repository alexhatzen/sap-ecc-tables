---
table_name: ILOA
module: PM
short_description: "PM Object Location and Account Assignment"
source_url: https://leanx.eu/en/sap/table/iloa.html
scraped_date: 2026-07-27
field_count: 48
key_field_count: 2
fk_relationship_count: 60
---

# ILOA — PM Object Location and Account Assignment

## Overview
ILOA (PM Object Location and Account Assignment) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link ILOA to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| ILOAN | Y | ILOAN |  | CHAR | 12 | 0 | Location and account assignment for technical object |
| TPLNR |  | TPLNR | IFLOT | CHAR | 30 | 0 | Functional Location |
| ABCKZ |  | ABCKZ | T370C | CHAR | 1 | 0 | ABC indicator for technical object |
| ABCKZI |  | INH_ABCKZI |  | CHAR | 1 | 0 | Data origin for ABC indicator field |
| EQFNR |  | EQFNR |  | CHAR | 30 | 0 | Sort field |
| EQFNRI |  | INH_EQFNRI |  | CHAR | 1 | 0 | Data origin for sort field |
| SWERK |  | SWERK | T001W | CHAR | 4 | 0 | Maintenance plant |
| SWERKI |  | INH_SWERKI |  | CHAR | 1 | 0 | Data origin for maintenance plant field |
| STORT |  | PMLOC | T499S | CHAR | 10 | 0 | Location of maintenance object |
| STORTI |  | INH_STORTI |  | CHAR | 1 | 0 | Data origin for location field |
| MSGRP |  | RAUMNR |  | CHAR | 8 | 0 | Room |
| MSGRPI |  | INH_MSGRPI |  | CHAR | 1 | 0 | Data origin for room number field |
| BEBER |  | BEBER | T357 | CHAR | 3 | 0 | Plant section |
| BEBERI |  | INH_BEBERI |  | CHAR | 1 | 0 | Data origin for plant section field |
| CR_OBJTY |  | CR_OBJTY |  | CHAR | 2 | 0 | Object types of the CIM resource |
| PPSID |  | PPSID | CRID | NUMC | 8 | 0 | Object ID of PP work center |
| PPSIDI |  | INH_PPSIDI |  | CHAR | 1 | 0 | Data origin for PP work center field |
| GSBER |  | GSBER | TGSB | CHAR | 4 | 0 | Business Area |
| GSBERI |  | INH_GSBERI |  | CHAR | 1 | 0 | Data origin for business area field |
| KOKRS |  | KOKRS | TKA01 | CHAR | 4 | 0 | Controlling Area |
| KOKRSI |  | INH_KOKRSI |  | CHAR | 1 | 0 | Data origin for controlling area field |
| KOSTL |  | KOSTL | CSKS | CHAR | 10 | 0 | Cost Center |
| KOSTLI |  | INH_KOSTLI |  | CHAR | 1 | 0 | Data origin for cost center field |
| PROID |  | PS_PSP_PNR | PRPS | NUMC | 8 | 0 | Work Breakdown Structure Element (WBS Element) |
| PROIDI |  | INH_PROIDI |  | CHAR | 1 | 0 | Data origin for WBS element field |
| BUKRS |  | BUKRS | T001 | CHAR | 4 | 0 | Company Code |
| BUKRSI |  | INH_BUKRSI |  | CHAR | 1 | 0 | Data origin for company code field |
| ANLNR |  | ANLN1 | ANLH | CHAR | 12 | 0 | Main Asset Number |
| ANLNRI |  | INH_ANLNRI |  | CHAR | 1 | 0 | Data origin for asset main no./sub-no. fields |
| ANLUN |  | ANLN2 | ANLA | CHAR | 4 | 0 | Asset Subnumber |
| ANLUNI |  | INHER |  | CHAR | 1 | 0 | Data origin indicator |
| DAUFN |  | DAUFN | AUFK | CHAR | 12 | 0 | Standing order number |
| DAUFNI |  | INH_DAUFNI |  | CHAR | 1 | 0 | Data origin of standing order number field |
| AUFNR |  | ILOM_ORDST | AUFK | CHAR | 12 | 0 | Settlement order |
| AUFNRI |  | INH_AUFNRI |  | CHAR | 1 | 0 | Data origin for settlement order field |
| TPLNRI |  | INH_TPLNRI |  | CHAR | 1 | 0 | Data origin for functional location field |
| VKORG |  | VKORG | TVKO | CHAR | 4 | 0 | Sales Organization |
| VKORGI |  | INH_VKORGI |  | CHAR | 1 | 0 | Data origin for sales organization field |
| VTWEG |  | VTWEG | TVKOV | CHAR | 2 | 0 | Distribution Channel |
| VTWEGI |  | INH_VTWEGI |  | CHAR | 1 | 0 | Data origin of distribution channel field |
| SPART |  | SPART | TVTA | CHAR | 2 | 0 | Division |
| SPARTI |  | INH_SPARTI |  | CHAR | 1 | 0 | Data origin for division field |
| ADRNR |  | AD_ADDRNUM | ADRC | CHAR | 10 | 0 | Address number |
| ADRNRI |  | INH_ADRNRI |  | CHAR | 1 | 0 | Data origin for address field |
| OWNER |  | ILOM_OWNER |  | CHAR | 1 | 0 | Object reference indicator |
| VKBUR |  | VKBUR | TVKBZ | CHAR | 4 | 0 | Sales Office |
| VKGRP |  | VKGRP | TVBVK | CHAR | 3 | 0 | Sales Group |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| ABCKZ | ILOA | MANDT | T370C | MANDT |
| ABCKZ | ILOA | ABCKZ | T370C | ABCKZ |
| ADRNR | ILOA | MANDT | ADRC | CLIENT |
| ADRNR | ILOA | ADRNR | ADRC | ADDRNUMBER |
| ADRNR | * |  | ADRC | DATE_FROM |
| ADRNR | * |  | ADRC | NATION |
| ANLNR | ILOA | MANDT | ANLH | MANDT |
| ANLNR | ILOA | BUKRS | ANLH | BUKRS |
| ANLNR | ILOA | ANLNR | ANLH | ANLN1 |
| ANLUN | ILOA | ANLNR | ANLA | ANLN1 |
| ANLUN | ILOA | ANLUN | ANLA | ANLN2 |
| ANLUN | ILOA | MANDT | ANLA | MANDT |
| ANLUN | ILOA | BUKRS | ANLA | BUKRS |
| AUFNR | ILOA | MANDT | AUFK | MANDT |
| AUFNR | ILOA | AUFNR | AUFK | AUFNR |
| BEBER | ILOA | SWERK | T357 | WERKS |
| BEBER | ILOA | BEBER | T357 | BEBER |
| BEBER | ILOA | MANDT | T357 | MANDT |
| BUKRS | ILOA | MANDT | T001 | MANDT |
| BUKRS | ILOA | BUKRS | T001 | BUKRS |
| DAUFN | ILOA | MANDT | AUFK | MANDT |
| DAUFN | ILOA | DAUFN | AUFK | AUFNR |
| GSBER | ILOA | MANDT | TGSB | MANDT |
| GSBER | ILOA | GSBER | TGSB | GSBER |
| KOKRS | ILOA | MANDT | TKA01 | MANDT |
| KOKRS | ILOA | KOKRS | TKA01 | KOKRS |
| KOSTL | ILOA | MANDT | CSKS | MANDT |
| KOSTL | ILOA | KOKRS | CSKS | KOKRS |
| KOSTL | ILOA | KOSTL | CSKS | KOSTL |
| KOSTL | SYST | DATUM | CSKS | DATBI |
| MANDT | ILOA | MANDT | T000 | MANDT |
| PPSID | ILOA | CR_OBJTY | CRID | OBJTY |
| PPSID | ILOA | PPSID | CRID | OBJID |
| PPSID | ILOA | MANDT | CRID | MANDT |
| PROID | ILOA | MANDT | PRPS | MANDT |
| PROID | ILOA | PROID | PRPS | PSPNR |
| SPART | ILOA | SPART | TVTA | SPART |
| SPART | ILOA | MANDT | TVTA | MANDT |
| SPART | ILOA | VKORG | TVTA | VKORG |
| SPART | ILOA | VTWEG | TVTA | VTWEG |
| STORT | ILOA | STORT | T499S | STAND |
| STORT | ILOA | MANDT | T499S | MANDT |
| STORT | ILOA | SWERK | T499S | WERKS |
| SWERK | ILOA | MANDT | T001W | MANDT |
| SWERK | ILOA | SWERK | T001W | WERKS |
| TPLNR | ILOA | MANDT | IFLOT | MANDT |
| TPLNR | ILOA | TPLNR | IFLOT | TPLNR |
| VKBUR | ILOA | VTWEG | TVKBZ | VTWEG |
| VKBUR | ILOA | SPART | TVKBZ | SPART |
| VKBUR | ILOA | VKBUR | TVKBZ | VKBUR |
| VKBUR | ILOA | MANDT | TVKBZ | MANDT |
| VKBUR | ILOA | VKORG | TVKBZ | VKORG |
| VKGRP | ILOA | MANDT | TVBVK | MANDT |
| VKGRP | ILOA | VKBUR | TVBVK | VKBUR |
| VKGRP | ILOA | VKGRP | TVBVK | VKGRP |
| VKORG | ILOA | MANDT | TVKO | MANDT |
| VKORG | ILOA | VKORG | TVKO | VKORG |
| VTWEG | ILOA | VKORG | TVKOV | VKORG |
| VTWEG | ILOA | VTWEG | TVKOV | VTWEG |
| VTWEG | ILOA | MANDT | TVKOV | MANDT |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/iloa.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
