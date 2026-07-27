---
table_name: EORD
module: MM
short_description: "Purchasing Source List"
source_url: https://leanx.eu/en/sap/table/eord.html
scraped_date: 2026-07-27
field_count: 26
key_field_count: 4
fk_relationship_count: 19
---

# EORD — Purchasing Source List

## Overview
EORD (Purchasing Source List) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link EORD to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| MATNR | Y | MATNR | MARA | CHAR | 18 | 0 | Material Number |
| WERKS | Y | EWERK | T001W | CHAR | 4 | 0 | Plant |
| ZEORD | Y | DZEORD |  | NUMC | 5 | 0 | Number of Source List Record |
| ERDAT |  | ERDAT |  | DATS | 8 | 0 | Date on Which Record Was Created |
| ERNAM |  | ERNAM |  | CHAR | 12 | 0 | Name of Person who Created the Object |
| VDATU |  | ORDAB |  | DATS | 8 | 0 | Source List Record Valid From |
| BDATU |  | ORDBI |  | DATS | 8 | 0 | Source List Record Valid To |
| LIFNR |  | ELIFN | LFA1 | CHAR | 10 | 0 | Vendor Account Number |
| FLIFN |  | FLIFN |  | CHAR | 1 | 0 | Indicator: Fixed vendor |
| EBELN |  | EVRTN | EKKO | CHAR | 10 | 0 | Agreement Number |
| EBELP |  | EVRTP | EKPO | NUMC | 5 | 0 | Agreement Item |
| FEBEL |  | FEBEL |  | CHAR | 1 | 0 | Fixed Outline Purchase Agreement Item |
| RESWK |  | BEWRK |  | CHAR | 4 | 0 | Plant from Which Material is Procured |
| FRESW |  | FRESW |  | CHAR | 1 | 0 | Fixed issuing plant in case of stock transport order |
| EMATN |  | EMATN | MARA | CHAR | 18 | 0 | Material Number Corresponding to Manufacturer Part Number |
| NOTKZ |  | ORDSP |  | CHAR | 1 | 0 | Blocked Source of Supply |
| EKORG |  | EKORG | T024E | CHAR | 4 | 0 | Purchasing Organization |
| VRTYP |  | BSTYP |  | CHAR | 1 | 0 | Purchasing Document Category |
| EORTP |  | EORTP |  | CHAR | 1 | 0 | Category of Source List Record |
| AUTET |  | AUTET |  | CHAR | 1 | 0 | Source List Usage in Materials Planning |
| MEINS |  | BSTME | T006 | UNIT | 3 | 0 | Purchase Order Unit of Measure |
| LOGSY |  | LOGSYSTEM | TBDLS | CHAR | 10 | 0 | Logical System |
| SOBKZ |  | SOBKZ |  | CHAR | 1 | 0 | Special Stock Indicator |
| SRM_CONTRACT_ID |  | SRM_CONTRACT_ID |  | CHAR | 10 | 0 | Central Contract |
| SRM_CONTRACT_ITM |  | SRM_CONTRACT_ITEM |  | NUMC | 10 | 0 | Central Contract Item Number |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| EBELN | EORD | MANDT | EKKO | MANDT |
| EBELN | EORD | EBELN | EKKO | EBELN |
| EBELP | EORD | MANDT | EKPO | MANDT |
| EBELP | EORD | EBELN | EKPO | EBELN |
| EBELP | EORD | EBELP | EKPO | EBELP |
| EKORG | EORD | MANDT | T024E | MANDT |
| EKORG | EORD | EKORG | T024E | EKORG |
| EMATN | EORD | MANDT | MARA | MANDT |
| EMATN | EORD | EMATN | MARA | MATNR |
| LIFNR | EORD | LIFNR | LFA1 | LIFNR |
| LIFNR | EORD | MANDT | LFA1 | MANDT |
| LOGSY | EORD | LOGSY | TBDLS | LOGSYS |
| MANDT | EORD | MANDT | T000 | MANDT |
| MATNR | EORD | MANDT | MARA | MANDT |
| MATNR | EORD | MATNR | MARA | MATNR |
| MEINS | EORD | MANDT | T006 | MANDT |
| MEINS | EORD | MEINS | T006 | MSEHI |
| WERKS | EORD | MANDT | T001W | MANDT |
| WERKS | EORD | WERKS | T001W | WERKS |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/eord.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
