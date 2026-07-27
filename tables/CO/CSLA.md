---
table_name: CSLA
module: CO
short_description: "Activity master"
source_url: https://leanx.eu/en/sap/table/csla.html
scraped_date: 2026-07-27
field_count: 24
key_field_count: 4
fk_relationship_count: 10
---

# CSLA — Activity master

## Overview
CSLA (Activity master) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link CSLA to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT |  | CLNT | 3 | 0 | Client |
| KOKRS | Y | KOKRS | TKA01 | CHAR | 4 | 0 | Controlling Area |
| LSTAR | Y | LSTAR |  | CHAR | 6 | 0 | Activity Type |
| DATBI | Y | DATBI |  | DATS | 8 | 0 | Valid To Date |
| DATAB |  | DATAB |  | DATS | 8 | 0 | Valid-From Date |
| LEINH |  | LEINH | T006 | UNIT | 3 | 0 | Activity Unit |
| LATYP |  | LATYP |  | CHAR | 1 | 0 | Activity Type Category |
| LATYPI |  | LATYPI |  | CHAR | 1 | 0 | Variant Activity Type Category for Actual Postings |
| ERSDA |  | ERFDT |  | DATS | 8 | 0 | Created on |
| USNAM |  | ERFNM |  | CHAR | 12 | 0 | Entered by |
| KSTTY |  | KSTTY |  | CHAR | 8 | 0 | Valid Cost Center Categories |
| AUSEH |  | AUSEH | T006 | UNIT | 3 | 0 | Output Unit |
| AUSFK |  | AUSFK |  | DEC | 5 | 2 | Output factor |
| VKSTA |  | VKSTA |  | CHAR | 10 | 0 | Allocation Cost Element |
| LARK1 |  | LARK1 |  | CHAR | 1 | 0 | Indicator for component relevancy CO |
| LARK2 |  | LARK2 |  | CHAR | 1 | 0 | Indicator: Component Relevance, HR |
| SPRKZ |  | SPRKZ |  | CHAR | 1 | 0 | Lock Indicator |
| HRKFT |  | HRKFT |  | CHAR | 4 | 0 | Origin Group as Subdivision of Cost Element |
| FIXVO |  | CO_FIXVO |  | CHAR | 1 | 0 | Predistribution of fixed costs for acty type/bus. process |
| TARKZ |  | TARKZ | TKA10 | CHAR | 3 | 0 | Price Indicator: Calculate Allocation Price |
| YRATE |  | CO_YRATE |  | CHAR | 1 | 0 | Price Calculation with Period-Based Average Prices |
| TARKZ_I |  | CO_TARKZ_I | TKA10 | CHAR | 3 | 0 | Indicator: Actual Allocation Price |
| MANIST |  | CO_MANIST |  | CHAR | 1 | 0 | Indicator: Confirm quantity manually in actual |
| MANPLAN |  | CO_MANPLAN |  | CHAR | 1 | 0 | Indicator: Plan quantity manually set. |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| AUSEH | CSLA | MANDT | T006 | MANDT |
| AUSEH | CSLA | AUSEH | T006 | MSEHI |
| KOKRS | CSLA | MANDT | TKA01 | MANDT |
| KOKRS | CSLA | KOKRS | TKA01 | KOKRS |
| LEINH | CSLA | MANDT | T006 | MANDT |
| LEINH | CSLA | LEINH | T006 | MSEHI |
| TARKZ | CSLA | MANDT | TKA10 | MANDT |
| TARKZ | CSLA | TARKZ | TKA10 | TARKZ |
| TARKZ_I | CSLA | MANDT | TKA10 | MANDT |
| TARKZ_I | CSLA | TARKZ_I | TKA10 | TARKZ |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/csla.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
