---
table_name: ANEP
module: FI
short_description: "Asset Line Items"
source_url: https://leanx.eu/en/sap/table/anep.html
scraped_date: 2026-07-27
field_count: 24
key_field_count: 9
fk_relationship_count: 30
---

# ANEP — Asset Line Items

## Overview
ANEP (Asset Line Items) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link ANEP to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| BUKRS | Y | BUKRS | T001 | CHAR | 4 | 0 | Company Code |
| ANLN1 | Y | ANLN1 | ANLH | CHAR | 12 | 0 | Main Asset Number |
| ANLN2 | Y | ANLN2 | ANLA | CHAR | 4 | 0 | Asset Subnumber |
| GJAHR | Y | GJAHR |  | NUMC | 4 | 0 | Fiscal Year |
| LNRAN | Y | LNRAN | ANEK | NUMC | 5 | 0 | Sequence number of asset line items in fiscal year |
| AFABE | Y | AFABE_D | ANLB | NUMC | 2 | 0 | Real depreciation area |
| ZUJHR | Y | DZUJHR |  | NUMC | 4 | 0 | Asset acquisition year (currently not used) |
| ZUCOD | Y | DZUCOD |  | NUMC | 4 | 0 | Sub-classification of asset acquisitions(currently not used) |
| PERAF |  | PERAF |  | NUMC | 3 | 0 | Depreciation calculation period |
| BELNR |  | BELNR_D |  | CHAR | 10 | 0 | Accounting Document Number |
| BUZEI |  | BUZEI |  | NUMC | 3 | 0 | Number of Line Item Within Accounting Document |
| BZDAT |  | BZDAT |  | DATS | 8 | 0 | Asset value date |
| BWASL |  | BWASL | TABW | CHAR | 3 | 0 | Asset Transaction Type |
| XAFAR |  | XAFAR |  | NUMC | 1 | 0 | Indicator: Errors in depreciation |
| ANBTR |  | ANBTR |  | CURR | 13 | 2 | Amount posted |
| NAFAB |  | NAFAB |  | CURR | 13 | 2 | Ordinary depreciation on transactions |
| SAFAB |  | SAFAB |  | CURR | 13 | 2 | Special depreciation on transactions |
| ZINSB |  | DZINSB |  | CURR | 13 | 2 | Interest on transaction |
| XANTW |  | XANTW |  | CHAR | 1 | 0 | Indicator: Proportional values posted automatically |
| XAWBT |  | XAWBT |  | CHAR | 1 | 0 | Indicator: Different posting amount entered |
| LNSAN |  | LNSAN |  | NUMC | 5 | 0 | Sequence number of reversed asset line items |
| ANUPD |  | ANUPD |  | CHAR | 1 | 0 | Indicator: Type of change to table |
| AUGLN |  | AM_AUGLN | ANEK | NUMC | 5 | 0 | Current number of the clearing asset line item |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| AFABE | ANEP | MANDT | ANLB | MANDT |
| AFABE | ANEP | BUKRS | ANLB | BUKRS |
| AFABE | ANEP | ANLN1 | ANLB | ANLN1 |
| AFABE | ANEP | ANLN2 | ANLB | ANLN2 |
| AFABE | ANEP | AFABE | ANLB | AFABE |
| AFABE | * |  | ANLB | BDATU |
| ANLN1 | ANEP | MANDT | ANLH | MANDT |
| ANLN1 | ANEP | BUKRS | ANLH | BUKRS |
| ANLN1 | ANEP | ANLN1 | ANLH | ANLN1 |
| ANLN2 | ANEP | MANDT | ANLA | MANDT |
| ANLN2 | ANEP | BUKRS | ANLA | BUKRS |
| ANLN2 | ANEP | ANLN1 | ANLA | ANLN1 |
| ANLN2 | ANEP | ANLN2 | ANLA | ANLN2 |
| AUGLN | ANEP | MANDT | ANEK | MANDT |
| AUGLN | ANEP | BUKRS | ANEK | BUKRS |
| AUGLN | ANEP | ANLN1 | ANEK | ANLN1 |
| AUGLN | ANEP | ANLN2 | ANEK | ANLN2 |
| AUGLN | ANEP | ZUJHR | ANEK | GJAHR |
| AUGLN | ANEP | AUGLN | ANEK | LNRAN |
| BUKRS | ANEP | BUKRS | T001 | BUKRS |
| BUKRS | ANEP | MANDT | T001 | MANDT |
| BWASL | ANEP | MANDT | TABW | MANDT |
| BWASL | ANEP | BWASL | TABW | BWASL |
| LNRAN | ANEP | LNRAN | ANEK | LNRAN |
| LNRAN | ANEP | MANDT | ANEK | MANDT |
| LNRAN | ANEP | BUKRS | ANEK | BUKRS |
| LNRAN | ANEP | ANLN1 | ANEK | ANLN1 |
| LNRAN | ANEP | ANLN2 | ANEK | ANLN2 |
| LNRAN | ANEP | GJAHR | ANEK | GJAHR |
| MANDT | ANEP | MANDT | T000 | MANDT |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/anep.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
