---
table_name: VBPA
module: SD
short_description: "Sales Document: Partner"
source_url: https://leanx.eu/en/sap/table/vbpa.html
scraped_date: 2026-07-27
field_count: 25
key_field_count: 4
fk_relationship_count: 22
---

# VBPA — Sales Document: Partner

## Overview
VBPA (Sales Document: Partner) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link VBPA to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| VBELN | Y | VBELN | VBUK | CHAR | 10 | 0 | Sales and Distribution Document Number |
| POSNR | Y | POSNR | VBUP | NUMC | 6 | 0 | Item number of the SD document |
| PARVW | Y | PARVW | TPAR | CHAR | 2 | 0 | Partner Function |
| KUNNR |  | KUNNR | KNA1 | CHAR | 10 | 0 | Customer Number |
| LIFNR |  | LIFNR | LFA1 | CHAR | 10 | 0 | Account Number of Vendor or Creditor |
| PERNR |  | PERNR_D |  | NUMC | 8 | 0 | Personnel Number |
| PARNR |  | PARNR |  | NUMC | 10 | 0 | Number of contact person |
| ADRNR |  | ADRNR |  | CHAR | 10 | 0 | Address |
| ABLAD |  | ABLAD |  | CHAR | 25 | 0 | Unloading Point |
| LAND1 |  | LAND1 | T005 | CHAR | 3 | 0 | Country Key |
| ADRDA |  | ADRDA |  | CHAR | 1 | 0 | Address indicator |
| XCPDK |  | XCPDK |  | CHAR | 1 | 0 | Indicator: Is the account a one-time account? |
| HITYP |  | HITYP_KH | THIT | CHAR | 1 | 0 | Customer hierarchy type |
| PRFRE |  | PRFRE |  | CHAR | 1 | 0 | Relevant for price determination ID |
| BOKRE |  | BOKRE |  | CHAR | 1 | 0 | Indicator: Customer Is Rebate-Relevant |
| HISTUNR |  | HISTUNR |  | NUMC | 2 | 0 | Level number within hierarchy |
| KNREF |  | KNREF |  | CHAR | 30 | 0 | Customer description of partner (plant, storage location) |
| LZONE |  | LZONE |  | CHAR | 10 | 0 | Transportation zone to or from which the goods are delivered |
| HZUOR |  | HZUOR |  | NUMC | 2 | 0 | Assignment to Hierarchy |
| STCEG |  | STCEG |  | CHAR | 20 | 0 | VAT Registration Number |
| PARVW_FF |  | PARTNER_FF |  | CHAR | 1 | 0 | Indicator 'further partners in this function' (VBPA2) |
| ADRNP |  | AD_PERSNUM | ADRP | CHAR | 10 | 0 | Person number |
| KALE |  | KALE |  | CHAR | 1 | 0 | Maintain appointments in calendar |
| OIPBL |  | OIF_PBLNRP | OIFSPBL | CHAR | 10 | 0 | Business location identifier (IS-Oil MRN) |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| ADRNP | VBPA | MANDT | ADRP | CLIENT |
| ADRNP | VBPA | ADRNP | ADRP | PERSNUMBER |
| ADRNP | * |  | ADRP | DATE_FROM |
| ADRNP | * |  | ADRP | NATION |
| HITYP | VBPA | MANDT | THIT | MANDT |
| HITYP | VBPA | HITYP | THIT | HITYP |
| KUNNR | VBPA | MANDT | KNA1 | MANDT |
| KUNNR | VBPA | KUNNR | KNA1 | KUNNR |
| LAND1 | VBPA | MANDT | T005 | MANDT |
| LAND1 | VBPA | LAND1 | T005 | LAND1 |
| LIFNR | VBPA | MANDT | LFA1 | MANDT |
| LIFNR | VBPA | LIFNR | LFA1 | LIFNR |
| MANDT | VBPA | MANDT | T000 | MANDT |
| OIPBL | VBPA | MANDT | OIFSPBL | MANDT |
| OIPBL | VBPA | OIPBL | OIFSPBL | PBLNR |
| PARVW | VBPA | PARVW | TPAR | PARVW |
| PARVW | VBPA | MANDT | TPAR | MANDT |
| POSNR | VBPA | MANDT | VBUP | MANDT |
| POSNR | VBPA | VBELN | VBUP | VBELN |
| POSNR | VBPA | POSNR | VBUP | POSNR |
| VBELN | VBPA | MANDT | VBUK | MANDT |
| VBELN | VBPA | VBELN | VBUK | VBELN |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/vbpa.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
