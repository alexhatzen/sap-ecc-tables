---
table_name: FAGLFLEXA
module: FI
short_description: "General Ledger: Actual Line Items"
source_url: https://leanx.eu/en/sap/table/faglflexa.html
scraped_date: 2026-07-27
field_count: 47
key_field_count: 6
fk_relationship_count: 59
---

# FAGLFLEXA — General Ledger: Actual Line Items

## Overview
FAGLFLEXA (General Ledger: Actual Line Items) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link FAGLFLEXA to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| RCLNT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| RYEAR | Y | GJAHR |  | NUMC | 4 | 0 | Fiscal Year |
| DOCNR | Y | BELNR_D |  | CHAR | 10 | 0 | Accounting Document Number |
| RLDNR | Y | FAGL_RLDNR | V_FAGL_T881_DBAL | CHAR | 2 | 0 | Ledger in General Ledger Accounting |
| RBUKRS | Y | BUKRS | T001 | CHAR | 4 | 0 | Company Code |
| DOCLN | Y | DOCLN6 |  | CHAR | 6 | 0 | Six-Character Posting Item for Ledger |
| ACTIV |  | ACTI1 | T022 | CHAR | 4 | 0 | FI-SL Business Transaction |
| RMVCT |  | RMVCT | T856 | CHAR | 3 | 0 | Transaction Type |
| RTCUR |  | RTCUR |  | CUKY | 5 | 0 | Currency Key |
| RUNIT |  | MEINS |  | UNIT | 3 | 0 | Base Unit of Measure |
| AWTYP |  | AWTYP | TTYP | CHAR | 5 | 0 | Reference Transaction |
| RRCTY |  | RRCTY |  | CHAR | 1 | 0 | Record Type |
| RVERS |  | RVERS | T894 | CHAR | 3 | 0 | Version |
| LOGSYS |  | LOGSYS | TBDLS | CHAR | 10 | 0 | Logical system |
| RACCT |  | RACCT | SKB1 | CHAR | 10 | 0 | Account Number |
| COST_ELEM |  | KSTAR | CSKB | CHAR | 10 | 0 | Cost Element |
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
| TSL |  | VTCUR12 |  | CURR | 23 | 2 | Value in Transaction Currency |
| HSL |  | VLCUR12 |  | CURR | 23 | 2 | Value in Local Currency |
| KSL |  | VGCUR12 |  | CURR | 23 | 2 | Value in Group Currency |
| OSL |  | VOCUR12 |  | CURR | 23 | 2 | Value in Another Currency |
| MSL |  | QUAN1_12 |  | QUAN | 23 | 3 | Quantity |
| WSL |  | VWCUR12 |  | CURR | 23 | 2 | Value in Original Transaction Currency (Document Currency) |
| DRCRK |  | SHKZG |  | CHAR | 1 | 0 | Debit/Credit Indicator |
| POPER |  | POPER |  | NUMC | 3 | 0 | Posting period |
| RWCUR |  | RWCUR | TCURC | CUKY | 5 | 0 | Currency key of the original transaction currency |
| GJAHR |  | GJAHR |  | NUMC | 4 | 0 | Fiscal Year |
| BUDAT |  | BUDAT |  | DATS | 8 | 0 | Posting Date in the Document |
| BELNR |  | BELNR_D |  | CHAR | 10 | 0 | Accounting Document Number |
| BUZEI |  | BUZEI |  | NUMC | 3 | 0 | Number of Line Item Within Accounting Document |
| BSCHL |  | BSCHL | TBSL | CHAR | 2 | 0 | Posting Key |
| BSTAT |  | BSTAT_D |  | CHAR | 1 | 0 | Document Status |
| LINETYPE |  | LINETYPE | T8G02 | CHAR | 5 | 0 | Item category |
| XSPLITMOD |  | XSPLITMOD |  | CHAR | 1 | 0 | Item changed by document splitting |
| USNAM |  | USNAM | USR02 | CHAR | 12 | 0 | User name |
| TIMESTAMP |  | TIMESTAMP |  | DEC | 15 | 0 | UTC Time Stamp in Short Form (YYYYMMDDhhmmss) |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| ACTIV | FAGLFLEXA | ACTIV | T022 | ACTIVITY |
| AWTYP | FAGLFLEXA | AWTYP | TTYP | AWTYP |
| BSCHL | SYST | MANDT | TBSL | MANDT |
| BSCHL | FAGLFLEXA | BSCHL | TBSL | BSCHL |
| COST_ELEM | * |  | CSKB | DATBI |
| COST_ELEM | SYST | MANDT | CSKB | MANDT |
| COST_ELEM | FAGLFLEX03_DATA | KOKRS | CSKB | KOKRS |
| COST_ELEM | FAGLFLEXA | COST_ELEM | CSKB | KSTAR |
| KOKRS | SYST | MANDT | TKA01 | MANDT |
| KOKRS | FAGLFLEXA | KOKRS | TKA01 | KOKRS |
| LINETYPE | FAGLFLEXA | LINETYPE | T8G02 | LINETYPE |
| LOGSYS | FAGLFLEXA | LOGSYS | TBDLS | LOGSYS |
| PPRCTR | SYST | MANDT | CEPC | MANDT |
| PPRCTR | FAGLFLEXA | PPRCTR | CEPC | PRCTR |
| PPRCTR | * |  | CEPC | DATBI |
| PPRCTR | * |  | CEPC | KOKRS |
| PRCTR | * |  | CEPC | DATBI |
| PRCTR | FAGLFLEXA | KOKRS | CEPC | KOKRS |
| PRCTR | SYST | MANDT | CEPC | MANDT |
| PRCTR | FAGLFLEXA | PRCTR | CEPC | PRCTR |
| PSEGMENT | SYST | MANDT | FAGL_SEGM | MANDT |
| PSEGMENT | FAGLFLEXA | PSEGMENT | FAGL_SEGM | SEGMENT |
| RACCT | SYST | MANDT | SKB1 | MANDT |
| RACCT | FAGLFLEX03_KEY | RBUKRS | SKB1 | BUKRS |
| RACCT | FAGLFLEXA | RACCT | SKB1 | SAKNR |
| RASSC | SYST | MANDT | T880 | MANDT |
| RASSC | FAGLFLEXA | RASSC | T880 | RCOMP |
| RBUKRS | SYST | MANDT | T001 | MANDT |
| RBUKRS | FAGLFLEXA | RBUKRS | T001 | BUKRS |
| RBUSA | SYST | MANDT | TGSB | MANDT |
| RBUSA | FAGLFLEXA | RBUSA | TGSB | GSBER |
| RCLNT | FAGLFLEXA | RCLNT | T000 | MANDT |
| RCNTR | SYST | MANDT | CSKS | MANDT |
| RCNTR | FAGLFLEXA | KOKRS | CSKS | KOKRS |
| RCNTR | FAGLFLEXA | RCNTR | CSKS | KOSTL |
| RCNTR | * |  | CSKS | DATBI |
| RFAREA | SYST | MANDT | TFKB | MANDT |
| RFAREA | FAGLFLEXA | RFAREA | TFKB | FKBER |
| RLDNR | SYST | MANDT | V_FAGL_T881_DBAL | MANDT |
| RLDNR | FAGLFLEXA | RLDNR | V_FAGL_T881_DBAL | RLDNR |
| RMVCT | FAGLFLEXA | RMVCT | T856 | TRTYP |
| RMVCT | SYST | MANDT | T856 | MANDT |
| RVERS | SYST | MANDT | T894 | MANDT |
| RVERS | T881 | RLDNR | T894 | RLDNR |
| RVERS | FAGLFLEXA | RVERS | T894 | RVERS |
| RWCUR | FAGLFLEXA | RWCUR | TCURC | WAERS |
| RWCUR | SYST | MANDT | TCURC | MANDT |
| SBUSA | SYST | MANDT | TGSB | MANDT |
| SBUSA | FAGLFLEXA | SBUSA | TGSB | GSBER |
| SCNTR | SYST | MANDT | CSKS | MANDT |
| SCNTR | * |  | CSKS | KOKRS |
| SCNTR | FAGLFLEXA | SCNTR | CSKS | KOSTL |
| SCNTR | * |  | CSKS | DATBI |
| SEGMENT | SYST | MANDT | FAGL_SEGM | MANDT |
| SEGMENT | FAGLFLEXA | SEGMENT | FAGL_SEGM | SEGMENT |
| SFAREA | SYST | MANDT | TFKB | MANDT |
| SFAREA | FAGLFLEXA | SFAREA | TFKB | FKBER |
| USNAM | SYST | MANDT | USR02 | MANDT |
| USNAM | FAGLFLEXA | USNAM | USR02 | BNAME |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/faglflexa.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
