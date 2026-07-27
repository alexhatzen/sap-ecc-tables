---
table_name: CSSK
module: CO
short_description: "Cost center /cost element"
source_url: https://leanx.eu/en/sap/table/cssk.html
scraped_date: 2026-07-27
field_count: 16
key_field_count: 6
fk_relationship_count: 8
---

# CSSK — Cost center /cost element

## Overview
CSSK (Cost center /cost element) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link CSSK to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT |  | CLNT | 3 | 0 | Client |
| VERSN | Y | VERSN |  | CHAR | 3 | 0 | Version |
| KOKRS | Y | KOKRS | TKA01 | CHAR | 4 | 0 | Controlling Area |
| GJAHR | Y | GJAHR |  | NUMC | 4 | 0 | Fiscal Year |
| KOSTL | Y | KOSTL |  | CHAR | 10 | 0 | Cost Center |
| KSTAR | Y | KSTAR |  | CHAR | 10 | 0 | Cost Element |
| MGEFL |  | MGEFL |  | CHAR | 1 | 0 | Indicator for Recording Consumption Quantities |
| VEINH |  | MSEHI | T006 | UNIT | 3 | 0 | Unit of Measurement |
| EIGEN |  | EIGEN |  | CHAR | 8 | 0 | Cost element attributes |
| PLEIG |  | PLEIG |  | CHAR | 4 | 0 | Plan attributes |
| VSPKF |  | SPPKF | T821S | CHAR | 4 | 0 | Distribution Key: Plan Fixed Costs |
| WSPKF |  | WSPKF |  | CHAR | 1 | 0 | Valuation Type for Planned Fixed Costs |
| NRPKF |  | NRPKF |  | CHAR | 8 | 0 | Key for calculation of plan fixed costs |
| VSPVF |  | SPVBF | T821S | CHAR | 4 | 0 | Distribution key: Plan fixed consumption |
| WSPVF |  | WSPVF |  | CHAR | 1 | 0 | Valuation type for planned fixed consumption |
| NRPVF |  | NRPVF |  | CHAR | 8 | 0 | Key for calculation of planned fixed consumption |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| KOKRS | CSSK | MANDT | TKA01 | MANDT |
| KOKRS | CSSK | KOKRS | TKA01 | KOKRS |
| VEINH | CSSK | MANDT | T006 | MANDT |
| VEINH | CSSK | VEINH | T006 | MSEHI |
| VSPKF | CSSK | MANDT | T821S | MANDT |
| VSPKF | CSSK | VSPKF | T821S | SPRED |
| VSPVF | CSSK | MANDT | T821S | MANDT |
| VSPVF | CSSK | VSPVF | T821S | SPRED |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/cssk.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
