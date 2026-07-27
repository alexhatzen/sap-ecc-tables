---
table_name: IHPA
module: PM
short_description: "Plant Maintenance: Partners"
source_url: https://leanx.eu/en/sap/table/ihpa.html
scraped_date: 2026-07-27
field_count: 16
key_field_count: 4
fk_relationship_count: 8
---

# IHPA — Plant Maintenance: Partners

## Overview
IHPA (Plant Maintenance: Partners) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link IHPA to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| OBJNR | Y | J_OBJNR | ONR00 | CHAR | 22 | 0 | Object number |
| PARVW | Y | PARVW | TPAR | CHAR | 2 | 0 | Partner Function |
| COUNTER | Y | I_COUNT |  | NUMC | 6 | 0 | Counter for differentiation 6-digit |
| OBTYP |  | J_OBTYP | TJ03 | CHAR | 3 | 0 | Object Category |
| PARNR |  | I_PARNR |  | CHAR | 12 | 0 | Partner |
| INHER |  | INHER |  | CHAR | 1 | 0 | Data origin indicator |
| ERDAT |  | ERDAT |  | DATS | 8 | 0 | Date on Which Record Was Created |
| ERZEIT |  | ERZEIT |  | TIMS | 6 | 0 | Time, at Which Record Was Added |
| ERNAM |  | ERNAM |  | CHAR | 12 | 0 | Name of Person who Created the Object |
| AEDAT |  | AEDAT |  | DATS | 8 | 0 | Changed On |
| AEZEIT |  | AEZEIT |  | TIMS | 6 | 0 | Time of Change |
| AENAM |  | AENAM |  | CHAR | 12 | 0 | Name of Person Who Changed Object |
| KZLOESCH |  | KZLOESCH |  | CHAR | 1 | 0 | Delete Data Record |
| ADRNR |  | AD_ADDRNUM |  | CHAR | 10 | 0 | Address number |
| TZONSP |  | TZONSP | TTZZ | CHAR | 6 | 0 | Time Zone for Partner |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| MANDT | IHPA | MANDT | T000 | MANDT |
| OBJNR | IHPA | MANDT | ONR00 | MANDT |
| OBJNR | IHPA | OBJNR | ONR00 | OBJNR |
| OBTYP | IHPA | OBTYP | TJ03 | OBTYP |
| PARVW | IHPA | MANDT | TPAR | MANDT |
| PARVW | IHPA | PARVW | TPAR | PARVW |
| TZONSP | IHPA | MANDT | TTZZ | CLIENT |
| TZONSP | IHPA | TZONSP | TTZZ | TZONE |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/ihpa.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
