---
table_name: AGR_USERS
module: BASIS
short_description: "Assignment of roles to users"
source_url: https://leanx.eu/en/sap/table/agr_users.html
scraped_date: 2026-07-27
field_count: 11
key_field_count: 5
fk_relationship_count: 5
---

# AGR_USERS — Assignment of roles to users

## Overview
AGR_USERS (Assignment of roles to users) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link AGR_USERS to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | SYMANDT | T000 | CLNT | 3 | 0 | Client ID |
| AGR_NAME | Y | AGR_NAME | AGR_DEFINE | CHAR | 30 | 0 | Role Name |
| UNAME | Y | XUBNAME | USR02 | CHAR | 12 | 0 | User Name in User Master Record |
| FROM_DAT | Y | AGR_FDATE |  | DATS | 8 | 0 | Date of validity |
| TO_DAT | Y | AGR_TDATE |  | DATS | 8 | 0 | Date of validity |
| EXCLUDE |  | AGR_EXCL |  | CHAR | 1 | 0 | Exclusive |
| CHANGE_DAT |  | MENU_DATE |  | DATS | 8 | 0 | Date of menu generation |
| CHANGE_TIM |  | MENU_TIME |  | TIMS | 6 | 0 | Time when the menu was generated last |
| CHANGE_TST |  | RSTIMESTMP |  | DEC | 15 | 0 | UTC Time Stamp in Short Form (YYYYMMDDhhmmss) |
| ORG_FLAG |  | AGR_ORG |  | CHAR | 1 | 0 | Flag: Assignment Comes From HR Organization Management |
| COL_FLAG |  | AGR_COL |  | CHAR | 1 | 0 | Flag: Assignment from composite role |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| AGR_NAME | AGR_USERS | MANDT | AGR_DEFINE | MANDT |
| AGR_NAME | AGR_USERS | AGR_NAME | AGR_DEFINE | AGR_NAME |
| MANDT | AGR_USERS | MANDT | T000 | MANDT |
| UNAME | AGR_USERS | MANDT | USR02 | MANDT |
| UNAME | AGR_USERS | UNAME | USR02 | BNAME |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/agr_users.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
