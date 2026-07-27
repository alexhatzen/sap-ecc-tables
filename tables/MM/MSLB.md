---
table_name: MSLB
module: MM
short_description: "Special Stocks with Vendor"
source_url: https://leanx.eu/en/sap/table/mslb.html
scraped_date: 2026-07-27
field_count: 26
key_field_count: 6
fk_relationship_count: 14
---

# MSLB — Special Stocks with Vendor

## Overview
MSLB (Special Stocks with Vendor) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link MSLB to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| MATNR | Y | MATNR | MARA | CHAR | 18 | 0 | Material Number |
| WERKS | Y | WERKS_D | MARC | CHAR | 4 | 0 | Plant |
| CHARG | Y | CHARG_D | MCHA | CHAR | 10 | 0 | Batch Number |
| SOBKZ | Y | SOBKZ | T148 | CHAR | 1 | 0 | Special Stock Indicator |
| LIFNR | Y | LIFNR | LFA1 | CHAR | 10 | 0 | Account Number of Vendor or Creditor |
| LFGJA |  | LFGJA |  | NUMC | 4 | 0 | Fiscal Year of Current Period |
| LFMON |  | LFMON |  | NUMC | 2 | 0 | Current period (posting period) |
| LBSPR |  | SPERR |  | CHAR | 1 | 0 | Physical Inventory Blocking Indicator |
| LBLAB |  | LABST |  | QUAN | 13 | 3 | Valuated Unrestricted-Use Stock |
| LBINS |  | INSME |  | QUAN | 13 | 3 | Stock in Quality Inspection |
| LBVLA |  | VMLAB |  | QUAN | 13 | 3 | Valuated unrestricted-use stock in previous period |
| LBVIN |  | VMINS |  | QUAN | 13 | 3 | Stock in Quality Inspection in Previous Period |
| LBILL |  | KZILL |  | CHAR | 3 | 0 | Physical inventory indicator for whse stock in current year |
| LBILQ |  | KZILQ |  | CHAR | 3 | 0 | Phys. inventory ind. f. stock in qual. insp. in current year |
| LBVLL |  | KZVLL |  | CHAR | 3 | 0 | Physical inventory indicator for stock in previous year |
| LBVLQ |  | KZVLQ |  | CHAR | 3 | 0 | Phys. inventory ind. f. stock in qual. insp. in prev. period |
| LBFLL |  | KZFLL |  | CHAR | 3 | 0 | Physical inventory indicator for stock in following year |
| LBFLQ |  | KZFLQ |  | CHAR | 3 | 0 | Physical inventory indicator, quality insp.stck, follow.yr. |
| LBDLL |  | DLINL |  | DATS | 8 | 0 | Date of Last Posted Count for Unrestricted-Use Stock |
| LBEIN |  | EINME |  | QUAN | 13 | 3 | Total Stock of All Restricted Batches |
| LBVEI |  | VMEIN |  | QUAN | 13 | 3 | Restricted-Use Stock in Previous Period |
| ERSDA |  | ERSDA |  | DATS | 8 | 0 | Created On |
| LBJIN |  | GJINV |  | NUMC | 4 | 0 | Fiscal year of current physical inventory indicator |
| LBRUE |  | SBRUE |  | CHAR | 1 | 0 | MxxxH rec. already exists for per. before last of Mxxx per. |
| LBUML |  | UMLME_O |  | QUAN | 13 | 3 | Stock in Transfer for Subcontracting (Plant to Plant) |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| CHARG | MSLB | MANDT | MCHA | MANDT |
| CHARG | MSLB | MATNR | MCHA | MATNR |
| CHARG | MSLB | WERKS | MCHA | WERKS |
| CHARG | MSLB | CHARG | MCHA | CHARG |
| LIFNR | MSLB | MANDT | LFA1 | MANDT |
| LIFNR | MSLB | LIFNR | LFA1 | LIFNR |
| MANDT | MSLB | MANDT | T000 | MANDT |
| MATNR | MSLB | MANDT | MARA | MANDT |
| MATNR | MSLB | MATNR | MARA | MATNR |
| SOBKZ | MSLB | MANDT | T148 | MANDT |
| SOBKZ | MSLB | SOBKZ | T148 | SOBKZ |
| WERKS | MSLB | WERKS | MARC | WERKS |
| WERKS | MSLB | MANDT | MARC | MANDT |
| WERKS | MSLB | MATNR | MARC | MATNR |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/mslb.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
