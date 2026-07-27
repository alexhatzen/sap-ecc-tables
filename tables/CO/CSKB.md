---
table_name: CSKB
module: CO
short_description: "Cost Elements (Data Dependent on Controlling Area)"
source_url: https://leanx.eu/en/sap/table/cskb.html
scraped_date: 2026-07-27
field_count: 19
key_field_count: 4
fk_relationship_count: 16
---

# CSKB — Cost Elements (Data Dependent on Controlling Area)

## Overview
CSKB (Cost Elements (Data Dependent on Controlling Area)) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link CSKB to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT |  | CLNT | 3 | 0 | Client |
| KOKRS | Y | KOKRS | TKA01 | CHAR | 4 | 0 | Controlling Area |
| KSTAR | Y | KSTAR | CSKA | CHAR | 10 | 0 | Cost Element |
| DATBI | Y | DATBI |  | DATS | 8 | 0 | Valid To Date |
| DATAB |  | DATAB |  | DATS | 8 | 0 | Valid-From Date |
| KATYP |  | KATYP |  | CHAR | 2 | 0 | Cost element category |
| ERSDA |  | ERFDT |  | DATS | 8 | 0 | Created on |
| USNAM |  | ERFNM |  | CHAR | 12 | 0 | Entered by |
| EIGEN |  | EIGEN |  | CHAR | 8 | 0 | Cost element attributes |
| PLAZU |  | PLAZU |  | CHAR | 1 | 0 | Indicator for planning access |
| PLAOR |  | PLAOR |  | CHAR | 1 | 0 | Indicator for the planning location |
| PLAUS |  | PLAUS |  | CHAR | 2 | 0 | Indicators for planning user |
| KOSTL |  | KOSTL | CSKS | CHAR | 10 | 0 | Cost Center |
| AUFNR |  | AUFNR | AUFK | CHAR | 12 | 0 | Order Number |
| MGEFL |  | MGEFL |  | CHAR | 1 | 0 | Indicator for Recording Consumption Quantities |
| MSEHI |  | MSEHI | T006 | UNIT | 3 | 0 | Unit of Measurement |
| DEAKT |  | CO_DEAKT |  | CHAR | 1 | 0 | Indicator: Cost element deactivated |
| LOEVM |  | CO_LOEFL |  | CHAR | 1 | 0 | Indicator: Cost element is flagged for deletion |
| RECID |  | JV_RECIND | T8JJ | CHAR | 2 | 0 | Recovery Indicator |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| AUFNR | CSKB | MANDT | AUFK | MANDT |
| AUFNR | CSKB | AUFNR | AUFK | AUFNR |
| KOKRS | CSKB | MANDT | TKA01 | MANDT |
| KOKRS | CSKB | KOKRS | TKA01 | KOKRS |
| KOSTL | CSKB | KOKRS | CSKS | KOKRS |
| KOSTL | CSKB | KOSTL | CSKS | KOSTL |
| KOSTL | CSKB | DATBI | CSKS | DATBI |
| KOSTL | CSKB | MANDT | CSKS | MANDT |
| KSTAR | CSKB | MANDT | CSKA | MANDT |
| KSTAR | TKA01 | KTOPL | CSKA | KTOPL |
| KSTAR | CSKB | KSTAR | CSKA | KSTAR |
| MSEHI | CSKB | MANDT | T006 | MANDT |
| MSEHI | CSKB | MSEHI | T006 | MSEHI |
| RECID | CSKB | MANDT | T8JJ | MANDT |
| RECID | T001 | BUKRS | T8JJ | BUKRS |
| RECID | CSKB | RECID | T8JJ | RECID |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/cskb.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
