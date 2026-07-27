---
table_name: MBEWH
module: MM
short_description: "Material Valuation: History"
source_url: https://leanx.eu/en/sap/table/mbewh.html
scraped_date: 2026-07-27
field_count: 15
key_field_count: 6
fk_relationship_count: 2
---

# MBEWH — Material Valuation: History

## Overview
MBEWH (Material Valuation: History) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link MBEWH to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT |  | CLNT | 3 | 0 | Client |
| MATNR | Y | MATNR |  | CHAR | 18 | 0 | Material Number |
| BWKEY | Y | BWKEY | T001K | CHAR | 4 | 0 | Valuation Area |
| BWTAR | Y | BWTAR_D |  | CHAR | 10 | 0 | Valuation Type |
| LFGJA | Y | LFGJA |  | NUMC | 4 | 0 | Fiscal Year of Current Period |
| LFMON | Y | LFMON |  | NUMC | 2 | 0 | Current period (posting period) |
| LBKUM |  | LBKUM |  | QUAN | 13 | 3 | Total Valuated Stock |
| SALK3 |  | SALK3 |  | CURR | 13 | 2 | Value of Total Valuated Stock |
| VPRSV |  | VPRSV |  | CHAR | 1 | 0 | Price control indicator |
| VERPR |  | VERPR |  | CURR | 11 | 2 | Moving Average Price/Periodic Unit Price |
| STPRS |  | STPRS |  | CURR | 11 | 2 | Standard price |
| PEINH |  | PEINH |  | DEC | 5 | 0 | Price Unit |
| BKLAS |  | BKLAS |  | CHAR | 4 | 0 | Valuation Class |
| SALKV |  | SALKV |  | CURR | 13 | 2 | Value based on moving average price (only with price ctrl S) |
| VKSAL |  | VKSAL |  | CURR | 13 | 2 | Value of Total Valuated Stock at Sales Price |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| BWKEY | MBEWH | MANDT | T001K | MANDT |
| BWKEY | MBEWH | BWKEY | T001K | BWKEY |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/mbewh.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
