---
table_name: PRHI
module: PS
short_description: "Work Breakdown Structure, Edges (Hierarchy Pointer)"
source_url: https://leanx.eu/en/sap/table/prhi.html
scraped_date: 2026-07-27
field_count: 7
key_field_count: 2
fk_relationship_count: 13
---

# PRHI — Work Breakdown Structure, Edges (Hierarchy Pointer)

## Overview
PRHI (Work Breakdown Structure, Edges (Hierarchy Pointer)) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link PRHI to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| POSNR | Y | PS_POSNR | PRPS | NUMC | 8 | 0 | WBS Element |
| PSPHI |  | PS_PSPHI | PROJ | NUMC | 8 | 0 | Current number of the appropriate project |
| UP |  | PS_PHIUP | PRPS | NUMC | 8 | 0 | Number of the superior WBS element |
| DOWN |  | PS_PHIDO | PRPS | NUMC | 8 | 0 | Number of the 1. subordinate WBS element |
| LEFT |  | PS_PHILE | PRPS | NUMC | 8 | 0 | Number of the left adjacent position in WBS |
| RIGHT |  | PS_PHIRI | PRPS | NUMC | 8 | 0 | Number of the right adjacent position in WBS |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| DOWN | PRHI | MANDT | PRPS | MANDT |
| DOWN | PRHI | DOWN | PRPS | PSPNR |
| LEFT | PRHI | MANDT | PRPS | MANDT |
| LEFT | PRHI | LEFT | PRPS | PSPNR |
| MANDT | PRHI | MANDT | T000 | MANDT |
| POSNR | PRHI | MANDT | PRPS | MANDT |
| POSNR | PRHI | POSNR | PRPS | PSPNR |
| PSPHI | PRHI | MANDT | PROJ | MANDT |
| PSPHI | PRHI | PSPHI | PROJ | PSPNR |
| RIGHT | PRHI | MANDT | PRPS | MANDT |
| RIGHT | PRHI | RIGHT | PRPS | PSPNR |
| UP | PRHI | UP | PRPS | PSPNR |
| UP | PRHI | MANDT | PRPS | MANDT |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/prhi.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
