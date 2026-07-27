---
table_name: CRTX
module: PP
short_description: "Text for the Work Center or Production Resource/Tool"
source_url: https://leanx.eu/en/sap/table/crtx.html
scraped_date: 2026-07-27
field_count: 8
key_field_count: 4
fk_relationship_count: 5
---

# CRTX — Text for the Work Center or Production Resource/Tool

## Overview
CRTX (Text for the Work Center or Production Resource/Tool) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link CRTX to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| OBJTY | Y | CR_OBJTY |  | CHAR | 2 | 0 | Object types of the CIM resource |
| OBJID | Y | CR_OBJID | CRID | NUMC | 8 | 0 | Object ID of the resource |
| SPRAS | Y | SPRAS | T002 | LANG | 1 | 0 | Language Key |
| AEDAT_TEXT |  | AEDTM |  | DATS | 8 | 0 | Changed on |
| AENAM_TEXT |  | USRNAME |  | CHAR | 12 | 0 | User Name |
| KTEXT |  | CR_KTEXT |  | CHAR | 40 | 0 | Short description |
| KTEXT_UP |  | CR_KTEXTUP |  | CHAR | 40 | 0 | Short description in capitals |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| MANDT | CRTX | MANDT | T000 | MANDT |
| OBJID | CRTX | MANDT | CRID | MANDT |
| OBJID | CRTX | OBJTY | CRID | OBJTY |
| OBJID | CRTX | OBJID | CRID | OBJID |
| SPRAS | CRTX | SPRAS | T002 | SPRAS |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/crtx.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
