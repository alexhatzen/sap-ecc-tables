---
table_name: DD07L
module: BASIS
short_description: "R/3 DD: values for the domains"
source_url: https://leanx.eu/en/sap/table/dd07l.html
scraped_date: 2026-07-27
field_count: 7
key_field_count: 4
fk_relationship_count: 3
---

# DD07L — R/3 DD: values for the domains

## Overview
DD07L (R/3 DD: values for the domains) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link DD07L to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| DOMNAME | Y | DOMNAME | DD01L | CHAR | 30 | 0 | Domain name |
| AS4LOCAL | Y | AS4LOCAL |  | CHAR | 1 | 0 | Activation Status of a Repository Object |
| VALPOS | Y | VALPOS |  | NUMC | 4 | 0 | Domain value key |
| AS4VERS | Y | AS4VERS |  | NUMC | 4 | 0 | Version of the entry (not used) |
| DOMVALUE_L |  | DOMVALUE_L |  | CHAR | 10 | 0 | Values for Domains: Single Value / Upper Limit |
| DOMVALUE_H |  | DOMVALUE_H |  | CHAR | 10 | 0 | Values for domains, upper limit |
| APPVAL |  | DDAPPVAL |  | CHAR | 1 | 0 | DD: Defines whether value of appender belongs to append |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| DOMNAME | DD07L | DOMNAME | DD01L | DOMNAME |
| DOMNAME | * |  | DD01L | AS4LOCAL |
| DOMNAME | * |  | DD01L | AS4VERS |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/dd07l.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
