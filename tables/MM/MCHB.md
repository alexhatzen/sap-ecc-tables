---
table_name: MCHB
module: MM
short_description: "Batch Stocks"
source_url: https://leanx.eu/en/sap/table/mchb.html
scraped_date: 2026-07-27
field_count: 37
key_field_count: 5
fk_relationship_count: 16
---

# MCHB — Batch Stocks

## Overview
MCHB (Batch Stocks) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link MCHB to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| MATNR | Y | MATNR | MARA | CHAR | 18 | 0 | Material Number |
| WERKS | Y | WERKS_D | MARC | CHAR | 4 | 0 | Plant |
| LGORT | Y | LGORT_D | MARD | CHAR | 4 | 0 | Storage Location |
| CHARG | Y | CHARG_D | MCHA | CHAR | 10 | 0 | Batch Number |
| LVORM |  | LVOCB |  | CHAR | 1 | 0 | Deletion Flag for All Data on a Batch Stock |
| ERSDA |  | ERSDA |  | DATS | 8 | 0 | Created On |
| ERNAM |  | ERNAM |  | CHAR | 12 | 0 | Name of Person who Created the Object |
| LAEDA |  | LAEDA |  | DATS | 8 | 0 | Date of Last Change |
| AENAM |  | AENAM |  | CHAR | 12 | 0 | Name of Person Who Changed Object |
| LFGJA |  | LFGJA |  | NUMC | 4 | 0 | Fiscal Year of Current Period |
| LFMON |  | LFMON |  | NUMC | 2 | 0 | Current period (posting period) |
| SPERC |  | SPERR |  | CHAR | 1 | 0 | Physical Inventory Blocking Indicator |
| CLABS |  | LABST |  | QUAN | 13 | 3 | Valuated Unrestricted-Use Stock |
| CUMLM |  | UMLMD |  | QUAN | 13 | 3 | Stock in transfer (from one storage location to another) |
| CINSM |  | INSME |  | QUAN | 13 | 3 | Stock in Quality Inspection |
| CEINM |  | EINME |  | QUAN | 13 | 3 | Total Stock of All Restricted Batches |
| CSPEM |  | SPEME |  | QUAN | 13 | 3 | Blocked Stock |
| CRETM |  | RETME |  | QUAN | 13 | 3 | Blocked Stock Returns |
| CVMLA |  | VMLAB |  | QUAN | 13 | 3 | Valuated unrestricted-use stock in previous period |
| CVMUM |  | VMUML |  | QUAN | 13 | 3 | Stock in Transfer in Previous Period |
| CVMIN |  | VMINS |  | QUAN | 13 | 3 | Stock in Quality Inspection in Previous Period |
| CVMEI |  | VMEIN |  | QUAN | 13 | 3 | Restricted-Use Stock in Previous Period |
| CVMSP |  | VMSPE |  | QUAN | 13 | 3 | Blocked stock of previous period |
| CVMRE |  | VMRET |  | QUAN | 13 | 3 | Blocked Stock Returns in Previous Period |
| KZICL |  | KZILL |  | CHAR | 3 | 0 | Physical inventory indicator for whse stock in current year |
| KZICQ |  | KZILQ |  | CHAR | 3 | 0 | Phys. inventory ind. f. stock in qual. insp. in current year |
| KZICE |  | KZILE |  | CHAR | 3 | 0 | Physical inventory indicator for restricted-use stock |
| KZICS |  | KZILS |  | CHAR | 3 | 0 | Physical inventory indicator for blocked stock |
| KZVCL |  | KZVLL |  | CHAR | 3 | 0 | Physical inventory indicator for stock in previous year |
| KZVCQ |  | KZVLQ |  | CHAR | 3 | 0 | Phys. inventory ind. f. stock in qual. insp. in prev. period |
| KZVCE |  | KZVLE |  | CHAR | 3 | 0 | Physical inventory ind. for restricted-use stock, prev.pd |
| KZVCS |  | KZVLS |  | CHAR | 3 | 0 | Phys. inventory indicator for blocked stock in prev. period |
| HERKL |  | HERKL | T005 | CHAR | 3 | 0 | Country of origin of the material |
| CHDLL |  | DLINL |  | DATS | 8 | 0 | Date of Last Posted Count for Unrestricted-Use Stock |
| CHJIN |  | GJINV |  | NUMC | 4 | 0 | Fiscal year of current physical inventory indicator |
| CHRUE |  | CHRUE |  | CHAR | 1 | 0 | MCHBH rec. already exists for per. before last of MCHB per. |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| CHARG | MCHB | WERKS | MCHA | WERKS |
| CHARG | MCHB | CHARG | MCHA | CHARG |
| CHARG | MCHB | MANDT | MCHA | MANDT |
| CHARG | MCHB | MATNR | MCHA | MATNR |
| HERKL | MCHB | MANDT | T005 | MANDT |
| HERKL | MCHB | HERKL | T005 | LAND1 |
| LGORT | MCHB | MATNR | MARD | MATNR |
| LGORT | MCHB | WERKS | MARD | WERKS |
| LGORT | MCHB | LGORT | MARD | LGORT |
| LGORT | MCHB | MANDT | MARD | MANDT |
| MANDT | MCHB | MANDT | T000 | MANDT |
| MATNR | MCHB | MANDT | MARA | MANDT |
| MATNR | MCHB | MATNR | MARA | MATNR |
| WERKS | MCHB | MANDT | MARC | MANDT |
| WERKS | MCHB | MATNR | MARC | MATNR |
| WERKS | MCHB | WERKS | MARC | WERKS |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/mchb.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
