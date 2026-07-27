---
table_name: USR21
module: BASIS
short_description: "User Name/Address Key Assignment"
source_url: https://leanx.eu/en/sap/table/usr21.html
scraped_date: 2026-07-27
field_count: 12
key_field_count: 2
fk_relationship_count: 10
---

# USR21 — User Name/Address Key Assignment

## Overview
USR21 (User Name/Address Key Assignment) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link USR21 to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT |  | CLNT | 3 | 0 | Client |
| BNAME | Y | XUBNAME | USR02 | CHAR | 12 | 0 | User Name in User Master Record |
| PERSNUMBER |  | AD_PERSNUM | ADRP | CHAR | 10 | 0 | Person number |
| ADDRNUMBER |  | AD_ADDRNUM | ADRC | CHAR | 10 | 0 | Address number |
| KOSTL |  | XUKOSTL |  | CHAR | 8 | 0 | Cost center |
| START_MENU |  | XUSTART |  | CHAR | 30 | 0 | Start menu |
| IDADTYPE |  | SUIDADTYPE |  | NUMC | 2 | 0 | Address Type of the Identity |
| BPPERSON |  | BU_PARTNER_GUID |  | RAW | 16 | 0 | Business Partner GUID |
| ORGANIZATION |  | BU_PARTNER_GUID |  | RAW | 16 | 0 | Business Partner GUID |
| RESPONSIBLE |  | SUIDRESPONSIBLE |  | CHAR | 12 | 0 | User Responsible for Technical User Account |
| TECHDESC |  | SUIDTECHDESC |  | CHAR | 80 | 0 | Description of the Technical User Account |
| IDENTITY_GUID |  | SUID_GUID |  | RAW | 16 | 0 | GUID of the Identity |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| ADDRNUMBER | * |  | ADRC | CLIENT |
| ADDRNUMBER | USR21 | ADDRNUMBER | ADRC | ADDRNUMBER |
| ADDRNUMBER | * |  | ADRC | DATE_FROM |
| ADDRNUMBER | * |  | ADRC | NATION |
| BNAME | * |  | USR02 | MANDT |
| BNAME | USR21 | BNAME | USR02 | BNAME |
| PERSNUMBER | * |  | ADRP | DATE_FROM |
| PERSNUMBER | * |  | ADRP | NATION |
| PERSNUMBER | * |  | ADRP | CLIENT |
| PERSNUMBER | USR21 | PERSNUMBER | ADRP | PERSNUMBER |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/usr21.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
