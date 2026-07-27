---
table_name: PLAF
module: PP
short_description: "Planned Order"
source_url: https://leanx.eu/en/sap/table/plaf.html
scraped_date: 2026-07-27
field_count: 122
key_field_count: 2
fk_relationship_count: 62
---

# PLAF — Planned Order

## Overview
PLAF (Planned Order) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link PLAF to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT |  | CLNT | 3 | 0 | Client |
| PLNUM | Y | PLNUM |  | CHAR | 10 | 0 | Planned order number |
| MATNR |  | PLMAT | MARA | CHAR | 18 | 0 | Planning material |
| PLWRK |  | PLWRK | T001W | CHAR | 4 | 0 | Planning Plant |
| PWWRK |  | PWWRK | T001W | CHAR | 4 | 0 | Production plant in planned order |
| PAART |  | PAART |  | CHAR | 4 | 0 | Order type |
| BESKZ |  | BESKZ |  | CHAR | 1 | 0 | Procurement Type |
| SOBES |  | SOBES |  | CHAR | 1 | 0 | Special procurement type |
| GSMNG |  | GSMNG |  | QUAN | 13 | 3 | Total planned order quantity |
| TLMNG |  | TLMNG |  | QUAN | 13 | 3 | Partial lot quantity |
| AVMNG |  | AVMNG |  | QUAN | 13 | 3 | Fixed quantity of scrap from production |
| BDMNG |  | BDMNG |  | QUAN | 13 | 3 | Requirement Quantity |
| PSTTR |  | PSTTR |  | DATS | 8 | 0 | Order start date in planned order |
| PEDTR |  | PEDTR |  | DATS | 8 | 0 | Order finish date in the planned order |
| PERTR |  | PERTR |  | DATS | 8 | 0 | Planned opening date in planned order |
| WEBAZ |  | PLWEZ |  | DEC | 3 | 0 | Goods receipt processing time in days |
| DISPO |  | DISPO | T024D | CHAR | 3 | 0 | MRP Controller (Materials Planner) |
| UMSKZ |  | PLUMS |  | CHAR | 1 | 0 | Conversion indicator for planned order |
| AUFFX |  | PLAFX |  | CHAR | 1 | 0 | Firming indicator for planned order data |
| STLFX |  | PLSFX |  | CHAR | 1 | 0 | Fixing indicator for BOM explosion |
| KNTTP |  | KNTTP | T163K | CHAR | 1 | 0 | Account Assignment Category |
| KDAUF |  | KDAUF | VBUK | CHAR | 10 | 0 | Sales Order Number |
| KDPOS |  | KDPOS |  | NUMC | 6 | 0 | Item Number in Sales Order |
| KDEIN |  | KDEIN |  | NUMC | 4 | 0 | Delivery Schedule for Sales Order |
| PROJN |  | PROJN |  | CHAR | 16 | 0 | Old: Project number : No longer used --> PS_POSNR |
| RSNUM |  | RSNUM |  | NUMC | 10 | 0 | Number of Reservation/Dependent Requirement |
| QUNUM |  | QUNUM |  | CHAR | 10 | 0 | Number of Quota Arrangement |
| QUPOS |  | QUPOS |  | NUMC | 3 | 0 | Quota Arrangement Item |
| FLIEF |  | FLIEF | LFA1 | CHAR | 10 | 0 | Fixed Vendor |
| KONNR |  | KONNR | EKKO | CHAR | 10 | 0 | Number of Principal Purchase Agreement |
| KTPNR |  | KTPNR | EKPO | NUMC | 5 | 0 | Item Number of Principal Purchase Agreement |
| EKORG |  | EKORG | T024E | CHAR | 4 | 0 | Purchasing Organization |
| LGORT |  | LGORT_D | T001L | CHAR | 4 | 0 | Storage Location |
| NUMVR |  | NUMVR |  | NUMC | 2 | 0 | Version number |
| KZVBR |  | KZVBR |  | CHAR | 1 | 0 | Consumption Posting |
| SOBKZ |  | SOBKZ | T148 | CHAR | 1 | 0 | Special Stock Indicator |
| PSPEL |  | PS_POSNR |  | NUMC | 8 | 0 | WBS Element |
| SERNR |  | SERNR | SNUM | CHAR | 8 | 0 | BOM explosion number |
| PALTR |  | PALTR |  | DATS | 8 | 0 | Explosion date |
| TECHS |  | TECHS |  | CHAR | 12 | 0 | Parameter Variant/Standard Variant |
| STLAN |  | STLAN |  | CHAR | 1 | 0 | BOM Usage |
| STALT |  | STALT |  | CHAR | 2 | 0 | Alternative BOM |
| STSTA |  | STLST | T415S | NUMC | 2 | 0 | BOM status |
| AENNR |  | AENNR |  | CHAR | 12 | 0 | Change Number |
| ARSNR |  | ARSNR |  | NUMC | 10 | 0 | Settlement reservation number |
| ARSPS |  | ARSPS |  | NUMC | 4 | 0 | Item number of the settlement reservation |
| VERTO |  | SA_VERTO | T437V | CHAR | 4 | 0 | Distribution key for quantity produced |
| VERID |  | VERID | MKAL | CHAR | 4 | 0 | Production Version |
| AUFNR |  | SA_AUFNR | SAFK | CHAR | 12 | 0 | Run schedule header number |
| TRART |  | TRART |  | CHAR | 1 | 0 | Scheduling type of the planned order |
| PLGRP |  | FEVOR | T024F | CHAR | 3 | 0 | Production Supervisor |
| TERST |  | TERST |  | DATS | 8 | 0 | Start date for production |
| TERED |  | TERED |  | DATS | 8 | 0 | Finish date for production |
| BEDID |  | BEDID |  | NUMC | 12 | 0 | ID of the capacity requirements record |
| AUFPL |  | CO_AUFPL |  | NUMC | 10 | 0 | Routing number of operations in the order |
| LINID |  | SP_OPID |  | NUMC | 15 | 0 | ID for a schedule record |
| TRMKZ |  | TRMFL |  | CHAR | 1 | 0 | Scheduling indicator |
| TRMER |  | TRMER |  | CHAR | 2 | 0 | Scheduling error |
| REDKZ |  | REDKZ |  | CHAR | 1 | 0 | Reduction indicator for scheduling |
| TRMHK |  | TRMHK |  | CHAR | 1 | 0 | Scheduling source |
| PLNNR |  | PLNNR |  | CHAR | 8 | 0 | Key for Task List Group |
| PLNAL |  | PLNAL |  | CHAR | 2 | 0 | Group Counter |
| PLNTY |  | PLNTY |  | CHAR | 1 | 0 | Task List Type |
| FRTHW |  | FRTHW |  | CHAR | 1 | 0 | Production note in the planned order |
| RGEKZ |  | CO_RGEKZ |  | CHAR | 1 | 0 | Indicator: Backflushing for order |
| MEINS |  | MEINS | T006 | UNIT | 3 | 0 | Base Unit of Measure |
| CUOBJ |  | CUOBJ |  | NUMC | 18 | 0 | Configuration (internal object number) |
| REVLV |  | REVLV |  | CHAR | 2 | 0 | Revision Level |
| ABMNG |  | ABMNG |  | QUAN | 13 | 3 | Reduced quantity in the planned order |
| RATID |  | RATID |  | NUMC | 12 | 0 | Index for the results of scheduling production rates |
| GROID |  | GROID |  | NUMC | 12 | 0 | Index for rough scheduling results |
| RATER |  | RATER |  | CHAR | 2 | 0 | Scheduling error in scheduling production rates |
| GROER |  | GROER |  | CHAR | 2 | 0 | Scheduling error in rough scheduling |
| OBART |  | OBART |  | CHAR | 1 | 0 | Object type |
| PLSCN |  | PLSCN | PLSC | NUMC | 3 | 0 | Planning Scenario of Long-Term Planning |
| SBNUM |  | SBNUM |  | NUMC | 10 | 0 | Simulation requirements number |
| KBNKZ |  | KBNKZ |  | CHAR | 1 | 0 | Kanban Indicator |
| KAPFX |  | KAPFX |  | CHAR | 1 | 0 | Indicator: capacity for planned order dispatched |
| SEQNR |  | CY_SEQNR |  | NUMC | 14 | 0 | Seq. number order |
| PSTTI |  | PSTTI |  | TIMS | 6 | 0 | Start Time of Planned Order |
| PEDTI |  | PEDTI |  | TIMS | 6 | 0 | End Time of Planned Order |
| MONKZ |  | MONKZ |  | CHAR | 1 | 0 | Indicator: for assembly order procedures |
| PRNKZ |  | PRNKZ |  | CHAR | 1 | 0 | Ind.: Leading order in collective order is planned ordre |
| MDPBV |  | MDPBV |  | CHAR | 1 | 0 | Planned order: confirmation of availability |
| VFMNG |  | VFMNG |  | QUAN | 13 | 3 | Planned order: committed quantity |
| MDACH |  | MDACH | T46AC | CHAR | 2 | 0 | Action control: planned order processing |
| MDACC |  | MDACC | T46AS | CHAR | 4 | 0 | Action: planned order processing |
| MDACD |  | MDACD |  | DATS | 8 | 0 | Date of action: planned order |
| MDACT |  | MDACT |  | TIMS | 6 | 0 | Time of action: Planned order processing |
| GSBTR |  | GSBTR_PLAF |  | DATS | 8 | 0 | Total commitment date of plnd ord. after ATP check f.comps. |
| PLETX |  | PLETX |  | CHAR | 1 | 0 | Planned order shift quantities exist |
| PRSCH |  | MD_PRSCHED |  | CHAR | 1 | 0 | Planned order: scheduling using production dates |
| LVSCH |  | MD_LVSCHED |  | CHAR | 1 | 0 | Planned order: leading scheduling level (determines dates) |
| KZAVC |  | KZAVC |  | CHAR | 1 | 0 | Indicator for type of availability check |
| VRPLA |  | VRPLA |  | CHAR | 1 | 0 | Indicator: planning without final assembly |
| PBDNR |  | PBDNR |  | CHAR | 10 | 0 | Requirements Plan Number |
| AGREQ |  | AGREQ |  | CHAR | 1 | 0 | Requirements totaling |
| UMREZ |  | UMREZ |  | DEC | 5 | 0 | Numerator for Conversion to Base Units of Measure |
| UMREN |  | UMREN |  | DEC | 5 | 0 | Denominator for conversion to base units of measure |
| ERFMG |  | ERFMG |  | QUAN | 13 | 3 | Quantity in Unit of Entry |
| ERFME |  | ERFME | T006 | UNIT | 3 | 0 | Unit of Entry |
| RQNUM |  | RQNUM |  | NUMC | 10 | 0 | Requirements record number |
| KZBWS |  | KZBWS |  | CHAR | 1 | 0 | Valuation of Special Stock |
| WEMNG |  | WEMNG |  | QUAN | 13 | 3 | Quantity of Goods Received |
| WAMNG |  | WAMNG |  | QUAN | 13 | 3 | Issued Quantity |
| EDGNO |  | EDGNO | M60I | NUMC | 17 | 0 | Internal number for edge of object dependencies tree |
| LBLKZ |  | LBLKZ |  | CHAR | 1 | 0 | Subcontracting vendor |
| EMLIF |  | EMLIF |  | CHAR | 10 | 0 | Vendor to be supplied/who is to receive delivery |
| BERID |  | BERID | MDLV | CHAR | 10 | 0 | MRP Area |
| UBERI |  | UBERI |  | CHAR | 10 | 0 | Issuing MRP area when transferring stock |
| EMATN |  | EMATN |  | CHAR | 18 | 0 | Material Number Corresponding to Manufacturer Part Number |
| REMFL |  | REMFL |  | CHAR | 1 | 0 | Repetitive Manufacturing indicator |
| PSTMP |  | PSTMP |  | DEC | 15 | 0 | Last Change to Planned Order: Time Stamp |
| PUSER |  | PUSER |  | CHAR | 12 | 0 | Last Change to Planned Order: User |
| BADI |  | MD_BADI |  | CHAR | 1 | 0 | Object change via active Business Add-In |
| STAEX |  | MD_STAEX |  | CHAR | 2 | 0 | Status information on BOM explosion in planned order |
| RESLO |  | RESLO | T001L | CHAR | 4 | 0 | Issuing Storage Location for Stock Transport Order |
| SRM_CONTRACT_ID |  | SRM_CONTRACT_ID |  | CHAR | 10 | 0 | Central Contract |
| SRM_CONTRACT_ITM |  | SRM_CONTRACT_ITEM |  | NUMC | 10 | 0 | Central Contract Item Number |
| MEDKZ |  | MEDKZ |  | CHAR | 1 | 0 | Indicator for Distributed Planned Order |
| CNFQTY |  | MD_MES_CNF_QTY |  | QUAN | 13 | 3 | Total Confirmed Qty Planned Order (Repetitive Manufacturing) |
| KUNNR |  | KUNNR |  | CHAR | 10 | 0 | Customer Number |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| AUFNR | PLAF | MANDT | SAFK | MANDT |
| AUFNR | PLAF | AUFNR | SAFK | AUFNR |
| BERID | PLAF | MANDT | MDLV | MANDT |
| BERID | PLAF | BERID | MDLV | BERID |
| DISPO | PLAF | PLWRK | T024D | WERKS |
| DISPO | PLAF | DISPO | T024D | DISPO |
| DISPO | PLAF | MANDT | T024D | MANDT |
| EDGNO | PLAF | MANDT | M60I | MANDT |
| EDGNO | PLAF | EDGNO | M60I | EDGNO |
| EKORG | PLAF | MANDT | T024E | MANDT |
| EKORG | PLAF | EKORG | T024E | EKORG |
| ERFME | PLAF | MANDT | T006 | MANDT |
| ERFME | PLAF | ERFME | T006 | MSEHI |
| FLIEF | PLAF | FLIEF | LFA1 | LIFNR |
| FLIEF | PLAF | MANDT | LFA1 | MANDT |
| KDAUF | PLAF | MANDT | VBUK | MANDT |
| KDAUF | PLAF | KDAUF | VBUK | VBELN |
| KNTTP | PLAF | KNTTP | T163K | KNTTP |
| KNTTP | PLAF | MANDT | T163K | MANDT |
| KONNR | PLAF | MANDT | EKKO | MANDT |
| KONNR | PLAF | KONNR | EKKO | EBELN |
| KTPNR | PLAF | MANDT | EKPO | MANDT |
| KTPNR | PLAF | KONNR | EKPO | EBELN |
| KTPNR | PLAF | KTPNR | EKPO | EBELP |
| LGORT | PLAF | MANDT | T001L | MANDT |
| LGORT | PLAF | PLWRK | T001L | WERKS |
| LGORT | PLAF | LGORT | T001L | LGORT |
| MATNR | PLAF | MANDT | MARA | MANDT |
| MATNR | PLAF | MATNR | MARA | MATNR |
| MDACC | PLAF | MDACC | T46AS | MDACC |
| MDACC | PLAF | MANDT | T46AS | MANDT |
| MDACH | PLAF | MANDT | T46AC | MANDT |
| MDACH | PLAF | MDACH | T46AC | MDACH |
| MDACH | * |  | T46AC | ACCFM |
| MDACH | * |  | T46AC | ACCTO |
| MEINS | PLAF | MANDT | T006 | MANDT |
| MEINS | PLAF | MEINS | T006 | MSEHI |
| PLGRP | PLAF | PWWRK | T024F | WERKS |
| PLGRP | PLAF | PLGRP | T024F | FEVOR |
| PLGRP | PLAF | MANDT | T024F | MANDT |
| PLSCN | PLAF | MANDT | PLSC | MANDT |
| PLSCN | PLAF | PLSCN | PLSC | PLSCN |
| PLWRK | PLAF | MANDT | T001W | MANDT |
| PLWRK | PLAF | PLWRK | T001W | WERKS |
| PWWRK | PLAF | PWWRK | T001W | WERKS |
| PWWRK | PLAF | MANDT | T001W | MANDT |
| RESLO | PLAF | PWWRK | T001L | WERKS |
| RESLO | PLAF | RESLO | T001L | LGORT |
| RESLO | PLAF | MANDT | T001L | MANDT |
| SERNR | PLAF | SERNR | SNUM | SERNR |
| SERNR | PLAF | MANDT | SNUM | MANDT |
| SOBKZ | PLAF | MANDT | T148 | MANDT |
| SOBKZ | PLAF | SOBKZ | T148 | SOBKZ |
| STSTA | PLAF | MANDT | T415S | MANDT |
| STSTA | PLAF | STSTA | T415S | STLST |
| VERID | PLAF | VERID | MKAL | VERID |
| VERID | PLAF | MANDT | MKAL | MANDT |
| VERID | PLAF | MATNR | MKAL | MATNR |
| VERID | PLAF | PWWRK | MKAL | WERKS |
| VERTO | PLAF | MANDT | T437V | MANDT |
| VERTO | PLAF | PWWRK | T437V | WERKS |
| VERTO | PLAF | VERTO | T437V | VERTL |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/plaf.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
