---
table_name: BSET
module: FI
short_description: "Tax Data Document Segment"
source_url: https://leanx.eu/en/sap/table/bset.html
scraped_date: 2026-07-27
field_count: 38
key_field_count: 5
fk_relationship_count: 16
---

# BSET — Tax Data Document Segment

## Overview
BSET (Tax Data Document Segment) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link BSET to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| BUKRS | Y | BUKRS | T001 | CHAR | 4 | 0 | Company Code |
| BELNR | Y | BELNR_D |  | CHAR | 10 | 0 | Accounting Document Number |
| GJAHR | Y | GJAHR |  | NUMC | 4 | 0 | Fiscal Year |
| BUZEI | Y | BUZEI |  | NUMC | 3 | 0 | Number of Line Item Within Accounting Document |
| MWSKZ |  | MWSKZ | T007A | CHAR | 2 | 0 | Tax on sales/purchases code |
| HKONT |  | HKONT | SKB1 | CHAR | 10 | 0 | General Ledger Account |
| TXGRP |  | TXGRP |  | NUMC | 3 | 0 | Group Indicator for Tax Line Items |
| SHKZG |  | SHKZG |  | CHAR | 1 | 0 | Debit/Credit Indicator |
| HWBAS |  | HWBAS_BSES |  | CURR | 15 | 2 | Tax Base Amount in Local Currency |
| FWBAS |  | FWBAS_BSES |  | CURR | 15 | 2 | Tax base amount in document currency |
| HWSTE |  | HWSTE |  | CURR | 13 | 2 | Tax Amount in Local Currency |
| FWSTE |  | FWSTE |  | CURR | 13 | 2 | Tax Amount in Document Currency |
| KTOSL |  | KTOSL |  | CHAR | 3 | 0 | Transaction Key |
| KNUMH |  | KNUMH |  | CHAR | 10 | 0 | Condition record number |
| STCEG |  | STCEG |  | CHAR | 20 | 0 | VAT Registration Number |
| EGBLD |  | EGBLD |  | CHAR | 3 | 0 | Country of Destination for Delivery of Goods |
| EGLLD |  | EGLLD |  | CHAR | 3 | 0 | Supplying Country for Delivery of Goods |
| TXJCD |  | TXJCD | TTXJ | CHAR | 15 | 0 | Tax Jurisdiction |
| H2STE |  | H2STE |  | CURR | 13 | 2 | Tax Amount in Local Currency 2 |
| H3STE |  | H3STE |  | CURR | 13 | 2 | Tax Amount in Local Currency 3 |
| H2BAS |  | H2BAS_BSES |  | CURR | 15 | 2 | Tax Base Amount in Local Currency 2 |
| H3BAS |  | H3BAS_BSES |  | CURR | 15 | 2 | Tax Base Amount in Local Currency 3 |
| KSCHL |  | KSCHL | T685 | CHAR | 4 | 0 | Condition Type |
| STMDT |  | STMDT_BSET |  | DATS | 8 | 0 | Date on Which the Tax Return Was Made |
| STMTI |  | STMTI_BSET |  | CHAR | 6 | 0 | Time of Program Run for the Tax Return |
| MLDDT |  | MLDDT_BSET |  | DATS | 8 | 0 | Reporting Date for Tax Report |
| KBETR |  | KBETR_TAX |  | CURR | 11 | 2 | Tax Rate |
| STBKZ |  | STBKZ_007B |  | CHAR | 1 | 0 | Posting indicator |
| LSTML |  | LAND1_STML |  | CHAR | 3 | 0 | Country for Tax Return |
| LWSTE |  | LWSTE_BSET |  | CURR | 13 | 2 | Tax Amount in Country Currency |
| LWBAS |  | LWBAS_BSET |  | CURR | 15 | 2 | Tax Base in Country Currency |
| TXDAT |  | TXDAT |  | DATS | 8 | 0 | Date for defining tax rates |
| BUPLA |  | BUPLA |  | CHAR | 4 | 0 | Business Place |
| TXJDP |  | TXJCD_DEEP |  | CHAR | 15 | 0 | Tax Jurisdiction Code - Jurisdiction for Lowest Level Tax |
| TXJLV |  | TXJCD_LEVEL |  | CHAR | 1 | 0 | Tax jurisdiction code level |
| TAXPS |  | TAX_POSNR |  | NUMC | 6 | 0 | Tax document item number |
| TXMOD |  | TAX_MOD |  | INT1 | 3 | 0 | Tax Result Has Been Modified Manually |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| BUKRS | BSET | MANDT | T001 | MANDT |
| BUKRS | BSET | BUKRS | T001 | BUKRS |
| HKONT | BSET | MANDT | SKB1 | MANDT |
| HKONT | BSET | BUKRS | SKB1 | BUKRS |
| HKONT | BSET | HKONT | SKB1 | SAKNR |
| KSCHL | T685 | KAPPL | T685 | KAPPL |
| KSCHL | BSET | KSCHL | T685 | KSCHL |
| KSCHL | T685 | MANDT | T685 | MANDT |
| KSCHL | T685 | KVEWE | T685 | KVEWE |
| MANDT | BSET | MANDT | T000 | MANDT |
| MWSKZ | BSET | MANDT | T007A | MANDT |
| MWSKZ | T005 | KALSM | T007A | KALSM |
| MWSKZ | BSET | MWSKZ | T007A | MWSKZ |
| TXJCD | BSET | MANDT | TTXJ | MANDT |
| TXJCD | T005 | KALSM | TTXJ | KALSM |
| TXJCD | BSET | TXJCD | TTXJ | TXJCD |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/bset.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
