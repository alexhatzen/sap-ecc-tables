---
table_name: LEIN
module: WM
short_description: "Storage unit header records"
source_url: https://leanx.eu/en/sap/table/lein.html
scraped_date: 2026-07-27
field_count: 32
key_field_count: 2
fk_relationship_count: 20
---

# LEIN — Storage unit header records

## Overview
LEIN (Storage unit header records) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link LEIN to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| LENUM | Y | LENUM |  | CHAR | 20 | 0 | Storage Unit Number |
| LGNUM |  | LGNUM | T300 | CHAR | 3 | 0 | Warehouse Number / Warehouse Complex |
| LETYP |  | LVS_LETYP | T307 | CHAR | 3 | 0 | Storage Unit Type |
| LGTYP |  | LGTYP | T301 | CHAR | 3 | 0 | Storage Type |
| LGPLA |  | LGPLA |  | CHAR | 10 | 0 | Storage Bin |
| SKZUA |  | LEIN_SKZUA |  | CHAR | 1 | 0 | Blocking Indicator: For Stock Removals (User) |
| SKZUE |  | LEIN_SKZUE |  | CHAR | 1 | 0 | Blocking indicator: for putaways (user) |
| SPGRU |  | LVS_SPGRU | T330 | CHAR | 1 | 0 | Blocking reason |
| STATU |  | LEIN_STATU |  | CHAR | 1 | 0 | Status of Storage Unit |
| ANZQU |  | LEIN_ANZQU |  | DEC | 7 | 0 | Number of quants on storage unit |
| BDATU |  | LEIN_BDATU |  | DATS | 8 | 0 | Date of last movement |
| BZEIT |  | LEIN_BZEIT |  | TIMS | 6 | 0 | Time of last movement |
| BTANR |  | LEIN_BTANR |  | NUMC | 10 | 0 | Transfer order number of last stock transfer |
| BTAPS |  | LEIN_BTAPS |  | NUMC | 4 | 0 | Item in transfer order of last stock transfer |
| MGEWI |  | LEIN_MGEWI |  | DEC | 11 | 3 | Weight of materials on storage unit |
| GEWEI |  | GEWEI | T006 | UNIT | 3 | 0 | Weight Unit |
| PLPOS |  | LVS_PLPOS |  | CHAR | 2 | 0 | Position in storage bin |
| AOFTA |  | LEIN_AOFTA |  | DEC | 5 | 0 | Number of open transfer order items on storage unit |
| REFNR |  | LVS_REFNR | T311 | CHAR | 10 | 0 | Group |
| UVTYP |  | LEIN_UVTYP | T301 | CHAR | 3 | 0 | Stor.type to which rem.goods are posted after compl.st.rem. |
| UVPLA |  | LEIN_UVPLA |  | CHAR | 10 | 0 | Stor.bin to which rem.goods are posted after compl.stck rem. |
| KKAPV |  | LVS_KKAPV |  | DEC | 11 | 3 | Capacity usage of storage unit type |
| OKAPV |  | LEIN_OKAPV |  | DEC | 11 | 3 | Old capacity usage of storage unit |
| NPLEI |  | LVS_NPLEI |  | CHAR | 1 | 0 | Dest.stor.bin changeable during confirmation |
| UVPOS |  | LEIN_UVPOS |  | CHAR | 2 | 0 | Position in transfer bin |
| UVQNR |  | LVS_LQNUM |  | NUMC | 10 | 0 | Quant |
| WETYP |  | LEIN_WETYP |  | CHAR | 3 | 0 | Storage type where GR posting takes place |
| WEPLA |  | LEIN_WEPLA |  | CHAR | 10 | 0 | Storage bin where GR posting takes place |
| WESTA |  | LEIN_WESTA |  | CHAR | 1 | 0 | Goods Movement Status for Storage Bin |
| WEAQU |  | LEIN_WEAQU |  | DEC | 7 | 0 | Number of quants with missing GR posting |
| VBELN |  | VBELN_VL |  | CHAR | 10 | 0 | Delivery |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| GEWEI | LEIN | MANDT | T006 | MANDT |
| GEWEI | LEIN | GEWEI | T006 | MSEHI |
| LETYP | LEIN | MANDT | T307 | MANDT |
| LETYP | LEIN | LGNUM | T307 | LGNUM |
| LETYP | LEIN | LETYP | T307 | LETYP |
| LGNUM | LEIN | MANDT | T300 | MANDT |
| LGNUM | LEIN | LGNUM | T300 | LGNUM |
| LGTYP | LEIN | LGNUM | T301 | LGNUM |
| LGTYP | LEIN | LGTYP | T301 | LGTYP |
| LGTYP | LEIN | MANDT | T301 | MANDT |
| MANDT | LEIN | MANDT | T000 | MANDT |
| REFNR | LEIN | REFNR | T311 | REFNR |
| REFNR | LEIN | MANDT | T311 | MANDT |
| REFNR | LEIN | LGNUM | T311 | LGNUM |
| SPGRU | LEIN | MANDT | T330 | MANDT |
| SPGRU | LEIN | LGNUM | T330 | LGNUM |
| SPGRU | LEIN | SPGRU | T330 | SPGRU |
| UVTYP | LEIN | MANDT | T301 | MANDT |
| UVTYP | LEIN | LGNUM | T301 | LGNUM |
| UVTYP | LEIN | UVTYP | T301 | LGTYP |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/lein.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
