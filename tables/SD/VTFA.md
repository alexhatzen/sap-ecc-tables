---
table_name: VTFA
module: SD
short_description: "Shipment Document Flow"
source_url: https://leanx.eu/en/sap/table/vtfa.html
scraped_date: 2026-07-27
field_count: 16
key_field_count: 8
fk_relationship_count: 11
---

# VTFA — Shipment Document Flow

## Overview
VTFA (Shipment Document Flow) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link VTFA to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| TKNUM | Y | TKNUM |  | CHAR | 10 | 0 | Shipment Number |
| VBELV | Y | VBELN_VON |  | CHAR | 10 | 0 | Preceding sales and distribution document |
| POSNV | Y | POSNR_VON | VBUP | NUMC | 6 | 0 | Preceding item of an SD document |
| VBTYP_V | Y | VBTYP_V |  | CHAR | 1 | 0 | Document category of preceding SD document |
| VBELN | Y | VBELN_NACH | VBUK | CHAR | 10 | 0 | Subsequent sales and distribution document |
| POSNN | Y | POSNR_NACH | VBUP | NUMC | 6 | 0 | Subsequent item of an SD document |
| VBTYP_N | Y | VBTYP_N |  | CHAR | 1 | 0 | Document category of subsequent document |
| RFMNG |  | RFMNG |  | QUAN | 15 | 3 | Referenced quantity in base unit of measure |
| MEINS |  | MEINS | T006 | UNIT | 3 | 0 | Base Unit of Measure |
| ERDAT |  | ERDAT |  | DATS | 8 | 0 | Date on Which Record Was Created |
| ERZET |  | ERZET |  | TIMS | 6 | 0 | Entry time |
| AEDAT |  | AEDAT |  | DATS | 8 | 0 | Changed On |
| RFMNG_FLO |  | RFMNG_FLTV |  | FLTP | 16 | 16 | Referenced quantity in sales unit (float) |
| RFMNG_FLT |  | RFMNG_FLT |  | FLTP | 16 | 16 | Referenced quantity in base unit of measure (float) |
| VRKME |  | VRKME |  | UNIT | 3 | 0 | Sales unit |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| MANDT | VTFA | MANDT | T000 | MANDT |
| MEINS | VTFA | MANDT | T006 | MANDT |
| MEINS | VTFA | MEINS | T006 | MSEHI |
| POSNN | VTFA | VBELN | VBUP | VBELN |
| POSNN | VTFA | POSNN | VBUP | POSNR |
| POSNN | VTFA | MANDT | VBUP | MANDT |
| POSNV | VTFA | MANDT | VBUP | MANDT |
| POSNV | VTFA | VBELV | VBUP | VBELN |
| POSNV | VTFA | POSNV | VBUP | POSNR |
| VBELN | VTFA | MANDT | VBUK | MANDT |
| VBELN | VTFA | VBELN | VBUK | VBELN |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/vtfa.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
