---
table_name: GLT0
module: FI
short_description: "G/L account master record transaction figures"
source_url: https://leanx.eu/en/sap/table/glt0.html
scraped_date: 2026-07-27
field_count: 63
key_field_count: 11
fk_relationship_count: 14
---

# GLT0 — G/L account master record transaction figures

## Overview
GLT0 (G/L account master record transaction figures) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link GLT0 to other SAP tables.

To know if clasical general ledger accounting is active in the SAP system check table FAGL_ACTIVEC

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| RCLNT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| RLDNR | Y | RLDNR | T881 | CHAR | 2 | 0 | Ledger |
| RRCTY | Y | RRCTY |  | CHAR | 1 | 0 | Record Type |
| RVERS | Y | RVERS | T894 | CHAR | 3 | 0 | Version |
| BUKRS | Y | BUKRS | T001 | CHAR | 4 | 0 | Company Code |
| RYEAR | Y | GJAHR |  | NUMC | 4 | 0 | Fiscal Year |
| RACCT | Y | RACCT |  | CHAR | 10 | 0 | Account Number |
| RBUSA | Y | GSBER | TGSB | CHAR | 4 | 0 | Business Area |
| RTCUR | Y | RTCUR | TCURC | CUKY | 5 | 0 | Currency Key |
| DRCRK | Y | SHKZG |  | CHAR | 1 | 0 | Debit/Credit Indicator |
| RPMAX | Y | RPMAX |  | NUMC | 3 | 0 | Period |
| TSLVT |  | TSLVT |  | CURR | 15 | 2 | Balance carried forward in transaction currency |
| TSL01 |  | TSLXX |  | CURR | 15 | 2 | Total transactions of the period in transaction currency |
| TSL02 |  | TSLXX |  | CURR | 15 | 2 | Total transactions of the period in transaction currency |
| TSL03 |  | TSLXX |  | CURR | 15 | 2 | Total transactions of the period in transaction currency |
| TSL04 |  | TSLXX |  | CURR | 15 | 2 | Total transactions of the period in transaction currency |
| TSL05 |  | TSLXX |  | CURR | 15 | 2 | Total transactions of the period in transaction currency |
| TSL06 |  | TSLXX |  | CURR | 15 | 2 | Total transactions of the period in transaction currency |
| TSL07 |  | TSLXX |  | CURR | 15 | 2 | Total transactions of the period in transaction currency |
| TSL08 |  | TSLXX |  | CURR | 15 | 2 | Total transactions of the period in transaction currency |
| TSL09 |  | TSLXX |  | CURR | 15 | 2 | Total transactions of the period in transaction currency |
| TSL10 |  | TSLXX |  | CURR | 15 | 2 | Total transactions of the period in transaction currency |
| TSL11 |  | TSLXX |  | CURR | 15 | 2 | Total transactions of the period in transaction currency |
| TSL12 |  | TSLXX |  | CURR | 15 | 2 | Total transactions of the period in transaction currency |
| TSL13 |  | TSLXX |  | CURR | 15 | 2 | Total transactions of the period in transaction currency |
| TSL14 |  | TSLXX |  | CURR | 15 | 2 | Total transactions of the period in transaction currency |
| TSL15 |  | TSLXX |  | CURR | 15 | 2 | Total transactions of the period in transaction currency |
| TSL16 |  | TSLXX |  | CURR | 15 | 2 | Total transactions of the period in transaction currency |
| HSLVT |  | HSLVT |  | CURR | 15 | 2 | Balance carried forward in local currency (currency 2) |
| HSL01 |  | HSLXX |  | CURR | 15 | 2 | Total transactions in the period in local currency (curr 2) |
| HSL02 |  | HSLXX |  | CURR | 15 | 2 | Total transactions in the period in local currency (curr 2) |
| HSL03 |  | HSLXX |  | CURR | 15 | 2 | Total transactions in the period in local currency (curr 2) |
| HSL04 |  | HSLXX |  | CURR | 15 | 2 | Total transactions in the period in local currency (curr 2) |
| HSL05 |  | HSLXX |  | CURR | 15 | 2 | Total transactions in the period in local currency (curr 2) |
| HSL06 |  | HSLXX |  | CURR | 15 | 2 | Total transactions in the period in local currency (curr 2) |
| HSL07 |  | HSLXX |  | CURR | 15 | 2 | Total transactions in the period in local currency (curr 2) |
| HSL08 |  | HSLXX |  | CURR | 15 | 2 | Total transactions in the period in local currency (curr 2) |
| HSL09 |  | HSLXX |  | CURR | 15 | 2 | Total transactions in the period in local currency (curr 2) |
| HSL10 |  | HSLXX |  | CURR | 15 | 2 | Total transactions in the period in local currency (curr 2) |
| HSL11 |  | HSLXX |  | CURR | 15 | 2 | Total transactions in the period in local currency (curr 2) |
| HSL12 |  | HSLXX |  | CURR | 15 | 2 | Total transactions in the period in local currency (curr 2) |
| HSL13 |  | HSLXX |  | CURR | 15 | 2 | Total transactions in the period in local currency (curr 2) |
| HSL14 |  | HSLXX |  | CURR | 15 | 2 | Total transactions in the period in local currency (curr 2) |
| HSL15 |  | HSLXX |  | CURR | 15 | 2 | Total transactions in the period in local currency (curr 2) |
| HSL16 |  | HSLXX |  | CURR | 15 | 2 | Total transactions in the period in local currency (curr 2) |
| CSPRED |  | CSPRED | T821S | CHAR | 4 | 0 | Distribution key for currency amounts |
| KSLVT |  | KSLVT |  | CURR | 15 | 2 | Balance carried forward in group currency (currency 3) |
| KSL01 |  | KSLXX |  | CURR | 15 | 2 | Total transactions in the period in group currency (curr 3) |
| KSL02 |  | KSLXX |  | CURR | 15 | 2 | Total transactions in the period in group currency (curr 3) |
| KSL03 |  | KSLXX |  | CURR | 15 | 2 | Total transactions in the period in group currency (curr 3) |
| KSL04 |  | KSLXX |  | CURR | 15 | 2 | Total transactions in the period in group currency (curr 3) |
| KSL05 |  | KSLXX |  | CURR | 15 | 2 | Total transactions in the period in group currency (curr 3) |
| KSL06 |  | KSLXX |  | CURR | 15 | 2 | Total transactions in the period in group currency (curr 3) |
| KSL07 |  | KSLXX |  | CURR | 15 | 2 | Total transactions in the period in group currency (curr 3) |
| KSL08 |  | KSLXX |  | CURR | 15 | 2 | Total transactions in the period in group currency (curr 3) |
| KSL09 |  | KSLXX |  | CURR | 15 | 2 | Total transactions in the period in group currency (curr 3) |
| KSL10 |  | KSLXX |  | CURR | 15 | 2 | Total transactions in the period in group currency (curr 3) |
| KSL11 |  | KSLXX |  | CURR | 15 | 2 | Total transactions in the period in group currency (curr 3) |
| KSL12 |  | KSLXX |  | CURR | 15 | 2 | Total transactions in the period in group currency (curr 3) |
| KSL13 |  | KSLXX |  | CURR | 15 | 2 | Total transactions in the period in group currency (curr 3) |
| KSL14 |  | KSLXX |  | CURR | 15 | 2 | Total transactions in the period in group currency (curr 3) |
| KSL15 |  | KSLXX |  | CURR | 15 | 2 | Total transactions in the period in group currency (curr 3) |
| KSL16 |  | KSLXX |  | CURR | 15 | 2 | Total transactions in the period in group currency (curr 3) |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| BUKRS | GLT0 | RCLNT | T001 | MANDT |
| BUKRS | GLT0 | BUKRS | T001 | BUKRS |
| CSPRED | GLT0 | RCLNT | T821S | MANDT |
| CSPRED | GLT0 | CSPRED | T821S | SPRED |
| RBUSA | GLT0 | RCLNT | TGSB | MANDT |
| RBUSA | GLT0 | RBUSA | TGSB | GSBER |
| RCLNT | GLT0 | RCLNT | T000 | MANDT |
| RLDNR | GLT0 | RLDNR | T881 | RLDNR |
| RLDNR | GLT0 | RCLNT | T881 | MANDT |
| RTCUR | GLT0 | RTCUR | TCURC | WAERS |
| RTCUR | GLT0 | RCLNT | TCURC | MANDT |
| RVERS | GLT0 | RCLNT | T894 | MANDT |
| RVERS | GLT0 | RLDNR | T894 | RLDNR |
| RVERS | GLT0 | RVERS | T894 | RVERS |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/glt0.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
