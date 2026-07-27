---
table_name: FAGLFLEXT
module: FI
short_description: "General Ledger: Totals"
source_url: https://leanx.eu/en/sap/table/faglflext.html
scraped_date: 2026-07-27
field_count: 123
key_field_count: 13
fk_relationship_count: 52
---

# FAGLFLEXT — General Ledger: Totals

## Overview
FAGLFLEXT (General Ledger: Totals) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link FAGLFLEXT to other SAP tables.

To know if new general ledger accounting is active in the SAP system check table FAGL_ACTIVEC

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| RCLNT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| RYEAR | Y | GJAHR |  | NUMC | 4 | 0 | Fiscal Year |
| OBJNR00 | Y | G_OBJNR |  | INT4 | 10 | 0 | Object number for table group |
| OBJNR01 | Y | G_OBJNR |  | INT4 | 10 | 0 | Object number for table group |
| OBJNR02 | Y | G_OBJNR |  | INT4 | 10 | 0 | Object number for table group |
| OBJNR03 | Y | G_OBJNR |  | INT4 | 10 | 0 | Object number for table group |
| OBJNR04 | Y | G_OBJNR |  | INT4 | 10 | 0 | Object number for table group |
| OBJNR05 | Y | G_OBJNR |  | INT4 | 10 | 0 | Object number for table group |
| OBJNR06 | Y | G_OBJNR |  | INT4 | 10 | 0 | Object number for table group |
| OBJNR07 | Y | G_OBJNR |  | INT4 | 10 | 0 | Object number for table group |
| OBJNR08 | Y | G_OBJNR |  | INT4 | 10 | 0 | Object number for table group |
| DRCRK | Y | SHKZG |  | CHAR | 1 | 0 | Debit/Credit Indicator |
| RPMAX | Y | RPMAX |  | NUMC | 3 | 0 | Period |
| ACTIV |  | ACTI1 | T022 | CHAR | 4 | 0 | FI-SL Business Transaction |
| RMVCT |  | RMVCT | T856 | CHAR | 3 | 0 | Transaction Type |
| RTCUR |  | RTCUR |  | CUKY | 5 | 0 | Currency Key |
| RUNIT |  | MEINS |  | UNIT | 3 | 0 | Base Unit of Measure |
| AWTYP |  | AWTYP | TTYP | CHAR | 5 | 0 | Reference Transaction |
| RLDNR |  | FAGL_RLDNR | V_FAGL_T881_DBAL | CHAR | 2 | 0 | Ledger in General Ledger Accounting |
| RRCTY |  | RRCTY |  | CHAR | 1 | 0 | Record Type |
| RVERS |  | RVERS | T894 | CHAR | 3 | 0 | Version |
| LOGSYS |  | LOGSYS | TBDLS | CHAR | 10 | 0 | Logical system |
| RACCT |  | RACCT | SKB1 | CHAR | 10 | 0 | Account Number |
| COST_ELEM |  | KSTAR | CSKB | CHAR | 10 | 0 | Cost Element |
| RBUKRS |  | BUKRS | T001 | CHAR | 4 | 0 | Company Code |
| RCNTR |  | KOSTL | CSKS | CHAR | 10 | 0 | Cost Center |
| PRCTR |  | PRCTR | CEPC | CHAR | 10 | 0 | Profit Center |
| RFAREA |  | FKBER | TFKB | CHAR | 16 | 0 | Functional Area |
| RBUSA |  | GSBER | TGSB | CHAR | 4 | 0 | Business Area |
| KOKRS |  | KOKRS | TKA01 | CHAR | 4 | 0 | Controlling Area |
| SEGMENT |  | FB_SEGMENT | FAGL_SEGM | CHAR | 10 | 0 | Segment for Segmental Reporting |
| SCNTR |  | SKOST | CSKS | CHAR | 10 | 0 | Sender cost center |
| PPRCTR |  | PPRCTR | CEPC | CHAR | 10 | 0 | Partner Profit Center |
| SFAREA |  | SFKBER | TFKB | CHAR | 16 | 0 | Partner Functional Area |
| SBUSA |  | PARGB | TGSB | CHAR | 4 | 0 | Trading partner's business area |
| RASSC |  | RASSC | T880 | CHAR | 6 | 0 | Company ID of trading partner |
| PSEGMENT |  | FB_PSEGMENT | FAGL_SEGM | CHAR | 10 | 0 | Partner Segment for Segmental Reporting |
| TSLVT |  | TSLVT12 |  | CURR | 23 | 2 | Balance carried forward in transaction currency |
| TSL01 |  | TSLXX12 |  | CURR | 23 | 2 | Total of transactions of the period in transaction currency |
| TSL02 |  | TSLXX12 |  | CURR | 23 | 2 | Total of transactions of the period in transaction currency |
| TSL03 |  | TSLXX12 |  | CURR | 23 | 2 | Total of transactions of the period in transaction currency |
| TSL04 |  | TSLXX12 |  | CURR | 23 | 2 | Total of transactions of the period in transaction currency |
| TSL05 |  | TSLXX12 |  | CURR | 23 | 2 | Total of transactions of the period in transaction currency |
| TSL06 |  | TSLXX12 |  | CURR | 23 | 2 | Total of transactions of the period in transaction currency |
| TSL07 |  | TSLXX12 |  | CURR | 23 | 2 | Total of transactions of the period in transaction currency |
| TSL08 |  | TSLXX12 |  | CURR | 23 | 2 | Total of transactions of the period in transaction currency |
| TSL09 |  | TSLXX12 |  | CURR | 23 | 2 | Total of transactions of the period in transaction currency |
| TSL10 |  | TSLXX12 |  | CURR | 23 | 2 | Total of transactions of the period in transaction currency |
| TSL11 |  | TSLXX12 |  | CURR | 23 | 2 | Total of transactions of the period in transaction currency |
| TSL12 |  | TSLXX12 |  | CURR | 23 | 2 | Total of transactions of the period in transaction currency |
| TSL13 |  | TSLXX12 |  | CURR | 23 | 2 | Total of transactions of the period in transaction currency |
| TSL14 |  | TSLXX12 |  | CURR | 23 | 2 | Total of transactions of the period in transaction currency |
| TSL15 |  | TSLXX12 |  | CURR | 23 | 2 | Total of transactions of the period in transaction currency |
| TSL16 |  | TSLXX12 |  | CURR | 23 | 2 | Total of transactions of the period in transaction currency |
| HSLVT |  | HSLVT12 |  | CURR | 23 | 2 | Balance carried forward in local currency |
| HSL01 |  | HSLXX12 |  | CURR | 23 | 2 | Total of transactions of the period in local currency |
| HSL02 |  | HSLXX12 |  | CURR | 23 | 2 | Total of transactions of the period in local currency |
| HSL03 |  | HSLXX12 |  | CURR | 23 | 2 | Total of transactions of the period in local currency |
| HSL04 |  | HSLXX12 |  | CURR | 23 | 2 | Total of transactions of the period in local currency |
| HSL05 |  | HSLXX12 |  | CURR | 23 | 2 | Total of transactions of the period in local currency |
| HSL06 |  | HSLXX12 |  | CURR | 23 | 2 | Total of transactions of the period in local currency |
| HSL07 |  | HSLXX12 |  | CURR | 23 | 2 | Total of transactions of the period in local currency |
| HSL08 |  | HSLXX12 |  | CURR | 23 | 2 | Total of transactions of the period in local currency |
| HSL09 |  | HSLXX12 |  | CURR | 23 | 2 | Total of transactions of the period in local currency |
| HSL10 |  | HSLXX12 |  | CURR | 23 | 2 | Total of transactions of the period in local currency |
| HSL11 |  | HSLXX12 |  | CURR | 23 | 2 | Total of transactions of the period in local currency |
| HSL12 |  | HSLXX12 |  | CURR | 23 | 2 | Total of transactions of the period in local currency |
| HSL13 |  | HSLXX12 |  | CURR | 23 | 2 | Total of transactions of the period in local currency |
| HSL14 |  | HSLXX12 |  | CURR | 23 | 2 | Total of transactions of the period in local currency |
| HSL15 |  | HSLXX12 |  | CURR | 23 | 2 | Total of transactions of the period in local currency |
| HSL16 |  | HSLXX12 |  | CURR | 23 | 2 | Total of transactions of the period in local currency |
| KSLVT |  | KSLXX12 |  | CURR | 23 | 2 | Total of transactions of the period in group currency |
| KSL01 |  | KSLXX12 |  | CURR | 23 | 2 | Total of transactions of the period in group currency |
| KSL02 |  | KSLXX12 |  | CURR | 23 | 2 | Total of transactions of the period in group currency |
| KSL03 |  | KSLXX12 |  | CURR | 23 | 2 | Total of transactions of the period in group currency |
| KSL04 |  | KSLXX12 |  | CURR | 23 | 2 | Total of transactions of the period in group currency |
| KSL05 |  | KSLXX12 |  | CURR | 23 | 2 | Total of transactions of the period in group currency |
| KSL06 |  | KSLXX12 |  | CURR | 23 | 2 | Total of transactions of the period in group currency |
| KSL07 |  | KSLXX12 |  | CURR | 23 | 2 | Total of transactions of the period in group currency |
| KSL08 |  | KSLXX12 |  | CURR | 23 | 2 | Total of transactions of the period in group currency |
| KSL09 |  | KSLXX12 |  | CURR | 23 | 2 | Total of transactions of the period in group currency |
| KSL10 |  | KSLXX12 |  | CURR | 23 | 2 | Total of transactions of the period in group currency |
| KSL11 |  | KSLXX12 |  | CURR | 23 | 2 | Total of transactions of the period in group currency |
| KSL12 |  | KSLXX12 |  | CURR | 23 | 2 | Total of transactions of the period in group currency |
| KSL13 |  | KSLXX12 |  | CURR | 23 | 2 | Total of transactions of the period in group currency |
| KSL14 |  | KSLXX12 |  | CURR | 23 | 2 | Total of transactions of the period in group currency |
| KSL15 |  | KSLXX12 |  | CURR | 23 | 2 | Total of transactions of the period in group currency |
| KSL16 |  | KSLXX12 |  | CURR | 23 | 2 | Total of transactions of the period in group currency |
| OSLVT |  | OSLVT12 |  | CURR | 23 | 2 | Balance carried forward in fourth currency |
| OSL01 |  | OSLXX12 |  | CURR | 23 | 2 | Total transactions for the period in the fourth currency |
| OSL02 |  | OSLXX12 |  | CURR | 23 | 2 | Total transactions for the period in the fourth currency |
| OSL03 |  | OSLXX12 |  | CURR | 23 | 2 | Total transactions for the period in the fourth currency |
| OSL04 |  | OSLXX12 |  | CURR | 23 | 2 | Total transactions for the period in the fourth currency |
| OSL05 |  | OSLXX12 |  | CURR | 23 | 2 | Total transactions for the period in the fourth currency |
| OSL06 |  | OSLXX12 |  | CURR | 23 | 2 | Total transactions for the period in the fourth currency |
| OSL07 |  | OSLXX12 |  | CURR | 23 | 2 | Total transactions for the period in the fourth currency |
| OSL08 |  | OSLXX12 |  | CURR | 23 | 2 | Total transactions for the period in the fourth currency |
| OSL09 |  | OSLXX12 |  | CURR | 23 | 2 | Total transactions for the period in the fourth currency |
| OSL10 |  | OSLXX12 |  | CURR | 23 | 2 | Total transactions for the period in the fourth currency |
| OSL11 |  | OSLXX12 |  | CURR | 23 | 2 | Total transactions for the period in the fourth currency |
| OSL12 |  | OSLXX12 |  | CURR | 23 | 2 | Total transactions for the period in the fourth currency |
| OSL13 |  | OSLXX12 |  | CURR | 23 | 2 | Total transactions for the period in the fourth currency |
| OSL14 |  | OSLXX12 |  | CURR | 23 | 2 | Total transactions for the period in the fourth currency |
| OSL15 |  | OSLXX12 |  | CURR | 23 | 2 | Total transactions for the period in the fourth currency |
| OSL16 |  | OSLXX12 |  | CURR | 23 | 2 | Total transactions for the period in the fourth currency |
| MSLVT |  | MSLVT12 |  | QUAN | 23 | 3 | Balance carried forward of quantity |
| MSL01 |  | MSLXX12 |  | QUAN | 23 | 3 | Total of the transactions of period in units of measure |
| MSL02 |  | MSLXX12 |  | QUAN | 23 | 3 | Total of the transactions of period in units of measure |
| MSL03 |  | MSLXX12 |  | QUAN | 23 | 3 | Total of the transactions of period in units of measure |
| MSL04 |  | MSLXX12 |  | QUAN | 23 | 3 | Total of the transactions of period in units of measure |
| MSL05 |  | MSLXX12 |  | QUAN | 23 | 3 | Total of the transactions of period in units of measure |
| MSL06 |  | MSLXX12 |  | QUAN | 23 | 3 | Total of the transactions of period in units of measure |
| MSL07 |  | MSLXX12 |  | QUAN | 23 | 3 | Total of the transactions of period in units of measure |
| MSL08 |  | MSLXX12 |  | QUAN | 23 | 3 | Total of the transactions of period in units of measure |
| MSL09 |  | MSLXX12 |  | QUAN | 23 | 3 | Total of the transactions of period in units of measure |
| MSL10 |  | MSLXX12 |  | QUAN | 23 | 3 | Total of the transactions of period in units of measure |
| MSL11 |  | MSLXX12 |  | QUAN | 23 | 3 | Total of the transactions of period in units of measure |
| MSL12 |  | MSLXX12 |  | QUAN | 23 | 3 | Total of the transactions of period in units of measure |
| MSL13 |  | MSLXX12 |  | QUAN | 23 | 3 | Total of the transactions of period in units of measure |
| MSL14 |  | MSLXX12 |  | QUAN | 23 | 3 | Total of the transactions of period in units of measure |
| MSL15 |  | MSLXX12 |  | QUAN | 23 | 3 | Total of the transactions of period in units of measure |
| MSL16 |  | MSLXX12 |  | QUAN | 23 | 3 | Total of the transactions of period in units of measure |
| TIMESTAMP |  | TIMESTAMP |  | DEC | 15 | 0 | UTC Time Stamp in Short Form (YYYYMMDDhhmmss) |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| ACTIV | FAGLFLEXT | ACTIV | T022 | ACTIVITY |
| AWTYP | FAGLFLEXT | AWTYP | TTYP | AWTYP |
| COST_ELEM | * |  | CSKB | DATBI |
| COST_ELEM | SYST | MANDT | CSKB | MANDT |
| COST_ELEM | FAGLFLEX03_DATA | KOKRS | CSKB | KOKRS |
| COST_ELEM | FAGLFLEXT | COST_ELEM | CSKB | KSTAR |
| KOKRS | FAGLFLEXT | KOKRS | TKA01 | KOKRS |
| KOKRS | SYST | MANDT | TKA01 | MANDT |
| LOGSYS | FAGLFLEXT | LOGSYS | TBDLS | LOGSYS |
| PPRCTR | SYST | MANDT | CEPC | MANDT |
| PPRCTR | FAGLFLEXT | PPRCTR | CEPC | PRCTR |
| PPRCTR | * |  | CEPC | DATBI |
| PPRCTR | * |  | CEPC | KOKRS |
| PRCTR | * |  | CEPC | DATBI |
| PRCTR | FAGLFLEXT | KOKRS | CEPC | KOKRS |
| PRCTR | SYST | MANDT | CEPC | MANDT |
| PRCTR | FAGLFLEXT | PRCTR | CEPC | PRCTR |
| PSEGMENT | SYST | MANDT | FAGL_SEGM | MANDT |
| PSEGMENT | FAGLFLEXT | PSEGMENT | FAGL_SEGM | SEGMENT |
| RACCT | SYST | MANDT | SKB1 | MANDT |
| RACCT | FAGLFLEX03_KEY | RBUKRS | SKB1 | BUKRS |
| RACCT | FAGLFLEXT | RACCT | SKB1 | SAKNR |
| RASSC | SYST | MANDT | T880 | MANDT |
| RASSC | FAGLFLEXT | RASSC | T880 | RCOMP |
| RBUKRS | SYST | MANDT | T001 | MANDT |
| RBUKRS | FAGLFLEXT | RBUKRS | T001 | BUKRS |
| RBUSA | SYST | MANDT | TGSB | MANDT |
| RBUSA | FAGLFLEXT | RBUSA | TGSB | GSBER |
| RCLNT | FAGLFLEXT | RCLNT | T000 | MANDT |
| RCNTR | SYST | MANDT | CSKS | MANDT |
| RCNTR | FAGLFLEXT | KOKRS | CSKS | KOKRS |
| RCNTR | FAGLFLEXT | RCNTR | CSKS | KOSTL |
| RCNTR | * |  | CSKS | DATBI |
| RFAREA | SYST | MANDT | TFKB | MANDT |
| RFAREA | FAGLFLEXT | RFAREA | TFKB | FKBER |
| RLDNR | SYST | MANDT | V_FAGL_T881_DBAL | MANDT |
| RLDNR | FAGLFLEXT | RLDNR | V_FAGL_T881_DBAL | RLDNR |
| RMVCT | FAGLFLEXT | RMVCT | T856 | TRTYP |
| RMVCT | SYST | MANDT | T856 | MANDT |
| RVERS | SYST | MANDT | T894 | MANDT |
| RVERS | T881 | RLDNR | T894 | RLDNR |
| RVERS | FAGLFLEXT | RVERS | T894 | RVERS |
| SBUSA | SYST | MANDT | TGSB | MANDT |
| SBUSA | FAGLFLEXT | SBUSA | TGSB | GSBER |
| SCNTR | SYST | MANDT | CSKS | MANDT |
| SCNTR | * |  | CSKS | KOKRS |
| SCNTR | FAGLFLEXT | SCNTR | CSKS | KOSTL |
| SCNTR | * |  | CSKS | DATBI |
| SEGMENT | SYST | MANDT | FAGL_SEGM | MANDT |
| SEGMENT | FAGLFLEXT | SEGMENT | FAGL_SEGM | SEGMENT |
| SFAREA | SYST | MANDT | TFKB | MANDT |
| SFAREA | FAGLFLEXT | SFAREA | TFKB | FKBER |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/faglflext.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
