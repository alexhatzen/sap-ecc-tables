---
table_name: EKPV
module: MM
short_description: "Shipping Data For Stock Transfer of Purchasing Document Item"
source_url: https://leanx.eu/en/sap/table/ekpv.html
scraped_date: 2026-07-27
field_count: 28
key_field_count: 3
fk_relationship_count: 31
---

# EKPV — Shipping Data For Stock Transfer of Purchasing Document Item

## Overview
EKPV (Shipping Data For Stock Transfer of Purchasing Document Item) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link EKPV to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| EBELN | Y | EBELN | EKKO | CHAR | 10 | 0 | Purchasing Document Number |
| EBELP | Y | EBELP | EKPO | NUMC | 5 | 0 | Item Number of Purchasing Document |
| VSTEL |  | VSTEL | TVST | CHAR | 4 | 0 | Shipping Point/Receiving Point |
| LPRIO |  | LPRIO | TPRIO | NUMC | 2 | 0 | Delivery Priority |
| ROUTE |  | ROUTE | TVRO | CHAR | 6 | 0 | Route |
| KUNNR |  | KUNNR | KNA1 | CHAR | 10 | 0 | Customer Number |
| KUNAG |  | KUNAG | KNA1 | CHAR | 10 | 0 | Sold-to party |
| SPDNR |  | SPDNR | LFA1 | CHAR | 10 | 0 | Forwarding agent |
| VKORG |  | VKORG | TVKO | CHAR | 4 | 0 | Sales Organization |
| VTWEG |  | VTWEG | TVTW | CHAR | 2 | 0 | Distribution Channel |
| SPART |  | SPART | TSPA | CHAR | 2 | 0 | Division |
| LEDAT |  | LEDAT |  | DATS | 8 | 0 | Delivery Creation Date |
| PLIFZ |  | PLIFZ |  | DEC | 3 | 0 | Planned Delivery Time in Days |
| SPRAS |  | SPRAS | T002 | LANG | 1 | 0 | Language Key |
| VSBED |  | VSBED | TVSB | CHAR | 2 | 0 | Shipping Conditions |
| LADGR |  | LADGR | TLGR | CHAR | 4 | 0 | Loading Group |
| TRAGR |  | TRAGR | TTGR | CHAR | 4 | 0 | Transportation Group |
| ABLAD |  | ABLAD |  | CHAR | 25 | 0 | Unloading Point |
| KZAZU |  | KZAZU_D |  | CHAR | 1 | 0 | Order Combination Indicator |
| TZONIS |  | TSEGZONISS |  | CHAR | 6 | 0 | Time zone of delivering location |
| SPE_AUTH_NUMBER |  | /SPE/RET_RMA |  | CHAR | 20 | 0 | Return Material Authorization Number |
| SPE_SRC_DLV_NO |  | /SPE/RET_SRC_DLV_NO |  | CHAR | 10 | 0 | Source delivery number |
| SPE_SRC_EXIDV |  | /SPE/RET_SRC_EXIDV |  | CHAR | 20 | 0 | Source/Target handling unit (external ID) |
| SPE_INSPOUT_GUID |  | /SPE/INSP_OUT_GUID_16 |  | RAW | 16 | 0 | Inspections: Inspection outcome GUID set by EWM |
| SPE_FOLLOW_UP |  | /SPE/RET_FOLLOW_UP |  | CHAR | 4 | 0 | Default Follow-Up Activity Code |
| SPE_EXT_ID |  | /SPE/VBELN_EXT |  | CHAR | 10 | 0 | External Delivery Number |
| SPE_EXT_ID_ITEM |  | /SPE/VBELN_EXT_ITEM |  | NUMC | 6 | 0 | External Delivery Item Number |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| EBELN | EKPV | MANDT | EKKO | MANDT |
| EBELN | EKPV | EBELN | EKKO | EBELN |
| EBELP | EKPV | MANDT | EKPO | MANDT |
| EBELP | EKPV | EBELN | EKPO | EBELN |
| EBELP | EKPV | EBELP | EKPO | EBELP |
| KUNAG | EKPV | KUNAG | KNA1 | KUNNR |
| KUNAG | EKPV | MANDT | KNA1 | MANDT |
| KUNNR | EKPV | MANDT | KNA1 | MANDT |
| KUNNR | EKPV | KUNNR | KNA1 | KUNNR |
| LADGR | EKPV | MANDT | TLGR | MANDT |
| LADGR | EKPV | LADGR | TLGR | LADGR |
| LPRIO | EKPV | LPRIO | TPRIO | LPRIO |
| LPRIO | EKPV | MANDT | TPRIO | MANDT |
| MANDT | EKPV | MANDT | T000 | MANDT |
| ROUTE | EKPV | MANDT | TVRO | MANDT |
| ROUTE | EKPV | ROUTE | TVRO | ROUTE |
| SPART | EKPV | MANDT | TSPA | MANDT |
| SPART | EKPV | SPART | TSPA | SPART |
| SPDNR | EKPV | MANDT | LFA1 | MANDT |
| SPDNR | EKPV | SPDNR | LFA1 | LIFNR |
| SPRAS | EKPV | SPRAS | T002 | SPRAS |
| TRAGR | EKPV | MANDT | TTGR | MANDT |
| TRAGR | EKPV | TRAGR | TTGR | TRAGR |
| VKORG | EKPV | VKORG | TVKO | VKORG |
| VKORG | EKPV | MANDT | TVKO | MANDT |
| VSBED | EKPV | MANDT | TVSB | MANDT |
| VSBED | EKPV | VSBED | TVSB | VSBED |
| VSTEL | EKPV | MANDT | TVST | MANDT |
| VSTEL | EKPV | VSTEL | TVST | VSTEL |
| VTWEG | EKPV | MANDT | TVTW | MANDT |
| VTWEG | EKPV | VTWEG | TVTW | VTWEG |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/ekpv.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
