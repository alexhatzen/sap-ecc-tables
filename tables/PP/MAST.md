---
table_name: MAST
module: PP
short_description: "Material to BOM Link"
source_url: https://leanx.eu/en/sap/table/mast.html
scraped_date: 2026-07-27
field_count: 13
key_field_count: 6
fk_relationship_count: 7
---

# MAST — Material to BOM Link

## Overview
MAST (Material to BOM Link) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link MAST to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| MATNR | Y | MATNR | MARA | CHAR | 18 | 0 | Material Number |
| WERKS | Y | WERKS_D | T001W | CHAR | 4 | 0 | Plant |
| STLAN | Y | STLAN | T416 | CHAR | 1 | 0 | BOM Usage |
| STLNR | Y | STNUM |  | CHAR | 8 | 0 | Bill of material |
| STLAL | Y | STALT |  | CHAR | 2 | 0 | Alternative BOM |
| LOSVN |  | LOSVN |  | QUAN | 13 | 3 | From Lot Size |
| LOSBS |  | LOSBS |  | QUAN | 13 | 3 | To Lot Size |
| ANDAT |  | ANDAT |  | DATS | 8 | 0 | Date record created on |
| ANNAM |  | ANNAM |  | CHAR | 12 | 0 | User who created record |
| AEDAT |  | AEDAT |  | DATS | 8 | 0 | Changed On |
| AENAM |  | AENAM |  | CHAR | 12 | 0 | Name of Person Who Changed Object |
| CSLTY |  | CSLTY |  | CHAR | 1 | 0 | Indicator: configured material (material variant) |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| MANDT | MAST | MANDT | T000 | MANDT |
| MATNR | MAST | MANDT | MARA | MANDT |
| MATNR | MAST | MATNR | MARA | MATNR |
| STLAN | MAST | STLAN | T416 | STLAN |
| STLAN | MAST | MANDT | T416 | MANDT |
| WERKS | MAST | MANDT | T001W | MANDT |
| WERKS | MAST | WERKS | T001W | WERKS |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/mast.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
