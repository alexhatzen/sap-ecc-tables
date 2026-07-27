---
table_name: TADIR
module: BASIS
short_description: "Directory of Repository Objects"
source_url: https://leanx.eu/en/sap/table/tadir.html
scraped_date: 2026-07-27
field_count: 22
key_field_count: 3
fk_relationship_count: 1
---

# TADIR — Directory of Repository Objects

## Overview
TADIR (Directory of Repository Objects) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link TADIR to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| PGMID | Y | PGMID |  | CHAR | 4 | 0 | Program ID in Requests and Tasks |
| OBJECT | Y | TROBJTYPE |  | CHAR | 4 | 0 | Object Type |
| OBJ_NAME | Y | SOBJ_NAME |  | CHAR | 40 | 0 | Object Name in Object Directory |
| KORRNUM |  | TRKORR_OLD |  | CHAR | 10 | 0 | Request/task up to and including Release 3.0 |
| SRCSYSTEM |  | SRCSYSTEM |  | CHAR | 10 | 0 | Original System of Object |
| AUTHOR |  | RESPONSIBL |  | CHAR | 12 | 0 | Person Responsible for a Repository Object |
| SRCDEP |  | REPAIR |  | CHAR | 1 | 0 | Repair Flag for Repository Object |
| DEVCLASS |  | DEVCLASS | TDEVC | CHAR | 30 | 0 | Package |
| GENFLAG |  | GENFLAG |  | CHAR | 1 | 0 | Generation flag |
| EDTFLAG |  | EDTFLAG |  | CHAR | 1 | 0 | Flag: Object can only be edited with a special editor |
| CPROJECT |  | CPROJECT |  | CHAR | 8 | 0 | Internal Use |
| MASTERLANG |  | MASTERLANG |  | LANG | 1 | 0 | Original Language in Repository objects |
| VERSID |  | VERSIONID |  | CHAR | 20 | 0 | Internal Use |
| PAKNOCHECK |  | PAKNOCHECK |  | CHAR | 1 | 0 | Exception Indicator for Package Check |
| OBJSTABLTY |  |  |  | CHAR | 1 | 0 |  |
| COMPONENT |  | DLVUNIT |  | CHAR | 30 | 0 | Software Component |
| CRELEASE |  | SAPRELEASE |  | CHAR | 10 | 0 | SAP Release |
| DELFLAG |  | OBJDELFLAG |  | CHAR | 1 | 0 | Deletion Flag |
| TRANSLTTXT |  | TRANSLTTXT |  | CHAR | 1 | 0 | Translate Technical Texts into Development Language |
| CREATED_ON |  | CREATIONDT |  | DATS | 8 | 0 | Creation Date of the Object |
| CHECK_DATE |  | SCC_DATE |  | DATS | 8 | 0 | Checked on |
| CHECK_CFG |  | SCC_CFG |  | CHAR | 30 | 0 | Check Configuration |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| DEVCLASS | TADIR | DEVCLASS | TDEVC | DEVCLASS |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/tadir.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
