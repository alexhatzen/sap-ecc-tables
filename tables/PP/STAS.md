---
table_name: STAS
module: PP
short_description: "BOMs - Item Selection"
source_url: https://leanx.eu/en/sap/table/stas.html
scraped_date: 2026-07-27
field_count: 21
key_field_count: 6
fk_relationship_count: 3
---

# STAS — BOMs - Item Selection

## Overview
STAS (BOMs - Item Selection) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link STAS to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| STLTY | Y | STLTY |  | CHAR | 1 | 0 | BOM category |
| STLNR | Y | STNUM |  | CHAR | 8 | 0 | Bill of material |
| STLAL | Y | STALT |  | CHAR | 2 | 0 | Alternative BOM |
| STLKN | Y | STLKN |  | NUMC | 8 | 0 | BOM item node number |
| STASZ | Y | CIM_COUNT |  | NUMC | 8 | 0 | Internal counter |
| DATUV |  | DATUV |  | DATS | 8 | 0 | Valid-From Date |
| TECHV |  | TECHV |  | CHAR | 12 | 0 | Technical status from |
| AENNR |  | AENNR | AENR | CHAR | 12 | 0 | Change Number |
| LKENZ |  | LKENZ |  | CHAR | 1 | 0 | Deletion Indicator |
| ANDAT |  | ANDAT |  | DATS | 8 | 0 | Date record created on |
| ANNAM |  | ANNAM |  | CHAR | 12 | 0 | User who created record |
| AEDAT |  | AEDAT |  | DATS | 8 | 0 | Changed On |
| AENAM |  | AENAM |  | CHAR | 12 | 0 | Name of Person Who Changed Object |
| DVDAT |  | DVDAT |  | DATS | 8 | 0 | Date of last date shift |
| DVNAM |  | DVNAM |  | CHAR | 12 | 0 | Name of the user who carried out the date shift |
| AEHLP |  | CC_AEHLP |  | NUMC | 2 | 0 | Date Shift Hierarchy Indicator |
| STVKN |  | STVKN |  | NUMC | 8 | 0 | Inherited node number of BOM item |
| IDPOS |  | CS_IDPOS |  | CHAR | 20 | 0 | Item group |
| IDVAR |  | CS_IDVAR |  | CHAR | 5 | 0 | Component Variant |
| LPSRT |  | CS_LPSRT |  | NUMC | 4 | 0 | Sort key within a logical item |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| AENNR | STAS | MANDT | AENR | MANDT |
| AENNR | STAS | AENNR | AENR | AENNR |
| MANDT | STAS | MANDT | T000 | MANDT |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/stas.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
