---
table_name: LTAK
module: WM
short_description: "WM transfer order header"
source_url: https://leanx.eu/en/sap/table/ltak.html
scraped_date: 2026-07-27
field_count: 65
key_field_count: 3
fk_relationship_count: 22
---

# LTAK — WM transfer order header

## Overview
LTAK (WM transfer order header) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link LTAK to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT |  | CLNT | 3 | 0 | Client |
| LGNUM | Y | LGNUM | T300 | CHAR | 3 | 0 | Warehouse Number / Warehouse Complex |
| TANUM | Y | TANUM |  | NUMC | 10 | 0 | Transfer Order Number |
| BWART |  | BWART | T156 | CHAR | 3 | 0 | Movement Type (Inventory Management) |
| BWLVS |  | BWLVS | T333 | NUMC | 3 | 0 | Movement Type for Warehouse Management |
| TBPRI |  | TBPRI |  | CHAR | 1 | 0 | Transfer Priority |
| TRART |  | LVS_TRART | T333A | CHAR | 1 | 0 | Shipment Type |
| BDATU |  | LTAK_BDATU |  | DATS | 8 | 0 | Creation Date of Transfer Order |
| BZEIT |  | LTAK_BZEIT |  | TIMS | 6 | 0 | Creation time of transfer order |
| BNAME |  | LVS_BNAME |  | CHAR | 12 | 0 | User Name |
| REFNR |  | LVS_REFNR | T311 | CHAR | 10 | 0 | Group |
| TBNUM |  | TBNUM |  | NUMC | 10 | 0 | Transfer Requirement Number |
| UBNUM |  | UBNUM |  | NUMC | 10 | 0 | Posting Change Number |
| VBELN |  | VBELN |  | CHAR | 10 | 0 | Sales and Distribution Document Number |
| KQUIT |  | LTAK_KQUIT |  | CHAR | 1 | 0 | Indicator: Confirmation |
| QDATU |  | LTAK_QDATU |  | DATS | 8 | 0 | Date of Confirmation |
| MBLNR |  | MBLNR |  | CHAR | 10 | 0 | Number of Material Document |
| MJAHR |  | MJAHR |  | NUMC | 4 | 0 | Material Document Year |
| BETYP |  | LVS_BETYP | T308 | CHAR | 1 | 0 | Requirement Type |
| BENUM |  | LVS_BENUM |  | CHAR | 10 | 0 | Requirement Number |
| DRUKZ |  | LVS_DRUKZ | T329F | CHAR | 2 | 0 | Indicator: form and sort code for printing transfer orders |
| DRUCK |  | LTAK_DRUCK |  | CHAR | 1 | 0 | Indicator: Transfer Order is Printed |
| TEILK |  | LSAM_TEILK |  | CHAR | 1 | 0 | Ind.: partial supply for documents in multiple processing |
| KR2SO |  | LTAK_KR2SO |  | CHAR | 1 | 0 | Indicator: Call up R/2 immediately (RM posting) |
| KR2KU |  | LTAK_KR2KU |  | CHAR | 1 | 0 | Indicator: R/2 control accumulated (RM posting) |
| KDISO |  | LTAK_KDISO |  | CHAR | 1 | 0 | Indicator: Pass on diff. to R/2 immediately (RM posting) |
| KZPLA |  | LVS_KZPLA |  | CHAR | 1 | 0 | Indicator: preplanned transfer order |
| PLDAT |  | LVS_PLDAT |  | DATS | 8 | 0 | Planned execution date for a transfer order |
| RSNUM |  | RSNUM |  | NUMC | 10 | 0 | Number of Reservation/Dependent Requirement |
| LZNUM |  | LVS_LZNUM |  | CHAR | 20 | 0 | Additional Reference Number for Transport |
| BDART |  | BDART |  | CHAR | 2 | 0 | Requirement type |
| PKNUM |  | PKNUM |  | CHAR | 7 | 0 | Control cycle number |
| PKPOS |  | PKPOS |  | NUMC | 3 | 0 | Kanban item number / control cycle item |
| KZLEI |  | LVS_KZLEI |  | CHAR | 1 | 0 | Indicator for performance data |
| KISTZ |  | LVS_KISTZ |  | CHAR | 1 | 0 | Indicator: Actual time required in TO |
| KISTP |  | LVS_KISTP |  | CHAR | 1 | 0 | Indicator: Input requirement for actual data |
| PERNR |  | LTAK_PERNR |  | NUMC | 8 | 0 | Personnel Number of User |
| SOLWM |  | LTAK_SOLWM |  | QUAN | 13 | 3 | Planned Transfer Order Processing Time From WM |
| SOLEX |  | LTAK_SOLEX |  | QUAN | 13 | 3 | Planned Transfer Order Processing Time from External System |
| ISTWM |  | LTAK_ISTWM |  | QUAN | 13 | 3 | Actual Time of the WM Transfer Order |
| ZEIEI |  | LVS_ZEIEI |  | UNIT | 3 | 0 | Time unit for performance data |
| HRSTS |  | LTAK_HRSTS |  | CHAR | 1 | 0 | Transfer Order Human Resources (HR) Status |
| STDAT |  | LTAK_STDAT |  | DATS | 8 | 0 | Start Date of the Transfer Order |
| ENDAT |  | LTAK_ENDAT |  | DATS | 8 | 0 | Transfer Order End Date |
| STUZT |  | LTAK_STUZT |  | TIMS | 6 | 0 | Start time of the transfer order |
| ENUZT |  | LTAK_ENUZT |  | TIMS | 6 | 0 | Transfer Order End Time |
| L2SKA |  | LTAK_L2SKA |  | CHAR | 1 | 0 | Transfer Order Type in 2-Step Picking |
| MINWM |  | LTAK_MINWM |  | CHAR | 1 | 0 | Transfer order transfers no real storage bin stock |
| LGTOR |  | LGTOR |  | CHAR | 3 | 0 | Door for Warehouse Number |
| LGBZO |  | LGBZO |  | CHAR | 10 | 0 | Staging Area for Warehouse Complex |
| KZVEP |  | LVS_KZVEP |  | CHAR | 1 | 0 | Indicator: Connection to packaging in WM |
| SWABW |  | LVS_SWABW |  | NUMC | 4 | 0 | Threshold value of planned/actual time deviation as percent |
| AUSFB |  | LVS_AUSFB | T339 | CHAR | 4 | 0 | TO processing comment (code) |
| SPEZI |  | LTAK_SPEZI |  | CHAR | 1 | 0 | Indicator special reference |
| VBTYP |  | VBTYP |  | CHAR | 1 | 0 | SD document category |
| QUEUE |  | LRF_QUEUE |  | CHAR | 10 | 0 | Queue |
| KGVNQ |  | LVS_KGVNQ |  | CHAR | 1 | 0 | Indicator: Separate confirmation possible |
| TAPRI |  | TAPRI |  | NUMC | 2 | 0 | Transfer order priority |
| KVQUI |  | LTAK_KVQUI |  | CHAR | 1 | 0 | Indicator: Material pick has been confirmed |
| HUCON |  | LTAK_HUCON |  | CHAR | 1 | 0 | Indicator, confirm HU |
| NOITM |  | LTAK_CNTPS |  | NUMC | 4 | 0 | Current number of items in TO |
| KZTRM |  | LTAK_KZTRM |  | CHAR | 1 | 0 | TRM Interface Active |
| LATER |  | LTAK_LATER |  | CHAR | 1 | 0 | Delayed Update of Outbound Delivery |
| PASSD |  | LTAK_PASSD |  | CHAR | 1 | 0 | Confirmation Data Transferred To Delivery |
| MULTL |  | LVS_MULTL |  | CHAR | 1 | 0 | Transfer Order for Multiple Deliveries |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| AUSFB | LTAK | MANDT | T339 | MANDT |
| AUSFB | LTAK | LGNUM | T339 | LGNUM |
| AUSFB | LTAK | AUSFB | T339 | AUSFB |
| BETYP | LTAK | BETYP | T308 | BETYP |
| BETYP | LTAK | MANDT | T308 | MANDT |
| BETYP | LTAK | LGNUM | T308 | LGNUM |
| BWART | LTAK | MANDT | T156 | MANDT |
| BWART | LTAK | BWART | T156 | BWART |
| BWLVS | LTAK | MANDT | T333 | MANDT |
| BWLVS | LTAK | LGNUM | T333 | LGNUM |
| BWLVS | LTAK | BWLVS | T333 | BWLVS |
| DRUKZ | LTAK | LGNUM | T329F | LGNUM |
| DRUKZ | LTAK | DRUKZ | T329F | DRUKZ |
| DRUKZ | LTAK | MANDT | T329F | MANDT |
| LGNUM | LTAK | MANDT | T300 | MANDT |
| LGNUM | LTAK | LGNUM | T300 | LGNUM |
| REFNR | LTAK | MANDT | T311 | MANDT |
| REFNR | LTAK | LGNUM | T311 | LGNUM |
| REFNR | LTAK | REFNR | T311 | REFNR |
| TRART | LTAK | MANDT | T333A | MANDT |
| TRART | LTAK | LGNUM | T333A | LGNUM |
| TRART | LTAK | TRART | T333A | TRART |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/ltak.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
