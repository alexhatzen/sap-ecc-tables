---
table_name: MLGN
module: MM
short_description: "Material Data for Each Warehouse Number"
source_url: https://leanx.eu/en/sap/table/mlgn.html
scraped_date: 2026-07-27
field_count: 26
key_field_count: 3
fk_relationship_count: 42
---

# MLGN — Material Data for Each Warehouse Number

## Overview
MLGN (Material Data for Each Warehouse Number) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link MLGN to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| MATNR | Y | MATNR | MARA | CHAR | 18 | 0 | Material Number |
| LGNUM | Y | LGNUM | T300 | CHAR | 3 | 0 | Warehouse Number / Warehouse Complex |
| LVORM |  | LVOLN |  | CHAR | 1 | 0 | Deletion flag for all material data of a warehouse number |
| LGBKZ |  | LVS_LGBKZ | T304 | CHAR | 3 | 0 | Storage Section Indicators |
| LTKZE |  | MLGN_LTKZE | T305 | CHAR | 3 | 0 | Storage type indicator for stock placement |
| LTKZA |  | MLGN_LTKZA | T305 | CHAR | 3 | 0 | Storage type indicator for stock removal |
| LHMG1 |  | LVS_LHMNG1 |  | QUAN | 13 | 3 | Loading equipment quantity 1 |
| LHMG2 |  | LVS_LHMNG2 |  | QUAN | 13 | 3 | Loading equipment quantity 2 |
| LHMG3 |  | LVS_LHMNG3 |  | QUAN | 13 | 3 | Loading equipment quantity 3 |
| LHME1 |  | LHMEH1 | T006 | UNIT | 3 | 0 | Unit of measure for loading equipment quantity 1 |
| LHME2 |  | LHMEH2 | T006 | UNIT | 3 | 0 | Unit of measure for loading equipment quantity 2 |
| LHME3 |  | LHMEH3 | T006 | UNIT | 3 | 0 | Unit of measure for loading equipment quantity 3 |
| LETY1 |  | LVS_LETYP1 | T307 | CHAR | 3 | 0 | 1st storage unit type |
| LETY2 |  | LVS_LETYP2 | T307 | CHAR | 3 | 0 | 2nd storage unit type |
| LETY3 |  | LVS_LETYP3 | T307 | CHAR | 3 | 0 | 3rd storage unit type |
| LVSME |  | LVS_LVSME | T006 | UNIT | 3 | 0 | Warehouse Management Unit of Measure |
| KZZUL |  | MLGN_KZZUL |  | CHAR | 1 | 0 | Indicator: Allow addition to existing stock |
| BLOCK |  | LVS_BLOCK2 | T338 | CHAR | 2 | 0 | Bulk storage indicator |
| KZMBF |  | KZMBF |  | CHAR | 1 | 0 | Indicator: Message to inventory management |
| BSSKZ |  | LVS_BSSKZ | T306 | CHAR | 1 | 0 | Special movement indicator for warehouse management |
| MKAPV |  | MLGN_MKAPV |  | DEC | 11 | 3 | Capacity usage |
| BEZME |  | MLGN_BEZME | T006 | UNIT | 3 | 0 | Unit of measure for capacity consumption |
| PLKPT |  | MLGN_PLKPT | T301 | CHAR | 3 | 0 | Picking storage type for rough-cut and detailed planning |
| VOMEM |  | MLGN_VOMEM |  | CHAR | 1 | 0 | Default for unit of measure from material master record |
| L2SKR |  | MLGN_L2SKR |  | CHAR | 1 | 0 | Material relevance for 2-step picking |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| BEZME | SY | MANDT | T006 | MANDT |
| BEZME | MLGN | BEZME | T006 | MSEHI |
| BLOCK | MLGN | MANDT | T338 | MANDT |
| BLOCK | MLGN | LGNUM | T338 | LGNUM |
| BLOCK | MLGN | BLOCK | T338 | BLOCK |
| BSSKZ | MLGN | MANDT | T306 | MANDT |
| BSSKZ | MLGN | LGNUM | T306 | LGNUM |
| BSSKZ | MLGN | BSSKZ | T306 | BSSKZ |
| LETY1 | MLGN | LETY1 | T307 | LETYP |
| LETY1 | MLGN | MANDT | T307 | MANDT |
| LETY1 | MLGN | LGNUM | T307 | LGNUM |
| LETY2 | MLGN | MANDT | T307 | MANDT |
| LETY2 | MLGN | LGNUM | T307 | LGNUM |
| LETY2 | MLGN | LETY2 | T307 | LETYP |
| LETY3 | MLGN | LETY3 | T307 | LETYP |
| LETY3 | MLGN | MANDT | T307 | MANDT |
| LETY3 | MLGN | LGNUM | T307 | LGNUM |
| LGBKZ | MLGN | MANDT | T304 | MANDT |
| LGBKZ | MLGN | LGNUM | T304 | LGNUM |
| LGBKZ | MLGN | LGBKZ | T304 | LGBKZ |
| LGNUM | MLGN | MANDT | T300 | MANDT |
| LGNUM | MLGN | LGNUM | T300 | LGNUM |
| LHME1 | MLGN | LHME1 | T006 | MSEHI |
| LHME1 | MLGN | MANDT | T006 | MANDT |
| LHME2 | MLGN | MANDT | T006 | MANDT |
| LHME2 | MLGN | LHME2 | T006 | MSEHI |
| LHME3 | MLGN | MANDT | T006 | MANDT |
| LHME3 | MLGN | LHME3 | T006 | MSEHI |
| LTKZA | MLGN | LGNUM | T305 | LGNUM |
| LTKZA | MLGN | LTKZA | T305 | LGTKZ |
| LTKZA | MLGN | MANDT | T305 | MANDT |
| LTKZE | MLGN | MANDT | T305 | MANDT |
| LTKZE | MLGN | LGNUM | T305 | LGNUM |
| LTKZE | MLGN | LTKZE | T305 | LGTKZ |
| LVSME | MLGN | MANDT | T006 | MANDT |
| LVSME | MLGN | LVSME | T006 | MSEHI |
| MANDT | MLGN | MANDT | T000 | MANDT |
| MATNR | MLGN | MANDT | MARA | MANDT |
| MATNR | MLGN | MATNR | MARA | MATNR |
| PLKPT | MLGN | LGNUM | T301 | LGNUM |
| PLKPT | MLGN | PLKPT | T301 | LGTYP |
| PLKPT | SYST | MANDT | T301 | MANDT |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/mlgn.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
