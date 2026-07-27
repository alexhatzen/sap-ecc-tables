---
table_name: STPO
module: PP
short_description: "BOM item"
source_url: https://leanx.eu/en/sap/table/stpo.html
scraped_date: 2026-07-27
field_count: 125
key_field_count: 5
fk_relationship_count: 55
---

# STPO — BOM item

## Overview
STPO (BOM item) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link STPO to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| STLTY | Y | STLTY |  | CHAR | 1 | 0 | BOM category |
| STLNR | Y | STNUM |  | CHAR | 8 | 0 | Bill of material |
| STLKN | Y | STLKN |  | NUMC | 8 | 0 | BOM item node number |
| STPOZ | Y | CIM_COUNT |  | NUMC | 8 | 0 | Internal counter |
| DATUV |  | DATUV |  | DATS | 8 | 0 | Valid-From Date |
| TECHV |  | TECHV |  | CHAR | 12 | 0 | Technical status from |
| AENNR |  | AENNR | AENR | CHAR | 12 | 0 | Change Number |
| LKENZ |  | LKENZ |  | CHAR | 1 | 0 | Deletion Indicator |
| VGKNT |  | VGKNT |  | NUMC | 8 | 0 | Predecessor Node |
| VGPZL |  | VGPZL |  | NUMC | 8 | 0 | Previous item counter |
| ANDAT |  | ANDAT |  | DATS | 8 | 0 | Date record created on |
| ANNAM |  | ANNAM |  | CHAR | 12 | 0 | User who created record |
| AEDAT |  | AEDAT |  | DATS | 8 | 0 | Changed On |
| AENAM |  | AENAM |  | CHAR | 12 | 0 | Name of Person Who Changed Object |
| IDNRK |  | IDNRK |  | CHAR | 18 | 0 | BOM component |
| PSWRK |  | PSWRK | T001W | CHAR | 4 | 0 | Issuing plant |
| POSTP |  | POSTP | T418 | CHAR | 1 | 0 | Item Category (Bill of Material) |
| POSNR |  | SPOSN |  | CHAR | 4 | 0 | BOM Item Number |
| SORTF |  | SORTP |  | CHAR | 10 | 0 | Sort String |
| MEINS |  | KMPME | T006 | UNIT | 3 | 0 | Component unit of measure |
| MENGE |  | KMPMG |  | QUAN | 13 | 3 | Component quantity |
| FMENG |  | FMNGE |  | CHAR | 1 | 0 | Fixed qty |
| AUSCH |  | KAUSF |  | DEC | 5 | 2 | Component scrap in percent |
| AVOAU |  | AVOAU |  | DEC | 5 | 2 | Operation scrap |
| NETAU |  | NETAU |  | CHAR | 1 | 0 | Indicator: Net scrap |
| SCHGT |  | SCHGT |  | CHAR | 1 | 0 | Indicator: Bulk Material |
| BEIKZ |  | BEIKZ | T417 | CHAR | 1 | 0 | Material Provision Indicator |
| ERSKZ |  | ERSKZ | T413 | CHAR | 1 | 0 | Indicator: spare part |
| RVREL |  | RVREL | TVRL | CHAR | 1 | 0 | Indicator: item relevant to sales |
| SANFE |  | SANFE |  | CHAR | 1 | 0 | Indicator: item relevant to production |
| SANIN |  | SANIN |  | CHAR | 1 | 0 | Indicator: item relevant to plant maintenance |
| SANKA |  | CS_SANKA | TCK08 | CHAR | 1 | 0 | Indicator for relevancy to costing |
| SANKO |  | SANKO |  | CHAR | 1 | 0 | Indicator: item relevant to engineering |
| SANVS |  | SANVS |  | CHAR | 1 | 0 | Indicator: high-level configuration |
| STKKZ |  | STKKZ |  | CHAR | 1 | 0 | PM assembly indicator |
| REKRI |  | REKRI |  | CHAR | 1 | 0 | Indicator: BOM is recursive |
| REKRS |  | REKRS |  | CHAR | 1 | 0 | Indicator: recursiveness allowed |
| CADPO |  | CADPO |  | CHAR | 1 | 0 | CAD Indicator |
| NFMAT |  | CS_NFMAT | MARA | CHAR | 18 | 0 | Follow-up material in BOM item - NOT IN USE |
| NLFZT |  | NLFZT |  | DEC | 3 | 0 | Lead-time offset |
| VERTI |  | SA_VERTI | T437V | CHAR | 4 | 0 | Distribution key for component consumption |
| ALPOS |  | ALPOS |  | CHAR | 1 | 0 | Indicator: alternative item |
| EWAHR |  | EWAHR |  | DEC | 3 | 0 | Usage probability in % (alternative item) |
| EKGRP |  | EKGRP | T024 | CHAR | 3 | 0 | Purchasing Group |
| LIFZT |  | LIFZT |  | DEC | 3 | 0 | Delivery time in days |
| LIFNR |  | LIFNR | LFA1 | CHAR | 10 | 0 | Account Number of Vendor or Creditor |
| PREIS |  | CPREI |  | CURR | 11 | 2 | Price |
| PEINH |  | PEINH |  | DEC | 5 | 0 | Price Unit |
| WAERS |  | WAERS | TCURC | CUKY | 5 | 0 | Currency Key |
| SAKTO |  | SAKTO |  | CHAR | 10 | 0 | Cost element |
| ROANZ |  | ROANZ |  | QUAN | 13 | 3 | Number of variable-size items |
| ROMS1 |  | ROMS1 |  | QUAN | 13 | 3 | Size 1 |
| ROMS2 |  | ROMS2 |  | QUAN | 13 | 3 | Size 2 |
| ROMS3 |  | ROMS3 |  | QUAN | 13 | 3 | Size 3 |
| ROMEI |  | ROMEI | T006 | UNIT | 3 | 0 | Unit of measure for sizes 1 to 3 |
| ROMEN |  | ROMEN |  | QUAN | 13 | 3 | Quantity of variable-size item |
| RFORM |  | RFORM | T418F | CHAR | 2 | 0 | Formula key |
| UPSKZ |  | UPSKZ |  | CHAR | 1 | 0 | Indicator: sub-items exist |
| VALKZ |  | VALKZ |  | CHAR | 1 | 0 | Indicator: item in more than one alternative |
| LTXSP |  | LTXSP_CP | T002 | LANG | 1 | 0 | Long Text Language, for Creation of a Change Document |
| POTX1 |  | POTX1 |  | CHAR | 40 | 0 | BOM Item Text (Line 1) |
| POTX2 |  | POTX2 |  | CHAR | 40 | 0 | BOM item text (line 2) |
| OBJTY |  | OBJTY |  | CHAR | 1 | 0 | Object type (BOM item) |
| MATKL |  | MATKL | T023 | CHAR | 9 | 0 | Material Group |
| WEBAZ |  | WEBAZ |  | DEC | 3 | 0 | Goods Receipt Processing Time in Days |
| DOKAR |  | DOKAR | TDWA | CHAR | 3 | 0 | Document Type |
| DOKNR |  | DOKNR |  | CHAR | 25 | 0 | Document number |
| DOKVR |  | DOKVR |  | CHAR | 2 | 0 | Document Version |
| DOKTL |  | DOKTL_D |  | CHAR | 3 | 0 | Document Part |
| CSSTR |  | CSSTR |  | DEC | 5 | 2 | Average material purity in % |
| CLASS |  | KLASSE_D |  | CHAR | 18 | 0 | Class number |
| KLART |  | KLASSENART | TCLA | CHAR | 3 | 0 | Class Type |
| POTPR |  | POTPR | T418 | CHAR | 1 | 0 | Resulting item category |
| AWAKZ |  | AWAKZ |  | CHAR | 1 | 0 | Selection indicator for configurable BOMs |
| INSKZ |  | INSKZ |  | CHAR | 1 | 0 | Instance indicator |
| VCEKZ |  | VCEKZ |  | CHAR | 1 | 0 | Indicator: not displayed in configuration editor |
| VSTKZ |  | VSTKZ |  | CHAR | 1 | 0 | Indicator: not displayed in single-level configuration |
| VACKZ |  | VACKZ |  | CHAR | 1 | 0 | Indicator: not displayed in automatic configuration |
| EKORG |  | EKORG | T024E | CHAR | 4 | 0 | Purchasing Organization |
| CLOBK |  | CLOBK |  | CHAR | 1 | 0 | Required Component |
| CLMUL |  | CLMULT |  | CHAR | 1 | 0 | Multiple Selection Allowed |
| CLALT |  | CLALT |  | CHAR | 1 | 0 | Alternative Display Format |
| CVIEW |  | ABTEILUNG |  | CHAR | 10 | 0 | Organizational Area |
| KNOBJ |  | KNOBJ |  | NUMC | 18 | 0 | Number of Object with Assigned Dependencies |
| LGORT |  | CSLGO | T001L | CHAR | 4 | 0 | Issue location for production order |
| KZKUP |  | KZKUP |  | CHAR | 1 | 0 | Indicator: co-product |
| INTRM |  | INTRM |  | CHAR | 18 | 0 | Intra Material |
| TPEKZ |  | TPEKZ |  | CHAR | 1 | 0 | Indicator: restrictions exist |
| STVKN |  | STVKN |  | NUMC | 8 | 0 | Inherited node number of BOM item |
| DVDAT |  | DVDAT |  | DATS | 8 | 0 | Date of last date shift |
| DVNAM |  | DVNAM |  | CHAR | 12 | 0 | Name of the user who carried out the date shift |
| DSPST |  | CS_DISPO | T414 | CHAR | 2 | 0 | Explosion type |
| ALPST |  | CS_ALPST |  | CHAR | 1 | 0 | Alternative item: strategy |
| ALPRF |  | CS_ALPRF |  | NUMC | 2 | 0 | Alternative item: ranking order |
| ALPGR |  | CS_ALPGR |  | CHAR | 2 | 0 | Alternative item: group |
| KZNFP |  | CS_KZNFP |  | CHAR | 1 | 0 | Indicator: Follow-Up Item |
| NFGRP |  | CS_NFGRP |  | CHAR | 2 | 0 | Follow-up group |
| NFEAG |  | CS_NFEAG |  | CHAR | 2 | 0 | Discontinuation group |
| KNDVB |  | CS_KNDVB |  | CHAR | 1 | 0 | Indicator: manual change to sales order BOM |
| KNDBZ |  | CS_KNDBZ |  | CHAR | 1 | 0 | Indicator: BOM item changed/selected via obj. dependencies |
| KSTTY |  | CS_KSTTY |  | CHAR | 1 | 0 | BOM category of original sales order BOM item |
| KSTNR |  | CS_KSTNR |  | CHAR | 8 | 0 | Bill of material for original sales order BOM item |
| KSTKN |  | CS_KSTKN |  | NUMC | 8 | 0 | Node number of original sales order BOM item |
| KSTPZ |  | CS_KSTPZ |  | NUMC | 8 | 0 | Counter for original sales order BOM item |
| CLSZU |  | CS_CLSZU |  | NUMC | 8 | 0 | Classification number |
| KZCLB |  | CS_KZCLB |  | CHAR | 1 | 0 | Indicator: classification as selection condition |
| AEHLP |  | CC_AEHLP |  | NUMC | 2 | 0 | Date Shift Hierarchy Indicator |
| PRVBE |  | PRVBE | PVBE | CHAR | 10 | 0 | Production Supply Area |
| NLFZV |  | CS_NLFZV |  | DEC | 3 | 0 | Lead-time offset for operation |
| NLFMV |  | CS_NLFMV | T006 | UNIT | 3 | 0 | Unit for lead-time offset for operation |
| IDPOS |  | CS_IDPOS |  | CHAR | 20 | 0 | Item group |
| IDHIS |  | CS_IDHIS |  | NUMC | 5 | 0 | History counter |
| IDVAR |  | CS_IDVAR |  | CHAR | 5 | 0 | Component Variant |
| ALEKZ |  | CS_ALEKZ |  | CHAR | 1 | 0 | ALE indicator |
| ITMID |  | CS_ITMID |  | CHAR | 8 | 0 | External identification of an item |
| GUID |  | CS_CHAR22 |  | CHAR | 22 | 0 | Temporarily not used |
| ITSOB |  | CS_SOBSL |  | CHAR | 2 | 0 | Special procurement type for BOM item |
| RFPNT |  | CN_RFPNT | TCNRFP | CHAR | 20 | 0 | Reference point for BOM transfer |
| GUIDX |  | CS_GUID |  | RAW | 16 | 0 | Global identification of an item's change status |
| YY_RDS_PP |  | Y_RDS_PP |  | CHAR | 40 | 0 | Reference Designator (RDS-PP) |
| YY_PDMLINKID |  | Y_PDMLINKID |  | CHAR | 36 | 0 | PDMLink BOM Component ID |
| YY_ITEM_COMMONID |  | Y_COMMONID |  | CHAR | 36 | 0 | BOMCommonID |
| CUFACTOR |  | /CUM/CUFACTOR |  | NUMC | 6 | 0 | CU: Number of CU Instances |
| FUNCID |  | CCC_FUNCID |  | CHAR | 40 | 0 | Function Identifier |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| AENNR | STPO | MANDT | AENR | MANDT |
| AENNR | STPO | AENNR | AENR | AENNR |
| BEIKZ | STPO | MANDT | T417 | MANDT |
| BEIKZ | STPO | BEIKZ | T417 | BEIKZ |
| DOKAR | STPO | MANDT | TDWA | MANDT |
| DOKAR | STPO | DOKAR | TDWA | DOKAR |
| DSPST | STPO | MANDT | T414 | MANDT |
| DSPST | STPO | DSPST | T414 | DISPO |
| EKGRP | STPO | MANDT | T024 | MANDT |
| EKGRP | STPO | EKGRP | T024 | EKGRP |
| EKORG | STPO | EKORG | T024E | EKORG |
| EKORG | STPO | MANDT | T024E | MANDT |
| ERSKZ | STPO | MANDT | T413 | MANDT |
| ERSKZ | STPO | ERSKZ | T413 | ERSKZ |
| KLART | STPO | MANDT | TCLA | MANDT |
| KLART | STPO | KLART | TCLA | KLART |
| LGORT | * |  | T001L | WERKS |
| LGORT | STPO | LGORT | T001L | LGORT |
| LGORT | STPO | MANDT | T001L | MANDT |
| LIFNR | STPO | MANDT | LFA1 | MANDT |
| LIFNR | STPO | LIFNR | LFA1 | LIFNR |
| LTXSP | STPO | LTXSP | T002 | SPRAS |
| MANDT | STPO | MANDT | T000 | MANDT |
| MATKL | STPO | MANDT | T023 | MANDT |
| MATKL | STPO | MATKL | T023 | MATKL |
| MEINS | STPO | MANDT | T006 | MANDT |
| MEINS | STPO | MEINS | T006 | MSEHI |
| NFMAT | STPO | MANDT | MARA | MANDT |
| NFMAT | STPO | NFMAT | MARA | MATNR |
| NLFMV | STPO | MANDT | T006 | MANDT |
| NLFMV | STPO | NLFMV | T006 | MSEHI |
| POSTP | STPO | MANDT | T418 | MANDT |
| POSTP | STPO | POSTP | T418 | POSTP |
| POTPR | STPO | MANDT | T418 | MANDT |
| POTPR | STPO | POTPR | T418 | POSTP |
| PRVBE | STPO | MANDT | PVBE | MANDT |
| PRVBE | * |  | PVBE | WERKS |
| PRVBE | STPO | PRVBE | PVBE | PRVBE |
| PSWRK | STPO | MANDT | T001W | MANDT |
| PSWRK | STPO | PSWRK | T001W | WERKS |
| RFORM | STPO | MANDT | T418F | MANDT |
| RFORM | STPO | RFORM | T418F | RFORM |
| RFPNT | STPO | RFPNT | TCNRFP | RFPNT |
| RFPNT | STPO | MANDT | TCNRFP | MANDT |
| ROMEI | STPO | MANDT | T006 | MANDT |
| ROMEI | STPO | ROMEI | T006 | MSEHI |
| RVREL | STPO | RVREL | TVRL | RVREL |
| RVREL | STPO | MANDT | TVRL | MANDT |
| SANKA | STPO | MANDT | TCK08 | MANDT |
| SANKA | STPO | SANKA | TCK08 | SELKZ |
| VERTI | STPO | MANDT | T437V | MANDT |
| VERTI | * |  | T437V | WERKS |
| VERTI | STPO | VERTI | T437V | VERTL |
| WAERS | STPO | MANDT | TCURC | MANDT |
| WAERS | STPO | WAERS | TCURC | WAERS |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/stpo.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
