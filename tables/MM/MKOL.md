---
table_name: MKOL
module: MM
short_description: "Special Stocks from Vendor"
source_url: https://leanx.eu/en/sap/table/mkol.html
scraped_date: 2026-07-27
field_count: 36
key_field_count: 7
fk_relationship_count: 18
---

# MKOL — Special Stocks from Vendor

## Overview
MKOL (Special Stocks from Vendor) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link MKOL to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| MATNR | Y | MATNR | MARA | CHAR | 18 | 0 | Material Number |
| WERKS | Y | WERKS_D | MARC | CHAR | 4 | 0 | Plant |
| LGORT | Y | LGORT_D | MARD | CHAR | 4 | 0 | Storage Location |
| CHARG | Y | CHARG_D | MCHA | CHAR | 10 | 0 | Batch Number |
| SOBKZ | Y | SOBKZ | T148 | CHAR | 1 | 0 | Special Stock Indicator |
| LIFNR | Y | LIFNR | LFA1 | CHAR | 10 | 0 | Account Number of Vendor or Creditor |
| LVORM |  | LVOKL |  | CHAR | 1 | 0 | Deletion Flag for All Data on a Consignment Stock |
| ERSDA |  | ERSDA |  | DATS | 8 | 0 | Created On |
| ERNAM |  | ERNAM |  | CHAR | 12 | 0 | Name of Person who Created the Object |
| AENAM |  | AENAM |  | CHAR | 12 | 0 | Name of Person Who Changed Object |
| LAEDA |  | LAEDA |  | DATS | 8 | 0 | Date of Last Change |
| LFGJA |  | LFGJA |  | NUMC | 4 | 0 | Fiscal Year of Current Period |
| LFMON |  | LFMON |  | NUMC | 2 | 0 | Current period (posting period) |
| SPERS |  | SPERR |  | CHAR | 1 | 0 | Physical Inventory Blocking Indicator |
| SLABS |  | KLABS |  | QUAN | 13 | 3 | Unrestricted-Use Consignment Stock |
| SINSM |  | KINSM |  | QUAN | 13 | 3 | Consignment Stock in Quality Inspection |
| SEINM |  | KEINM |  | QUAN | 13 | 3 | Restricted-Use Consignment Stock |
| SSPEM |  | KSPEM |  | QUAN | 13 | 3 | Blocked Consignment Stock |
| SVMLA |  | KVLAB |  | QUAN | 13 | 3 | Unrestricted-use consignment stock, previous period |
| SVMIN |  | KVINS |  | QUAN | 13 | 3 | Consignment stock in quality inspection, previous period |
| SVMEI |  | KVEIN |  | QUAN | 13 | 3 | Restricted-use consignment stock in the previous period |
| SVMSP |  | KVSPE |  | QUAN | 13 | 3 | Blocked consignment stock, previous period |
| KZISL |  | KZILL |  | CHAR | 3 | 0 | Physical inventory indicator for whse stock in current year |
| KZISQ |  | KZILQ |  | CHAR | 3 | 0 | Phys. inventory ind. f. stock in qual. insp. in current year |
| KZISE |  | KZILE |  | CHAR | 3 | 0 | Physical inventory indicator for restricted-use stock |
| KZISS |  | KZILS |  | CHAR | 3 | 0 | Physical inventory indicator for blocked stock |
| KZVSL |  | KZVLL |  | CHAR | 3 | 0 | Physical inventory indicator for stock in previous year |
| KZVSQ |  | KZVLQ |  | CHAR | 3 | 0 | Phys. inventory ind. f. stock in qual. insp. in prev. period |
| KZVSE |  | KZVLE |  | CHAR | 3 | 0 | Physical inventory ind. for restricted-use stock, prev.pd |
| KZVSS |  | KZVLS |  | CHAR | 3 | 0 | Phys. inventory indicator for blocked stock in prev. period |
| MMENG |  | MMENG |  | QUAN | 13 | 3 | Minimum order quantity |
| AMENG |  | AMENG |  | QUAN | 13 | 3 | Replenishment quantity |
| KODLL |  | DLINL |  | DATS | 8 | 0 | Date of Last Posted Count for Unrestricted-Use Stock |
| KOJIN |  | GJINV |  | NUMC | 4 | 0 | Fiscal year of current physical inventory indicator |
| KORUE |  | SBRUE |  | CHAR | 1 | 0 | MxxxH rec. already exists for per. before last of Mxxx per. |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| CHARG | MKOL | MANDT | MCHA | MANDT |
| CHARG | MKOL | MATNR | MCHA | MATNR |
| CHARG | MKOL | WERKS | MCHA | WERKS |
| CHARG | MKOL | CHARG | MCHA | CHARG |
| LGORT | MKOL | MANDT | MARD | MANDT |
| LGORT | MKOL | MATNR | MARD | MATNR |
| LGORT | MKOL | WERKS | MARD | WERKS |
| LGORT | MKOL | LGORT | MARD | LGORT |
| LIFNR | MKOL | MANDT | LFA1 | MANDT |
| LIFNR | MKOL | LIFNR | LFA1 | LIFNR |
| MANDT | MKOL | MANDT | T000 | MANDT |
| MATNR | MKOL | MANDT | MARA | MANDT |
| MATNR | MKOL | MATNR | MARA | MATNR |
| SOBKZ | MKOL | MANDT | T148 | MANDT |
| SOBKZ | MKOL | SOBKZ | T148 | SOBKZ |
| WERKS | MKOL | WERKS | MARC | WERKS |
| WERKS | MKOL | MANDT | MARC | MANDT |
| WERKS | MKOL | MATNR | MARC | MATNR |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/mkol.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
