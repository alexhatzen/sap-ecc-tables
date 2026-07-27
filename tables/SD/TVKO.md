---
table_name: TVKO
module: SD
short_description: "Organizational Unit: Sales Organizations"
source_url: https://leanx.eu/en/sap/table/tvko.html
scraped_date: 2026-07-27
field_count: 28
key_field_count: 2
fk_relationship_count: 28
---

# TVKO — Organizational Unit: Sales Organizations

## Overview
TVKO (Organizational Unit: Sales Organizations) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link TVKO to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT |  | CLNT | 3 | 0 | Client |
| VKORG | Y | VKORG |  | CHAR | 4 | 0 | Sales Organization |
| WAERS |  | WAERS_V | TCURC | CUKY | 5 | 0 | Statistics currency |
| BUKRS |  | VKBUK | T001 | CHAR | 4 | 0 | Company code of the sales organization |
| ADRNR |  | ADRNR |  | CHAR | 10 | 0 | Address |
| TXNAM_ADR |  | TXNAM_ADR |  | CHAR | 16 | 0 | Text name for form text module short address |
| TXNAM_KOP |  | TXNAM_KOP |  | CHAR | 16 | 0 | Text name for form text module letter header |
| TXNAM_FUS |  | TXNAM_FUS |  | CHAR | 16 | 0 | Text name for formula text module footer lines |
| TXNAM_GRU |  | TXNAM_GRU |  | CHAR | 16 | 0 | Text name for form text module: Greeting |
| VKOAU |  | VKOAU | TVKO | CHAR | 4 | 0 | Reference sales org.for sales doc.types (by sales area) |
| KUNNR |  | KUNIV | KNA1 | CHAR | 10 | 0 | Customer number for intercompany billing |
| BOAVO |  | BOAVO |  | CHAR | 1 | 0 | Rebate processing active in the sales organization |
| VKOKL |  | VKOKL | TFACD | CHAR | 2 | 0 | Sales organization calendar |
| EKORG |  | EKORG | T024E | CHAR | 4 | 0 | Purchasing Organization |
| EKGRP |  | EKGRP | T024 | CHAR | 3 | 0 | Purchasing Group |
| LIFNR |  | LIFNR | LFA1 | CHAR | 10 | 0 | Account Number of Vendor or Creditor |
| WERKS |  | WERKS_D | T001W | CHAR | 4 | 0 | Plant |
| BSART |  | BSART | T161 | CHAR | 4 | 0 | Order Type (Purchasing) |
| BSTYP |  | BSTYP |  | CHAR | 1 | 0 | Purchasing Document Category |
| BWART |  | BWARTWE | T156 | CHAR | 3 | 0 | Movement Type (Inventory Management) |
| LGORT |  | LGORT_D | T001L | CHAR | 4 | 0 | Storage Location |
| TXNAM_SDB |  | TXNAM_SDB |  | CHAR | 16 | 0 | Text names for layout-set module SDS sender |
| MWSKZ |  | J_1AMWSKZ | T007A | CHAR | 2 | 0 | Tax code for SD documents |
| XSTCEG |  | XSTCEG |  | CHAR | 1 | 0 | Determining the VAT registration number |
| J_1ANUTIME |  | J_1ANUTIME |  | CHAR | 1 | 0 | Time of numbering for deliveries |
| MAXBI |  | MAXBI |  | NUMC | 3 | 0 | Maximum Number of Items in Billing Document |
| PLAUFZ |  | /SAPHT/SW_PLAUFZ |  | NUMC | 3 | 0 | Price protection period |
| PLAUEZ |  | /SAPHT/SW_PLAUEZ |  | CHAR | 1 | 0 | Unit for price protection |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| BSART | TVKO | BSART | T161 | BSART |
| BSART | TVKO | MANDT | T161 | MANDT |
| BSART | TVKO | BSTYP | T161 | BSTYP |
| BUKRS | TVKO | MANDT | T001 | MANDT |
| BUKRS | TVKO | BUKRS | T001 | BUKRS |
| BWART | TVKO | MANDT | T156 | MANDT |
| BWART | TVKO | BWART | T156 | BWART |
| EKGRP | TVKO | MANDT | T024 | MANDT |
| EKGRP | TVKO | EKGRP | T024 | EKGRP |
| EKORG | TVKO | MANDT | T024E | MANDT |
| EKORG | TVKO | EKORG | T024E | EKORG |
| KUNNR | TVKO | MANDT | KNA1 | MANDT |
| KUNNR | TVKO | KUNNR | KNA1 | KUNNR |
| LGORT | TVKO | MANDT | T001L | MANDT |
| LGORT | TVKO | WERKS | T001L | WERKS |
| LGORT | TVKO | LGORT | T001L | LGORT |
| LIFNR | TVKO | MANDT | LFA1 | MANDT |
| LIFNR | TVKO | LIFNR | LFA1 | LIFNR |
| MWSKZ | TVKO | MANDT | T007A | MANDT |
| MWSKZ | * |  | T007A | KALSM |
| MWSKZ | TVKO | MWSKZ | T007A | MWSKZ |
| VKOAU | TVKO | VKOAU | TVKO | VKORG |
| VKOAU | TVKO | MANDT | TVKO | MANDT |
| VKOKL | TVKO | VKOKL | TFACD | IDENT |
| WAERS | TVKO | MANDT | TCURC | MANDT |
| WAERS | TVKO | WAERS | TCURC | WAERS |
| WERKS | TVKO | MANDT | T001W | MANDT |
| WERKS | TVKO | WERKS | T001W | WERKS |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/tvko.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
