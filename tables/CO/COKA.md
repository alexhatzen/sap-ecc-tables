---
table_name: COKA
module: CO
short_description: "CO Object: Control Data for Cost Elements"
source_url: https://leanx.eu/en/sap/table/coka.html
scraped_date: 2026-07-27
field_count: 8
key_field_count: 5
fk_relationship_count: 8
---

# COKA — CO Object: Control Data for Cost Elements

## Overview
COKA (CO Object: Control Data for Cost Elements) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link COKA to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| OBJNR | Y | J_OBJNR | ONR00 | CHAR | 22 | 0 | Object number |
| GJAHR | Y | GJAHR |  | NUMC | 4 | 0 | Fiscal Year |
| KSTAR | Y | KSTAR | CSKA | CHAR | 10 | 0 | Cost Element |
| HRKFT | Y | CO_SUBKEY |  | CHAR | 14 | 0 | CO key subnumber |
| MEINH |  | CO_MEINH | T006 | UNIT | 3 | 0 | Unit of Measure |
| MGEFL |  | MGEFL |  | CHAR | 1 | 0 | Indicator for Recording Consumption Quantities |
| EIGEN |  | EIGEN |  | CHAR | 8 | 0 | Cost element attributes |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| KSTAR | COKA | MANDT | CSKA | MANDT |
| KSTAR | TKA01 | KTOPL | CSKA | KTOPL |
| KSTAR | COKA | KSTAR | CSKA | KSTAR |
| MANDT | COKA | MANDT | T000 | MANDT |
| MEINH | COKA | MANDT | T006 | MANDT |
| MEINH | COKA | MEINH | T006 | MSEHI |
| OBJNR | COKA | MANDT | ONR00 | MANDT |
| OBJNR | COKA | OBJNR | ONR00 | OBJNR |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/coka.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
