---
table_name: DD01L
module: BASIS
short_description: "Domains"
source_url: https://leanx.eu/en/sap/table/dd01l.html
scraped_date: 2026-07-27
field_count: 29
key_field_count: 3
fk_relationship_count: 3
---

# DD01L — Domains

## Overview
DD01L (Domains) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link DD01L to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| DOMNAME | Y | DOMNAME |  | CHAR | 30 | 0 | Domain name |
| AS4LOCAL | Y | AS4LOCAL |  | CHAR | 1 | 0 | Activation Status of a Repository Object |
| AS4VERS | Y | AS4VERS |  | NUMC | 4 | 0 | Version of the entry (not used) |
| DATATYPE |  | DATATYPE_D |  | CHAR | 4 | 0 | Data Type in ABAP Dictionary |
| LENG |  | DDLENG |  | NUMC | 6 | 0 | Length (No. of Characters) |
| OUTPUTLEN |  | OUTPUTLEN |  | NUMC | 6 | 0 | Output Length |
| DECIMALS |  | DECIMALS |  | NUMC | 6 | 0 | Number of Decimal Places |
| LOWERCASE |  | LOWERCASE |  | CHAR | 1 | 0 | Lowercase letters allowed/not allowed |
| SIGNFLAG |  | SIGNFLAG |  | CHAR | 1 | 0 | Flag for sign in numerical fields |
| LANGFLAG |  | LANGFLAG |  | CHAR | 1 | 0 | Flag for language-dependent values(not used) |
| VALEXI |  | VALEXI |  | CHAR | 1 | 0 | Existence of fixed values |
| ENTITYTAB |  | ENTITYTAB | DD02L | CHAR | 30 | 0 | Value table |
| CONVEXIT |  | CONVEXIT |  | CHAR | 5 | 0 | Conversion Routine |
| MASK |  | AS4MASK |  | CHAR | 20 | 0 | Template (not used) |
| MASKLEN |  | MASKLEN |  | NUMC | 4 | 0 | Template length (not used) |
| ACTFLAG |  | ACTFLAG |  | CHAR | 1 | 0 | Activation flag |
| APPLCLASS |  | APPLCLASS |  | CHAR | 4 | 0 | Application class for DD objects (not used) |
| AUTHCLASS |  | AUTHCLASS_ |  | NUMC | 2 | 0 | Activation type |
| AS4USER |  | AS4USER |  | CHAR | 12 | 0 | Last Changed by |
| AS4DATE |  | AS4DATE |  | DATS | 8 | 0 | Date of Last Change |
| AS4TIME |  | AS4TIME |  | TIMS | 6 | 0 | Last changed at |
| DOMMASTER |  | MASTERLANG |  | LANG | 1 | 0 | Original Language in Repository objects |
| RESERVEDOM |  | RESERVEDOM |  | CHAR | 4 | 0 | Reserve for domains (not used) |
| DOMGLOBAL |  | GLOBALFLAG |  | CHAR | 1 | 0 | Flag for private DD objects (not used) |
| APPENDNAME |  | DOMNAME |  | CHAR | 30 | 0 | Domain name |
| APPEXIST |  | DDAPPEXI |  | CHAR | 1 | 0 | DD: Indicator that at least one domain append exists |
| PROXYTYPE |  | DDPROXYTY |  | CHAR | 1 | 0 | DD: Is a generated proxy object |
| OUTPUTSTYLE |  | OUTPUTSTYLE |  | NUMC | 2 | 0 | DD: Output Style (Output Style) for Decfloat Types |
| AMPMFORMAT |  | DDAMPMFORMAT |  | CHAR | 1 | 0 | DD: Indicator whether AM/PM time format is required |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| ENTITYTAB | DD01L | ENTITYTAB | DD02L | TABNAME |
| ENTITYTAB | * |  | DD02L | AS4LOCAL |
| ENTITYTAB | * |  | DD02L | AS4VERS |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/dd01l.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
