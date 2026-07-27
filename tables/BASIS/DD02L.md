---
table_name: DD02L
module: BASIS
short_description: "SAP Tables"
source_url: https://leanx.eu/en/sap/table/dd02l.html
scraped_date: 2026-07-27
field_count: 32
key_field_count: 3
fk_relationship_count: 0
---

# DD02L — SAP Tables

## Overview
DD02L (SAP Tables) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link DD02L to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| TABNAME | Y | TABNAME |  | CHAR | 30 | 0 | Table Name |
| AS4LOCAL | Y | AS4LOCAL |  | CHAR | 1 | 0 | Activation Status of a Repository Object |
| AS4VERS | Y | AS4VERS |  | NUMC | 4 | 0 | Version of the entry (not used) |
| TABCLASS |  | TABCLASS |  | CHAR | 8 | 0 | Table category |
| SQLTAB |  | SQLAPPDTAB |  | CHAR | 30 | 0 | Name of an SQL table or an appended table |
| DATMIN |  | DATMIN |  | NUMC | 10 | 0 | Minimum no. of entries |
| DATMAX |  | DATMAX |  | NUMC | 10 | 0 | Maximum no. of entries |
| DATAVG |  | DATAVG |  | NUMC | 10 | 0 | Average number of entries |
| CLIDEP |  | CLIDEP |  | CHAR | 1 | 0 | Flag indicating client-specific entries |
| BUFFERED |  | BUFFERED |  | CHAR | 1 | 0 | Buffering flag |
| COMPRFLAG |  | COMPREX |  | CHAR | 1 | 0 | Field compression indicator |
| LANGDEP |  | LANGDEP |  | CHAR | 1 | 0 | Language dependency |
| ACTFLAG |  | ACTFLAG |  | CHAR | 1 | 0 | Activation flag |
| APPLCLASS |  | APPLCLASS |  | CHAR | 4 | 0 | Application class for DD objects (not used) |
| AUTHCLASS |  | AUTHCLASS_ |  | NUMC | 2 | 0 | Activation type |
| AS4USER |  | AS4USER |  | CHAR | 12 | 0 | Last Changed by |
| AS4DATE |  | AS4DATE |  | DATS | 8 | 0 | Date of Last Change |
| AS4TIME |  | AS4TIME |  | TIMS | 6 | 0 | Last changed at |
| MASTERLANG |  | MASTERLANG |  | LANG | 1 | 0 | Original Language in Repository objects |
| MAINFLAG |  | MAINTFLAG |  | CHAR | 1 | 0 | Flag if Maintenance with Standard Tools is allowed |
| CONTFLAG |  | CONTFLAG |  | CHAR | 1 | 0 | Delivery class |
| RESERVETAB |  | RESERVETAB |  | CHAR | 4 | 0 | SDIC: Reserve for tables |
| GLOBALFLAG |  | GLOBALFLAG |  | CHAR | 1 | 0 | Flag for private DD objects (not used) |
| PROZPUFF |  | PROZPUFF |  | NUMC | 3 | 0 | Percentage for buffers |
| VIEWCLASS |  | VIEWCLASS |  | CHAR | 1 | 0 | View Type |
| VIEWGRANT |  | VIEWGRANT |  | CHAR | 1 | 0 | Maintenance status (modif. authorization) for view data |
| MULTIPLEX |  | MULTIPLEX |  | CHAR | 1 | 0 | Indicator whether multiplexing is possible for a table |
| SHLPEXI |  | SHLPEXI |  | CHAR | 1 | 0 | Search help attachment to table exists |
| PROXYTYPE |  | DDPROXYTY |  | CHAR | 1 | 0 | DD: Is a generated proxy object |
| EXCLASS |  | DDRANKING |  | NUMC | 1 | 0 | DD: Ranking for include and subtype extension |
| WRONGCL |  | DDWRONGCL |  | CHAR | 1 | 0 | Enhancement category is incorrect |
| ALWAYSTRP |  | DDALWAYSTRP |  | CHAR | 1 | 0 | Table is always transparent on selective database |

## Foreign Key Relationships

No foreign key relationships documented on the source page.

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/dd02l.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
