---
table_name: ANEA
module: FI
short_description: "Asset Line Items for Proportional Values"
source_url: https://leanx.eu/en/sap/table/anea.html
scraped_date: 2026-07-27
field_count: 27
key_field_count: 9
fk_relationship_count: 22
---

# ANEA — Asset Line Items for Proportional Values

## Overview
ANEA (Asset Line Items for Proportional Values) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link ANEA to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| BUKRS | Y | BUKRS | T001 | CHAR | 4 | 0 | Company Code |
| ANLN1 | Y | ANLN1 | ANLH | CHAR | 12 | 0 | Main Asset Number |
| ANLN2 | Y | ANLN2 | ANLA | CHAR | 4 | 0 | Asset Subnumber |
| GJAHR | Y | GJAHR |  | NUMC | 4 | 0 | Fiscal Year |
| LNRAN | Y | LNRAN | ANEP | NUMC | 5 | 0 | Sequence number of asset line items in fiscal year |
| AFABE | Y | AFABE_D | T093 | NUMC | 2 | 0 | Real depreciation area |
| ZUJHR | Y | DZUJHR |  | NUMC | 4 | 0 | Asset acquisition year (currently not used) |
| ZUCOD | Y | DZUCOD |  | NUMC | 4 | 0 | Sub-classification of asset acquisitions(currently not used) |
| AUFWV |  | AUFWV |  | CURR | 13 | 2 | Proportional cumulative revaluation on replacement value |
| INVZV |  | INVZV |  | CURR | 13 | 2 | Proportional cumulative investment grants |
| NAFAV |  | NAFAV |  | CURR | 13 | 2 | Proportional accumulated ordinary depreciation |
| SAFAV |  | SAFAV |  | CURR | 13 | 2 | Proportional cumulative special depreciation |
| AAFAV |  | AAFAV |  | CURR | 13 | 2 | Proportional cumulative unplanned depreciation |
| MAFAV |  | MAFAV |  | CURR | 13 | 2 | Proportional cumulative transfer of reserves |
| AUFNV |  | AUFNV |  | CURR | 13 | 2 | Proportional cum. revaluation on ordinary depreciation |
| AUFWL |  | AUFWL |  | CURR | 13 | 2 | Proportional revaluation for the year on replacement value |
| INVZL |  | INVZL |  | CURR | 13 | 2 | Proportional investment grant for the year |
| NAFAL |  | NAFAL |  | CURR | 13 | 2 | Proportional ordinary depreciation for the year |
| SAFAL |  | SAFAL |  | CURR | 13 | 2 | Proportional special depreciation for the year |
| AAFAL |  | AAFAL |  | CURR | 13 | 2 | Proportional unplanned depreciation for the year |
| MAFAL |  | MAFAL |  | CURR | 13 | 2 | Proportional transfer of reserves for the year |
| AUFNL |  | AUFNL |  | CURR | 13 | 2 | Proportional revaluation of annual ordinary dep. |
| ERLBT |  | ERLBT |  | CURR | 13 | 2 | Revenue from asset sale |
| ANUPD |  | ANUPD |  | CHAR | 1 | 0 | Indicator: Type of change to table |
| VERKO |  | VERKO_D |  | CURR | 13 | 2 | Costs from asset retirement |
| SANWV |  | SANWV |  | CURR | 13 | 2 | Prop. statistical acquisition value retired |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| AFABE | SYST | MANDT | T093 | MANDT |
| AFABE | T093C | AFAPL | T093 | AFAPL |
| AFABE | ANEA | AFABE | T093 | AFABER |
| ANLN1 | ANEA | MANDT | ANLH | MANDT |
| ANLN1 | ANEA | BUKRS | ANLH | BUKRS |
| ANLN1 | ANEA | ANLN1 | ANLH | ANLN1 |
| ANLN2 | ANEA | ANLN1 | ANLA | ANLN1 |
| ANLN2 | ANEA | ANLN2 | ANLA | ANLN2 |
| ANLN2 | ANEA | MANDT | ANLA | MANDT |
| ANLN2 | ANEA | BUKRS | ANLA | BUKRS |
| BUKRS | ANEA | MANDT | T001 | MANDT |
| BUKRS | ANEA | BUKRS | T001 | BUKRS |
| LNRAN | ANEA | MANDT | ANEP | MANDT |
| LNRAN | ANEA | AFABE | ANEP | AFABE |
| LNRAN | ANEA | BUKRS | ANEP | BUKRS |
| LNRAN | ANEA | ZUJHR | ANEP | ZUJHR |
| LNRAN | ANEA | ANLN1 | ANEP | ANLN1 |
| LNRAN | ANEA | ZUCOD | ANEP | ZUCOD |
| LNRAN | ANEA | ANLN2 | ANEP | ANLN2 |
| LNRAN | ANEA | GJAHR | ANEP | GJAHR |
| LNRAN | ANEA | LNRAN | ANEP | LNRAN |
| MANDT | ANEA | MANDT | T000 | MANDT |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/anea.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
