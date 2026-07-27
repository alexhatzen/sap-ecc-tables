---
table_name: JCDS
module: PP
short_description: "Change Documents for System/User Statuses (Table JEST)"
source_url: https://leanx.eu/en/sap/table/jcds.html
scraped_date: 2026-07-27
field_count: 11
key_field_count: 4
fk_relationship_count: 5
---

# JCDS — Change Documents for System/User Statuses (Table JEST)

## Overview
JCDS (Change Documents for System/User Statuses (Table JEST)) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link JCDS to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| OBJNR | Y | J_OBJNR | JEST | CHAR | 22 | 0 | Object number |
| STAT | Y | J_STATUS |  | CHAR | 5 | 0 | Object status |
| CHGNR | Y | J_CHGNR |  | NUMC | 3 | 0 | Change number |
| USNAM |  | CDUSERNAME |  | CHAR | 12 | 0 | User name of the person responsible in change document |
| UDATE |  | CDDATUM |  | DATS | 8 | 0 | Creation date of the change document |
| UTIME |  | CDUZEIT |  | TIMS | 6 | 0 | Time changed |
| TCODE |  | OLD_TCODE |  | CHAR | 4 | 0 | Transaction code |
| CDTCODE |  | CDTCODE | TSTC | CHAR | 20 | 0 | Transaction in which a change was made |
| INACT |  | J_INACT |  | CHAR | 1 | 0 | Indicator: Status Is Inactive |
| CHIND |  | J_CHIND |  | CHAR | 1 | 0 | Change Indicator |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| CDTCODE | JCDS | CDTCODE | TSTC | TCODE |
| MANDT | JCDS | MANDT | T000 | MANDT |
| OBJNR | JCDS | MANDT | JEST | MANDT |
| OBJNR | JCDS | OBJNR | JEST | OBJNR |
| OBJNR | JCDS | STAT | JEST | STAT |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/jcds.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
