---
table_name: MARM
module: MM
short_description: "Units of Measure for Material"
source_url: https://leanx.eu/en/sap/table/marm.html
scraped_date: 2026-07-27
field_count: 30
key_field_count: 3
fk_relationship_count: 18
---

# MARM — Units of Measure for Material

## Overview
MARM (Units of Measure for Material) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link MARM to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| MATNR | Y | MATNR | MARA | CHAR | 18 | 0 | Material Number |
| MEINH | Y | LRMEI | T006 | UNIT | 3 | 0 | Alternative Unit of Measure for Stockkeeping Unit |
| UMREZ |  | UMREZ |  | DEC | 5 | 0 | Numerator for Conversion to Base Units of Measure |
| UMREN |  | UMREN |  | DEC | 5 | 0 | Denominator for conversion to base units of measure |
| EANNR |  | EANNR |  | CHAR | 13 | 0 | European Article Number (EAN) - obsolete!!!!! |
| EAN11 |  | EAN11 |  | CHAR | 18 | 0 | International Article Number (EAN/UPC) |
| NUMTP |  | NUMTP | TNTP | CHAR | 2 | 0 | Category of International Article Number (EAN) |
| LAENG |  | LAENG |  | QUAN | 13 | 3 | Length |
| BREIT |  | BREIT |  | QUAN | 13 | 3 | Width |
| HOEHE |  | HOEHE |  | QUAN | 13 | 3 | Height |
| MEABM |  | MEABM | T006 | UNIT | 3 | 0 | Unit of Dimension for Length/Width/Height |
| VOLUM |  | VOLUM |  | QUAN | 13 | 3 | Volume |
| VOLEH |  | VOLEH | T006 | UNIT | 3 | 0 | Volume unit |
| BRGEW |  | BRGEW |  | QUAN | 13 | 3 | Gross Weight |
| GEWEI |  | GEWEI | T006 | UNIT | 3 | 0 | Weight Unit |
| MESUB |  | MESUB | T006 | UNIT | 3 | 0 | Lower-Level Unit of Measure in a Packing Hierarchy |
| ATINN |  | ATINN |  | NUMC | 10 | 0 | Internal characteristic |
| MESRT |  | MESRT |  | NUMC | 2 | 0 | Unit of measure sort number |
| XFHDW |  | XFHDW |  | CHAR | 1 | 0 | Leading batch-specific unit of measure |
| XBEWW |  | XBEWW |  | CHAR | 1 | 0 | Valuation based on the batch-specific unit of measure |
| KZWSO |  | KZWSO |  | CHAR | 1 | 0 | Units of measure usage |
| MSEHI |  | MSEHI_WS | TCHW2 | UNIT | 3 | 0 | Unit of Measurement of Characteristic |
| BFLME_MARM |  | BFLME |  | CHAR | 1 | 0 | Generic Material with Logistical Variants |
| GTIN_VARIANT |  | GTIN_VARIANT |  | CHAR | 2 | 0 | Global Trade Item Number Variant |
| NEST_FTR |  | CIFNESTFTR |  | DEC | 3 | 0 | Remaining Volume after Nesting (in Percentage) |
| MAX_STACK |  | CIFMXSTACK |  | INT1 | 3 | 0 | Maximum Stacking Factor |
| CAPAUSE |  | CIFCAPAUSE |  | DEC | 15 | 3 | Capacity Usage |
| TY2TQ |  | DE_EWMTY2TQ |  | CHAR | 1 | 0 | EWM-CW: Category of Unit of Measure |
| /CWM/TY2TQ |  | /CWM/TY2TQ |  | CHAR | 1 | 0 | Type of Parallel Unit of Measure |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| GEWEI | MARM | MANDT | T006 | MANDT |
| GEWEI | MARM | GEWEI | T006 | MSEHI |
| MANDT | MARM | MANDT | T000 | MANDT |
| MATNR | MARM | MANDT | MARA | MANDT |
| MATNR | MARM | MATNR | MARA | MATNR |
| MEABM | MARM | MEABM | T006 | MSEHI |
| MEABM | MARM | MANDT | T006 | MANDT |
| MEINH | MARM | MANDT | T006 | MANDT |
| MEINH | MARM | MEINH | T006 | MSEHI |
| MESUB | MARM | MANDT | T006 | MANDT |
| MESUB | MARM | MESUB | T006 | MSEHI |
| MSEHI | MARM | MANDT | TCHW2 | MANDT |
| MSEHI | MARM | MSEHI | TCHW2 | MSEHI |
| MSEHI | * |  | TCHW2 | XUMKQ |
| NUMTP | MARM | MANDT | TNTP | MANDT |
| NUMTP | MARM | NUMTP | TNTP | NUMTP |
| VOLEH | MARM | MANDT | T006 | MANDT |
| VOLEH | MARM | VOLEH | T006 | MSEHI |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/marm.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
