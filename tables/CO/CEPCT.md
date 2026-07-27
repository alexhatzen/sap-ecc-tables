---
table_name: CEPCT
module: CO
short_description: "Texts for Profit Center Master Data"
source_url: https://leanx.eu/en/sap/table/cepct.html
scraped_date: 2026-07-27
field_count: 8
key_field_count: 5
fk_relationship_count: 10
---

# CEPCT — Texts for Profit Center Master Data

## Overview
CEPCT (Texts for Profit Center Master Data) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link CEPCT to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| SPRAS | Y | SPRAS | T002 | LANG | 1 | 0 | Language Key |
| PRCTR | Y | PRCTR | CEPC | CHAR | 10 | 0 | Profit Center |
| DATBI | Y | DATBI |  | DATS | 8 | 0 | Valid To Date |
| KOKRS | Y | KOKRS | CEPC | CHAR | 4 | 0 | Controlling Area |
| KTEXT |  | KTEXT |  | CHAR | 20 | 0 | General Name |
| LTEXT |  | LTEXT |  | CHAR | 40 | 0 | Long Text |
| MCTXT |  | MCPCT |  | CHAR | 20 | 0 | Search term for matchcode search |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| KOKRS | CEPCT | MANDT | CEPC | MANDT |
| KOKRS | CEPCT | PRCTR | CEPC | PRCTR |
| KOKRS | CEPCT | DATBI | CEPC | DATBI |
| KOKRS | CEPCT | KOKRS | CEPC | KOKRS |
| MANDT | CEPCT | MANDT | T000 | MANDT |
| PRCTR | CEPCT | DATBI | CEPC | DATBI |
| PRCTR | CEPCT | KOKRS | CEPC | KOKRS |
| PRCTR | CEPCT | MANDT | CEPC | MANDT |
| PRCTR | CEPCT | PRCTR | CEPC | PRCTR |
| SPRAS | CEPCT | SPRAS | T002 | SPRAS |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/cepct.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
