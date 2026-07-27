---
table_name: DD03L
module: BASIS
short_description: "Table Fields"
source_url: https://leanx.eu/en/sap/table/dd03l.html
scraped_date: 2026-07-27
field_count: 30
key_field_count: 5
fk_relationship_count: 9
---

# DD03L — Table Fields

## Overview
DD03L (Table Fields) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link DD03L to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| TABNAME | Y | TABNAME | DD02L | CHAR | 30 | 0 | Table Name |
| FIELDNAME | Y | FIELDNAME |  | CHAR | 30 | 0 | Field Name |
| AS4LOCAL | Y | AS4LOCAL |  | CHAR | 1 | 0 | Activation Status of a Repository Object |
| AS4VERS | Y | AS4VERS |  | NUMC | 4 | 0 | Version of the entry (not used) |
| POSITION | Y | TABFDPOS |  | NUMC | 4 | 0 | Position of the field in the table |
| KEYFLAG |  | KEYFLAG |  | CHAR | 1 | 0 | Identifies a key field of a table |
| MANDATORY |  | MANDATORY |  | CHAR | 1 | 0 | Flag: Field is required (not blank) |
| ROLLNAME |  | ROLLNAME | DD04L | CHAR | 30 | 0 | Data element (semantic domain) |
| CHECKTABLE |  | CHECKTABLE |  | CHAR | 30 | 0 | Check table name of the foreign key |
| ADMINFIELD |  | ADMINFIELD |  | CHAR | 1 | 0 | Nesting depth for includes |
| INTTYPE |  | INTTYPE |  | CHAR | 1 | 0 | ABAP data type (C,D,N,...) |
| INTLEN |  | INTLEN |  | NUMC | 6 | 0 | Internal Length in Bytes |
| REFTABLE |  | REFTABLE |  | CHAR | 30 | 0 | Table for reference field |
| PRECFIELD |  | PRECFIELD |  | CHAR | 30 | 0 | Name of included table |
| REFFIELD |  | REFFIELD |  | CHAR | 30 | 0 | Reference field for currency and qty fields |
| CONROUT |  | CONROUT |  | CHAR | 10 | 0 | Check or generating module for fields |
| NOTNULL |  | NOTNULL |  | CHAR | 1 | 0 | Indicator that NOT NULL is forced for this field |
| DATATYPE |  | DATATYPE_D |  | CHAR | 4 | 0 | Data Type in ABAP Dictionary |
| LENG |  | DDLENG |  | NUMC | 6 | 0 | Length (No. of Characters) |
| DECIMALS |  | DECIMALS |  | NUMC | 6 | 0 | Number of Decimal Places |
| DOMNAME |  | DOMNAME | DD01L | CHAR | 30 | 0 | Domain name |
| SHLPORIGIN |  | SHLPORIGIN |  | CHAR | 1 | 0 | Origin of an Input Help |
| TABLETYPE |  | DDTABTYPE |  | CHAR | 1 | 0 | DD: Flag if it is a table |
| DEPTH |  | TYPEDEPTH |  | NUMC | 2 | 0 | DD: Depth for structured types |
| COMPTYPE |  | COMPTYPE |  | CHAR | 1 | 0 | DD: Component Type |
| REFTYPE |  | DDREFTYPE |  | CHAR | 1 | 0 | Type of Object Referenced |
| LANGUFLAG |  | DDLANGUFLG |  | CHAR | 1 | 0 | DD: Indicator for a Language Field |
| DBPOSITION |  | TABFDPOS |  | NUMC | 4 | 0 | Position of the field in the table |
| ANONYMOUS |  | DDANONYM |  | CHAR | 1 | 0 | Anonymization Indicator (for User Fields) |
| OUTPUTSTYLE |  | OUTPUTSTYLE |  | NUMC | 2 | 0 | DD: Output Style (Output Style) for Decfloat Types |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| DOMNAME | DD03L | DOMNAME | DD01L | DOMNAME |
| DOMNAME | * |  | DD01L | AS4LOCAL |
| DOMNAME | * |  | DD01L | AS4VERS |
| ROLLNAME | DD03L | ROLLNAME | DD04L | ROLLNAME |
| ROLLNAME | * |  | DD04L | AS4LOCAL |
| ROLLNAME | * |  | DD04L | AS4VERS |
| TABNAME | DD03L | TABNAME | DD02L | TABNAME |
| TABNAME | * |  | DD02L | AS4LOCAL |
| TABNAME | * |  | DD02L | AS4VERS |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/dd03l.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
