---
table_name: DD04L
module: BASIS
short_description: "Data elements"
source_url: https://leanx.eu/en/sap/table/dd04l.html
scraped_date: 2026-07-27
field_count: 38
key_field_count: 3
fk_relationship_count: 7
---

# DD04L — Data elements

## Overview
DD04L (Data elements) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link DD04L to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| ROLLNAME | Y | ROLLNAME |  | CHAR | 30 | 0 | Data element (semantic domain) |
| AS4LOCAL | Y | AS4LOCAL |  | CHAR | 1 | 0 | Activation Status of a Repository Object |
| AS4VERS | Y | AS4VERS |  | NUMC | 4 | 0 | Version of the entry (not used) |
| DOMNAME |  | DOMNAME | DD01L | CHAR | 30 | 0 | Domain name |
| ROUTPUTLEN |  | DDLENG |  | NUMC | 6 | 0 | Length (No. of Characters) |
| MEMORYID |  | MEMORYID | TPARA | CHAR | 20 | 0 | Set/Get parameter ID |
| LOGFLAG |  | LOGFLAG |  | CHAR | 1 | 0 | Indicator for writing change documents |
| HEADLEN |  | HEADLEN |  | NUMC | 2 | 0 | Maximum length of heading |
| SCRLEN1 |  | SCRLEN_S |  | NUMC | 2 | 0 | Max. length for short field label |
| SCRLEN2 |  | SCRLEN_M |  | NUMC | 2 | 0 | Max. length for medium field label |
| SCRLEN3 |  | SCRLEN_L |  | NUMC | 2 | 0 | Max. length for long field label |
| ACTFLAG |  | DTACTFLAG |  | CHAR | 1 | 0 | Activation flag |
| APPLCLASS |  | APPLCLASS |  | CHAR | 4 | 0 | Application class for DD objects (not used) |
| AUTHCLASS |  | AUTHCLASS_ |  | NUMC | 2 | 0 | Activation type |
| AS4USER |  | AS4USER |  | CHAR | 12 | 0 | Last Changed by |
| AS4DATE |  | AS4DATE |  | DATS | 8 | 0 | Date of Last Change |
| AS4TIME |  | AS4TIME |  | TIMS | 6 | 0 | Last changed at |
| DTELMASTER |  | MASTERLANG |  | LANG | 1 | 0 | Original Language in Repository objects |
| RESERVEDTE |  | RESERVEDTE |  | CHAR | 4 | 0 | SDIC: Reserve for data elements (not used) |
| DTELGLOBAL |  | GLOBALFLAG |  | CHAR | 1 | 0 | Flag for private DD objects (not used) |
| SHLPNAME |  | SHLPNAME |  | CHAR | 30 | 0 | Name of a Search Help |
| SHLPFIELD |  | SHLPFIELD |  | CHAR | 30 | 0 | Name of a search help parameter |
| DEFFDNAME |  | DEFFDNAME |  | CHAR | 30 | 0 | Default name for components using the data element |
| DATATYPE |  | DATATYPE_D |  | CHAR | 4 | 0 | Data Type in ABAP Dictionary |
| LENG |  | DDLENG |  | NUMC | 6 | 0 | Length (No. of Characters) |
| DECIMALS |  | DECIMALS |  | NUMC | 6 | 0 | Number of Decimal Places |
| OUTPUTLEN |  | OUTPUTLEN |  | NUMC | 6 | 0 | Output Length |
| LOWERCASE |  | LOWERCASE |  | CHAR | 1 | 0 | Lowercase letters allowed/not allowed |
| SIGNFLAG |  | SIGNFLAG |  | CHAR | 1 | 0 | Flag for sign in numerical fields |
| CONVEXIT |  | CONVEXIT |  | CHAR | 5 | 0 | Conversion Routine |
| VALEXI |  | VALEXI |  | CHAR | 1 | 0 | Existence of fixed values |
| ENTITYTAB |  | ENTITYTAB | DD02L | CHAR | 30 | 0 | Value table |
| REFKIND |  | TYPEKIND |  | CHAR | 1 | 0 | Category of Dictionary Type |
| REFTYPE |  | DDREFTYPE |  | CHAR | 1 | 0 | Type of Object Referenced |
| PROXYTYPE |  | DDPROXYTY |  | CHAR | 1 | 0 | DD: Is a generated proxy object |
| LTRFLDDIS |  | DDLTRFLDDI |  | CHAR | 1 | 0 | Basic write direction has been defined LTR (left-to-right) |
| BIDICTRLC |  | DDBIDICTRL |  | CHAR | 1 | 0 | DD: No Filtering of BIDI Formatting Characters |
| NOHISTORY |  | DDNOHISTORY |  | CHAR | 1 | 0 | DD: Flag for Deactivating Input History in Screen Field |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| DOMNAME | DD04L | DOMNAME | DD01L | DOMNAME |
| DOMNAME | * |  | DD01L | AS4LOCAL |
| DOMNAME | * |  | DD01L | AS4VERS |
| ENTITYTAB | DD04L | ENTITYTAB | DD02L | TABNAME |
| ENTITYTAB | * |  | DD02L | AS4LOCAL |
| ENTITYTAB | * |  | DD02L | AS4VERS |
| MEMORYID | DD04L | MEMORYID | TPARA | PARAMID |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/dd04l.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
