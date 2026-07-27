---
table_name: EKAB
module: MM
short_description: "Release Documentation"
source_url: https://leanx.eu/en/sap/table/ekab.html
scraped_date: 2026-07-27
field_count: 20
key_field_count: 5
fk_relationship_count: 21
---

# EKAB — Release Documentation

## Overview
EKAB (Release Documentation) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link EKAB to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| KONNR | Y | KONNR | EKKO | CHAR | 10 | 0 | Number of Principal Purchase Agreement |
| KTPNR | Y | KTPNR | EKPO | NUMC | 5 | 0 | Item Number of Principal Purchase Agreement |
| EBELN | Y | EBELN | EKKO | CHAR | 10 | 0 | Purchasing Document Number |
| EBELP | Y | EBELP | EKPO | NUMC | 5 | 0 | Item Number of Purchasing Document |
| BEDAT |  | BEDAT |  | DATS | 8 | 0 | Purchase Order Date |
| MENGE |  | BSTMG |  | QUAN | 13 | 3 | Purchase Order Quantity |
| MEINS |  | BSTME | T006 | UNIT | 3 | 0 | Purchase Order Unit of Measure |
| NETWR |  | BWERT |  | CURR | 13 | 2 | Net Order Value in PO Currency |
| WAERS |  | WAERS | TCURC | CUKY | 5 | 0 | Currency Key |
| WKURS |  | WKURS |  | DEC | 9 | 5 | Exchange Rate |
| LOEKZ |  | ELOEK |  | CHAR | 1 | 0 | Deletion Indicator in Purchasing Document |
| EBELD |  | EBELD |  | CHAR | 10 | 0 | PO number in local system |
| LOGSY |  | LOGSYSTEM |  | CHAR | 10 | 0 | Logical System |
| BUKRS |  | BUKRS | T001 | CHAR | 4 | 0 | Company Code |
| WERKS |  | EWERK | T001W | CHAR | 4 | 0 | Plant |
| EKORG |  | EKORG | T024E | CHAR | 4 | 0 | Purchasing Organization |
| AEDAT |  | AEDAT |  | DATS | 8 | 0 | Changed On |
| BSTYP |  | BSTYP |  | CHAR | 1 | 0 | Purchasing Document Category |
| MEMORYTYPE |  | MEMORYTYPE |  | CHAR | 1 | 0 | Category of Incompleteness |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| BUKRS | EKAB | MANDT | T001 | MANDT |
| BUKRS | EKAB | BUKRS | T001 | BUKRS |
| EBELN | EKAB | MANDT | EKKO | MANDT |
| EBELN | EKAB | EBELN | EKKO | EBELN |
| EBELP | EKAB | EBELP | EKPO | EBELP |
| EBELP | EKAB | MANDT | EKPO | MANDT |
| EBELP | EKAB | EBELN | EKPO | EBELN |
| EKORG | EKAB | MANDT | T024E | MANDT |
| EKORG | EKAB | EKORG | T024E | EKORG |
| KONNR | EKAB | MANDT | EKKO | MANDT |
| KONNR | EKAB | KONNR | EKKO | EBELN |
| KTPNR | EKAB | MANDT | EKPO | MANDT |
| KTPNR | EKAB | KONNR | EKPO | EBELN |
| KTPNR | EKAB | KTPNR | EKPO | EBELP |
| MANDT | EKAB | MANDT | T000 | MANDT |
| MEINS | EKAB | MEINS | T006 | MSEHI |
| MEINS | EKAB | MANDT | T006 | MANDT |
| WAERS | EKAB | MANDT | TCURC | MANDT |
| WAERS | EKAB | WAERS | TCURC | WAERS |
| WERKS | EKAB | MANDT | T001W | MANDT |
| WERKS | EKAB | WERKS | T001W | WERKS |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/ekab.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
