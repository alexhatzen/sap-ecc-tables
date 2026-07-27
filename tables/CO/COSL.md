---
table_name: COSL
module: CO
short_description: "CO Object: Activity Type Totals"
source_url: https://leanx.eu/en/sap/table/cosl.html
scraped_date: 2026-07-27
field_count: 90
key_field_count: 8
fk_relationship_count: 10
---

# COSL — CO Object: Activity Type Totals

## Overview
COSL (CO Object: Activity Type Totals) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link COSL to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| LEDNR | Y | LEDNR |  | CHAR | 2 | 0 | Ledger for Controlling objects |
| OBJNR | Y | J_OBJNR | ONR00 | CHAR | 22 | 0 | Object number |
| GJAHR | Y | GJAHR |  | NUMC | 4 | 0 | Fiscal Year |
| WRTTP | Y | CO_WRTTP |  | CHAR | 2 | 0 | Value Type |
| VERSN | Y | VERSN | TKA09 | CHAR | 3 | 0 | Version |
| VRGNG | Y | CO_VORGANG |  | CHAR | 4 | 0 | CO Business Transaction |
| PERBL | Y | PERBL |  | NUMC | 3 | 0 | Period block |
| MEINH |  | CO_MEINH_L | T006 | UNIT | 3 | 0 | Activity unit |
| LST001 |  | LSTXX |  | QUAN | 15 | 3 | Activity Quantity |
| LST002 |  | LSTXX |  | QUAN | 15 | 3 | Activity Quantity |
| LST003 |  | LSTXX |  | QUAN | 15 | 3 | Activity Quantity |
| LST004 |  | LSTXX |  | QUAN | 15 | 3 | Activity Quantity |
| LST005 |  | LSTXX |  | QUAN | 15 | 3 | Activity Quantity |
| LST006 |  | LSTXX |  | QUAN | 15 | 3 | Activity Quantity |
| LST007 |  | LSTXX |  | QUAN | 15 | 3 | Activity Quantity |
| LST008 |  | LSTXX |  | QUAN | 15 | 3 | Activity Quantity |
| LST009 |  | LSTXX |  | QUAN | 15 | 3 | Activity Quantity |
| LST010 |  | LSTXX |  | QUAN | 15 | 3 | Activity Quantity |
| LST011 |  | LSTXX |  | QUAN | 15 | 3 | Activity Quantity |
| LST012 |  | LSTXX |  | QUAN | 15 | 3 | Activity Quantity |
| LST013 |  | LSTXX |  | QUAN | 15 | 3 | Activity Quantity |
| LST014 |  | LSTXX |  | QUAN | 15 | 3 | Activity Quantity |
| LST015 |  | LSTXX |  | QUAN | 15 | 3 | Activity Quantity |
| LST016 |  | LSTXX |  | QUAN | 15 | 3 | Activity Quantity |
| KAP001 |  | KAPXX |  | QUAN | 15 | 3 | Capacity |
| KAP002 |  | KAPXX |  | QUAN | 15 | 3 | Capacity |
| KAP003 |  | KAPXX |  | QUAN | 15 | 3 | Capacity |
| KAP004 |  | KAPXX |  | QUAN | 15 | 3 | Capacity |
| KAP005 |  | KAPXX |  | QUAN | 15 | 3 | Capacity |
| KAP006 |  | KAPXX |  | QUAN | 15 | 3 | Capacity |
| KAP007 |  | KAPXX |  | QUAN | 15 | 3 | Capacity |
| KAP008 |  | KAPXX |  | QUAN | 15 | 3 | Capacity |
| KAP009 |  | KAPXX |  | QUAN | 15 | 3 | Capacity |
| KAP010 |  | KAPXX |  | QUAN | 15 | 3 | Capacity |
| KAP011 |  | KAPXX |  | QUAN | 15 | 3 | Capacity |
| KAP012 |  | KAPXX |  | QUAN | 15 | 3 | Capacity |
| KAP013 |  | KAPXX |  | QUAN | 15 | 3 | Capacity |
| KAP014 |  | KAPXX |  | QUAN | 15 | 3 | Capacity |
| KAP015 |  | KAPXX |  | QUAN | 15 | 3 | Capacity |
| KAP016 |  | KAPXX |  | QUAN | 15 | 3 | Capacity |
| AUSEH |  | AUSEH | T006 | UNIT | 3 | 0 | Output Unit |
| AUS001 |  | AUSXX |  | QUAN | 15 | 3 | Output |
| AUS002 |  | AUSXX |  | QUAN | 15 | 3 | Output |
| AUS003 |  | AUSXX |  | QUAN | 15 | 3 | Output |
| AUS004 |  | AUSXX |  | QUAN | 15 | 3 | Output |
| AUS005 |  | AUSXX |  | QUAN | 15 | 3 | Output |
| AUS006 |  | AUSXX |  | QUAN | 15 | 3 | Output |
| AUS007 |  | AUSXX |  | QUAN | 15 | 3 | Output |
| AUS008 |  | AUSXX |  | QUAN | 15 | 3 | Output |
| AUS009 |  | AUSXX |  | QUAN | 15 | 3 | Output |
| AUS010 |  | AUSXX |  | QUAN | 15 | 3 | Output |
| AUS011 |  | AUSXX |  | QUAN | 15 | 3 | Output |
| AUS012 |  | AUSXX |  | QUAN | 15 | 3 | Output |
| AUS013 |  | AUSXX |  | QUAN | 15 | 3 | Output |
| AUS014 |  | AUSXX |  | QUAN | 15 | 3 | Output |
| AUS015 |  | AUSXX |  | QUAN | 15 | 3 | Output |
| AUS016 |  | AUSXX |  | QUAN | 15 | 3 | Output |
| DIS001 |  | DISXX |  | QUAN | 15 | 3 | Scheduled Activity |
| DIS002 |  | DISXX |  | QUAN | 15 | 3 | Scheduled Activity |
| DIS003 |  | DISXX |  | QUAN | 15 | 3 | Scheduled Activity |
| DIS004 |  | DISXX |  | QUAN | 15 | 3 | Scheduled Activity |
| DIS005 |  | DISXX |  | QUAN | 15 | 3 | Scheduled Activity |
| DIS006 |  | DISXX |  | QUAN | 15 | 3 | Scheduled Activity |
| DIS007 |  | DISXX |  | QUAN | 15 | 3 | Scheduled Activity |
| DIS008 |  | DISXX |  | QUAN | 15 | 3 | Scheduled Activity |
| DIS009 |  | DISXX |  | QUAN | 15 | 3 | Scheduled Activity |
| DIS010 |  | DISXX |  | QUAN | 15 | 3 | Scheduled Activity |
| DIS011 |  | DISXX |  | QUAN | 15 | 3 | Scheduled Activity |
| DIS012 |  | DISXX |  | QUAN | 15 | 3 | Scheduled Activity |
| DIS013 |  | DISXX |  | QUAN | 15 | 3 | Scheduled Activity |
| DIS014 |  | DISXX |  | QUAN | 15 | 3 | Scheduled Activity |
| DIS015 |  | DISXX |  | QUAN | 15 | 3 | Scheduled Activity |
| DIS016 |  | DISXX |  | QUAN | 15 | 3 | Scheduled Activity |
| AEQ001 |  | AEQXX |  | DEC | 3 | 0 | Equivalence Numbers |
| AEQ002 |  | AEQXX |  | DEC | 3 | 0 | Equivalence Numbers |
| AEQ003 |  | AEQXX |  | DEC | 3 | 0 | Equivalence Numbers |
| AEQ004 |  | AEQXX |  | DEC | 3 | 0 | Equivalence Numbers |
| AEQ005 |  | AEQXX |  | DEC | 3 | 0 | Equivalence Numbers |
| AEQ006 |  | AEQXX |  | DEC | 3 | 0 | Equivalence Numbers |
| AEQ007 |  | AEQXX |  | DEC | 3 | 0 | Equivalence Numbers |
| AEQ008 |  | AEQXX |  | DEC | 3 | 0 | Equivalence Numbers |
| AEQ009 |  | AEQXX |  | DEC | 3 | 0 | Equivalence Numbers |
| AEQ010 |  | AEQXX |  | DEC | 3 | 0 | Equivalence Numbers |
| AEQ011 |  | AEQXX |  | DEC | 3 | 0 | Equivalence Numbers |
| AEQ012 |  | AEQXX |  | DEC | 3 | 0 | Equivalence Numbers |
| AEQ013 |  | AEQXX |  | DEC | 3 | 0 | Equivalence Numbers |
| AEQ014 |  | AEQXX |  | DEC | 3 | 0 | Equivalence Numbers |
| AEQ015 |  | AEQXX |  | DEC | 3 | 0 | Equivalence Numbers |
| AEQ016 |  | AEQXX |  | DEC | 3 | 0 | Equivalence Numbers |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| AUSEH | COSL | MANDT | T006 | MANDT |
| AUSEH | COSL | AUSEH | T006 | MSEHI |
| MANDT | COSL | MANDT | T000 | MANDT |
| MEINH | COSL | MEINH | T006 | MSEHI |
| MEINH | COSL | MANDT | T006 | MANDT |
| OBJNR | COSL | MANDT | ONR00 | MANDT |
| OBJNR | COSL | OBJNR | ONR00 | OBJNR |
| VERSN | COSL | MANDT | TKA09 | MANDT |
| VERSN | TKA01 | KOKRS | TKA09 | KOKRS |
| VERSN | COSL | VERSN | TKA09 | VERSN |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/cosl.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
