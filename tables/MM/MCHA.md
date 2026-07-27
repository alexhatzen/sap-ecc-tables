---
table_name: MCHA
module: MM
short_description: "Batches"
source_url: https://leanx.eu/en/sap/table/mcha.html
scraped_date: 2026-07-27
field_count: 36
key_field_count: 4
fk_relationship_count: 33
---

# MCHA — Batches

## Overview
MCHA (Batches) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link MCHA to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| MATNR | Y | MATNR | MARA | CHAR | 18 | 0 | Material Number |
| WERKS | Y | WERKS_D | MARC | CHAR | 4 | 0 | Plant |
| CHARG | Y | CHARG_D | MCH1 | CHAR | 10 | 0 | Batch Number |
| LVORM |  | LVOCA |  | CHAR | 1 | 0 | Deletion Flag for All Data on a Batch at a Plant |
| ERSDA |  | ERSDA |  | DATS | 8 | 0 | Created On |
| ERNAM |  | ERNAM |  | CHAR | 12 | 0 | Name of Person who Created the Object |
| AENAM |  | AENAM |  | CHAR | 12 | 0 | Name of Person Who Changed Object |
| LAEDA |  | LAEDA |  | DATS | 8 | 0 | Date of Last Change |
| VERAB |  | VERAB |  | DATS | 8 | 0 | Availability date |
| VFDAT |  | VFDAT |  | DATS | 8 | 0 | Shelf Life Expiration or Best-Before Date |
| ZUSCH |  | DZUSCH |  | CHAR | 1 | 0 | Batch status key |
| ZUSTD |  | DZUSTD |  | CHAR | 1 | 0 | Batch in Restricted-Use Stock |
| ZAEDT |  | DZAEDT |  | DATS | 8 | 0 | Date of last status change |
| LIFNR |  | ELIFN | LFA1 | CHAR | 10 | 0 | Vendor Account Number |
| LICHA |  | LICHN |  | CHAR | 15 | 0 | Vendor Batch Number |
| VLCHA |  | VLCHN | MCHA | CHAR | 10 | 0 | Original batch number (deactivated) |
| VLWRK |  | VLWRK | MARC | CHAR | 4 | 0 | Original plant (deactivated) |
| VLMAT |  | VLMAT | MARA | CHAR | 18 | 0 | Original material (deactivated) |
| BWTAR |  | BWTAR_D | MBEW | CHAR | 10 | 0 | Valuation Type |
| CHAME |  | CHAME | T006 | UNIT | 3 | 0 | Unit of issue for batch (deactivated) |
| LWEDT |  | LWEDT |  | DATS | 8 | 0 | Date of last goods receipt |
| FVDT1 |  | FVDAT |  | DATS | 8 | 0 | Date for unrestricted use |
| FVDT2 |  | FVDAT |  | DATS | 8 | 0 | Date for unrestricted use |
| FVDT3 |  | FVDAT |  | DATS | 8 | 0 | Date for unrestricted use |
| FVDT4 |  | FVDAT |  | DATS | 8 | 0 | Date for unrestricted use |
| FVDT5 |  | FVDAT |  | DATS | 8 | 0 | Date for unrestricted use |
| FVDT6 |  | FVDAT |  | DATS | 8 | 0 | Date for unrestricted use |
| HERKL |  | HERKL | T005 | CHAR | 3 | 0 | Country of origin of the material |
| HERKR |  | HERKR | T005S | CHAR | 3 | 0 | Region of origin of material (non-preferential origin) |
| MTVER |  | MTVER | TVFM | CHAR | 4 | 0 | Export/import material group |
| QNDAT |  | QNPDAT |  | DATS | 8 | 0 | Next Inspection Date |
| HSDAT |  | HSDAT |  | DATS | 8 | 0 | Date of Manufacture |
| CUOBJ_BM |  | CUOBJ_BM |  | NUMC | 18 | 0 | Internal object no.: Batch classification |
| DEACT_BM |  | DEACT_BM |  | CHAR | 1 | 0 | Batch is no longer active |
| BATCH_TYPE |  | BATCH_TYPE |  | CHAR | 1 | 0 | Type of Batch |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| BWTAR | MCHA | MANDT | MBEW | MANDT |
| BWTAR | MCHA | MATNR | MBEW | MATNR |
| BWTAR | T001W | BWKEY | MBEW | BWKEY |
| BWTAR | MCHA | BWTAR | MBEW | BWTAR |
| CHAME | MCHA | MANDT | T006 | MANDT |
| CHAME | MCHA | CHAME | T006 | MSEHI |
| CHARG | MCHA | MANDT | MCH1 | MANDT |
| CHARG | MCHA | MATNR | MCH1 | MATNR |
| CHARG | MCHA | CHARG | MCH1 | CHARG |
| HERKL | MCHA | MANDT | T005 | MANDT |
| HERKL | MCHA | HERKL | T005 | LAND1 |
| HERKR | MCHA | HERKL | T005S | LAND1 |
| HERKR | MCHA | HERKR | T005S | BLAND |
| HERKR | MCHA | MANDT | T005S | MANDT |
| LIFNR | MCHA | MANDT | LFA1 | MANDT |
| LIFNR | MCHA | LIFNR | LFA1 | LIFNR |
| MANDT | MCHA | MANDT | T000 | MANDT |
| MATNR | MCHA | MANDT | MARA | MANDT |
| MATNR | MCHA | MATNR | MARA | MATNR |
| MTVER | MCHA | MTVER | TVFM | MTVER |
| MTVER | MCHA | MANDT | TVFM | MANDT |
| VLCHA | MCHA | VLCHA | MCHA | CHARG |
| VLCHA | MCHA | MANDT | MCHA | MANDT |
| VLCHA | MCHA | VLMAT | MCHA | MATNR |
| VLCHA | MCHA | VLWRK | MCHA | WERKS |
| VLMAT | MCHA | MANDT | MARA | MANDT |
| VLMAT | MCHA | VLMAT | MARA | MATNR |
| VLWRK | MCHA | MANDT | MARC | MANDT |
| VLWRK | MCHA | VLMAT | MARC | MATNR |
| VLWRK | MCHA | VLWRK | MARC | WERKS |
| WERKS | MCHA | WERKS | MARC | WERKS |
| WERKS | MCHA | MANDT | MARC | MANDT |
| WERKS | MCHA | MATNR | MARC | MATNR |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/mcha.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
