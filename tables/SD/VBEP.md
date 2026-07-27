---
table_name: VBEP
module: SD
short_description: "Sales Document: Schedule Line Data"
source_url: https://leanx.eu/en/sap/table/vbep.html
scraped_date: 2026-07-27
field_count: 61
key_field_count: 4
fk_relationship_count: 43
---

# VBEP — Sales Document: Schedule Line Data

## Overview
VBEP (Sales Document: Schedule Line Data) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link VBEP to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| VBELN | Y | VBELN_VA | VBUK | CHAR | 10 | 0 | Sales Document |
| POSNR | Y | POSNR_VA | VBUP | NUMC | 6 | 0 | Sales Document Item |
| ETENR | Y | ETENR |  | NUMC | 4 | 0 | Delivery Schedule Line Number |
| ETTYP |  | ETTYP | TVEP | CHAR | 2 | 0 | Schedule line category |
| LFREL |  | LFREL |  | CHAR | 1 | 0 | Item is relevant for delivery |
| EDATU |  | EDATU |  | DATS | 8 | 0 | Schedule line date |
| EZEIT |  | EZEIT_VBEP |  | TIMS | 6 | 0 | Arrival time |
| WMENG |  | WMENG |  | QUAN | 13 | 3 | Order quantity in sales units |
| BMENG |  | BMENG |  | QUAN | 13 | 3 | Confirmed Quantity |
| VRKME |  | VRKME | T006 | UNIT | 3 | 0 | Sales unit |
| LMENG |  | LMENG |  | QUAN | 13 | 3 | Required quantity for mat.management in stockkeeping units |
| MEINS |  | MEINS | T006 | UNIT | 3 | 0 | Base Unit of Measure |
| BDDAT |  | BDDAT |  | DATS | 8 | 0 | Requirement date (deadline for procurement) |
| BDART |  | BDART |  | CHAR | 2 | 0 | Requirement type |
| PLART |  | PLART |  | CHAR | 1 | 0 | Planning type |
| VBELE |  | VBELE | VBUK | CHAR | 10 | 0 | Business document number |
| POSNE |  | POSNE | VBUP | NUMC | 6 | 0 | Business item number |
| ETENE |  | ETENE | VBEP | NUMC | 4 | 0 | Schedule line |
| RSDAT |  | RSDAT |  | DATS | 8 | 0 | Earliest possible reservation date |
| IDNNR |  | IDNNR |  | NUMC | 10 | 0 | Maintenance request |
| BANFN |  | BANFN |  | CHAR | 10 | 0 | Purchase Requisition Number |
| BSART |  | BSART | T161 | CHAR | 4 | 0 | Order Type (Purchasing) |
| BSTYP |  | BSTYP |  | CHAR | 1 | 0 | Purchasing Document Category |
| WEPOS |  | WEPOS_A |  | CHAR | 1 | 0 | Confirmation status of schedule line (incl.ALE) |
| REPOS |  | REPOS |  | CHAR | 1 | 0 | Invoice Receipt Indicator |
| LRGDT |  | LRGDT |  | DATS | 8 | 0 | Return date for returnable packaging |
| PRGRS |  | PRGRS |  | CHAR | 1 | 0 | Date type (day, week, month, interval) |
| TDDAT |  | TDDAT_D |  | DATS | 8 | 0 | Transportation Planning Date |
| MBDAT |  | MBDAT |  | DATS | 8 | 0 | Material Staging/Availability Date |
| LDDAT |  | LDDAT |  | DATS | 8 | 0 | Loading Date |
| WADAT |  | WADAT |  | DATS | 8 | 0 | Goods Issue Date |
| CMENG |  | CMENG |  | QUAN | 13 | 3 | Corrected quantity in sales unit |
| LIFSP |  | LIFSP_EP | TVLS | CHAR | 2 | 0 | Schedule line blocked for delivery |
| GRSTR |  | GRSTR |  | NUMC | 3 | 0 | Group definition of structure data |
| ABART |  | ABART |  | CHAR | 1 | 0 | Release type |
| ABRUF |  | ABRUF |  | NUMC | 10 | 0 | Forecast Delivery schedule number |
| ROMS1 |  | DCQNT |  | QUAN | 13 | 3 | Committed quantity |
| ROMS2 |  | ROMS2 |  | QUAN | 13 | 3 | Size 2 |
| ROMS3 |  | ROMS3 |  | QUAN | 13 | 3 | Size 3 |
| ROMEI |  | ROMEI | T006 | UNIT | 3 | 0 | Unit of measure for sizes 1 to 3 |
| RFORM |  | RFORM |  | CHAR | 2 | 0 | Formula key |
| UMVKZ |  | UMVKZ |  | DEC | 5 | 0 | Numerator (factor) for conversion of sales quantity into SKU |
| UMVKN |  | UMVKN |  | DEC | 5 | 0 | Denominator (Divisor) for Conversion of Sales Qty into SKU |
| VERFP |  | VERFP_MAS |  | CHAR | 1 | 0 | Availability confirmed automatically |
| BWART |  | BWART | T156 | CHAR | 3 | 0 | Movement Type (Inventory Management) |
| BNFPO |  | BNFPO | EBAN | NUMC | 5 | 0 | Item Number of Purchase Requisition |
| ETART |  | EDI_ETTYP | TVET | CHAR | 1 | 0 | Schedule line type EDI |
| AUFNR |  | AUFNR | AUFK | CHAR | 12 | 0 | Order Number |
| PLNUM |  | PLNUM | PLAF | CHAR | 10 | 0 | Planned order number |
| SERNR |  | SERNR | SNUM | CHAR | 8 | 0 | BOM explosion number |
| AESKD |  | AESKD |  | CHAR | 17 | 0 | Customer Engineering Change Status |
| ABGES |  | ABGES_CM |  | FLTP | 16 | 16 | Guaranteed (factor between 0 and 1) |
| MBUHR |  | MBUHR |  | TIMS | 6 | 0 | Material Staging Time (Local, Relating to a Plant) |
| TDUHR |  | TDUHR |  | TIMS | 6 | 0 | Transp. Planning Time (Local, Relating to a Shipping Point) |
| LDUHR |  | LDUHR |  | TIMS | 6 | 0 | Loading Time (Local Time Relating to a Shipping Point) |
| WAUHR |  | WAUHR |  | TIMS | 6 | 0 | Time of Goods Issue (Local, Relating to a Plant) |
| AULWE |  | AULWE | VALW | CHAR | 10 | 0 | Route Schedule |
| HANDOVERDATE |  | HANDOVER_DATE |  | DATS | 8 | 0 | Handover Date at the Handover Location |
| HANDOVERTIME |  | HANDOVER_TIME |  | TIMS | 6 | 0 | Handover time at the handover location |
| MBDAT_DRS |  | MBDAT_DRS |  | DATS | 8 | 0 | Material Availability Date Third-Party Order Planning |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| AUFNR | VBEP | MANDT | AUFK | MANDT |
| AUFNR | VBEP | AUFNR | AUFK | AUFNR |
| AULWE | VBEP | MANDT | VALW | MANDT |
| AULWE | VBEP | AULWE | VALW | AULWE |
| BNFPO | VBEP | MANDT | EBAN | MANDT |
| BNFPO | VBEP | BANFN | EBAN | BANFN |
| BNFPO | VBEP | BNFPO | EBAN | BNFPO |
| BSART | VBEP | MANDT | T161 | MANDT |
| BSART | VBEP | BSTYP | T161 | BSTYP |
| BSART | VBEP | BSART | T161 | BSART |
| BWART | VBEP | MANDT | T156 | MANDT |
| BWART | VBEP | BWART | T156 | BWART |
| ETART | VBEP | MANDT | TVET | MANDT |
| ETART | VBEP | ETART | TVET | ETART |
| ETENE | VBEP | ETENE | VBEP | ETENR |
| ETENE | VBEP | MANDT | VBEP | MANDT |
| ETENE | VBEP | VBELE | VBEP | VBELN |
| ETENE | VBEP | POSNE | VBEP | POSNR |
| ETTYP | VBEP | ETTYP | TVEP | ETTYP |
| ETTYP | VBEP | MANDT | TVEP | MANDT |
| LIFSP | VBEP | MANDT | TVLS | MANDT |
| LIFSP | VBEP | LIFSP | TVLS | LIFSP |
| MANDT | VBEP | MANDT | T000 | MANDT |
| MEINS | VBEP | MEINS | T006 | MSEHI |
| MEINS | VBEP | MANDT | T006 | MANDT |
| PLNUM | VBEP | PLNUM | PLAF | PLNUM |
| PLNUM | VBEP | MANDT | PLAF | MANDT |
| POSNE | VBEP | VBELE | VBUP | VBELN |
| POSNE | VBEP | POSNE | VBUP | POSNR |
| POSNE | VBEP | MANDT | VBUP | MANDT |
| POSNR | VBEP | MANDT | VBUP | MANDT |
| POSNR | VBEP | VBELN | VBUP | VBELN |
| POSNR | VBEP | POSNR | VBUP | POSNR |
| ROMEI | VBEP | MANDT | T006 | MANDT |
| ROMEI | VBEP | ROMEI | T006 | MSEHI |
| SERNR | VBEP | MANDT | SNUM | MANDT |
| SERNR | VBEP | SERNR | SNUM | SERNR |
| VBELE | VBEP | MANDT | VBUK | MANDT |
| VBELE | VBEP | VBELE | VBUK | VBELN |
| VBELN | VBEP | MANDT | VBUK | MANDT |
| VBELN | VBEP | VBELN | VBUK | VBELN |
| VRKME | VBEP | MANDT | T006 | MANDT |
| VRKME | VBEP | VRKME | T006 | MSEHI |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/vbep.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
