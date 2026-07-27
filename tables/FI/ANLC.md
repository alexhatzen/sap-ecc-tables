---
table_name: ANLC
module: FI
short_description: "Asset Value Fields"
source_url: https://leanx.eu/en/sap/table/anlc.html
scraped_date: 2026-07-27
field_count: 77
key_field_count: 8
fk_relationship_count: 15
---

# ANLC — Asset Value Fields

## Overview
ANLC (Asset Value Fields) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link ANLC to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT |  | CLNT | 3 | 0 | Client |
| BUKRS | Y | BUKRS | T001 | CHAR | 4 | 0 | Company Code |
| ANLN1 | Y | ANLN1 | ANLH | CHAR | 12 | 0 | Main Asset Number |
| ANLN2 | Y | ANLN2 | ANLA | CHAR | 4 | 0 | Asset Subnumber |
| GJAHR | Y | GJAHR |  | NUMC | 4 | 0 | Fiscal Year |
| AFABE | Y | AFABE_D | ANLB | NUMC | 2 | 0 | Real depreciation area |
| ZUJHR | Y | DZUJHR |  | NUMC | 4 | 0 | Asset acquisition year (currently not used) |
| ZUCOD | Y | DZUCOD |  | NUMC | 4 | 0 | Sub-classification of asset acquisitions(currently not used) |
| AFBLPE |  | AFBLPE |  | NUMC | 3 | 0 | Period in which last depreciation was posted |
| AFBANZ |  | AFBANZ |  | NUMC | 2 | 0 | Number of depreciation posting runs in the period |
| XAFAR |  | XAFAR |  | NUMC | 1 | 0 | Indicator: Errors in depreciation |
| NDABJ |  | NDABJ |  | NUMC | 3 | 0 | Expired useful life in years at start of the fiscal year |
| NDABP |  | NDABP |  | NUMC | 3 | 0 | Expired useful life in periods at start of fiscal year |
| ANDSJ |  | ANDSJ |  | NUMC | 3 | 0 | Yrs Expired up to Fisc.Yr Start from Start of Spec.Dep. |
| ANDSP |  | ANDSP |  | NUMC | 3 | 0 | Expired useful life in periods during FY from SDep start dat |
| RSTCK |  | RSTCK |  | DEC | 15 | 0 | Number of units depreciated in unit-of-prod. depreciation |
| KANSW |  | KANSW |  | CURR | 13 | 2 | Cumulative acquisition and production costs |
| KAUFW |  | KAUFW |  | CURR | 13 | 2 | Cumulative revaluation on the replacement value |
| KINVZ |  | KINVZ |  | CURR | 13 | 2 | Cumulative investment grants |
| KNAFA |  | KNAFA |  | CURR | 13 | 2 | Accumulated ordinary depreciation |
| KSAFA |  | KSAFA |  | CURR | 13 | 2 | Cumulative special depreciation |
| KAAFA |  | KAAFA |  | CURR | 13 | 2 | Cumulative unplanned depreciation |
| KMAFA |  | KMAFA |  | CURR | 13 | 2 | Cumulative reserves transfer |
| KZINW |  | KZINW |  | CURR | 13 | 2 | Cumulative interest |
| KAUFN |  | KAUFN |  | CURR | 13 | 2 | Cumulative revaluation of ordinary depreciation |
| KANZA |  | KANZA |  | CURR | 13 | 2 | Cumulative down payments |
| KVOST |  | KVOST |  | CURR | 13 | 2 | Cumulative input tax |
| AUFWP |  | AUFWP |  | CURR | 13 | 2 | Planned revaluation on replacement value |
| NAFAP |  | NAFAP |  | CURR | 13 | 2 | Planned ordinary depreciation for the year |
| SAFAP |  | SAFAP |  | CURR | 13 | 2 | Planned special depreciation for the year |
| AAFAP |  | AAFAP |  | CURR | 13 | 2 | Scheduled unplanned depreciation for the year |
| MAFAP |  | MAFAP |  | CURR | 13 | 2 | Planned transfer of reserves for the year |
| ZINSP |  | DZINSP |  | CURR | 13 | 2 | Interest planned for the year |
| AUFNP |  | AUFNP |  | CURR | 13 | 2 | Planned revaluation of accumulated ordinary depreciation |
| AUFWB |  | AUFWB |  | CURR | 13 | 2 | Revaluation posted on replacement value |
| NAFAG |  | NAFAG |  | CURR | 13 | 2 | Ordinary depreciation posted in the current year |
| SAFAG |  | SAFAG |  | CURR | 13 | 2 | Special depreciation posted in the current fiscal year |
| AAFAG |  | AAFAG |  | CURR | 13 | 2 | Unplanned depreciation posted for the year |
| MAFAG |  | MAFAG |  | CURR | 13 | 2 | Acquisition value reducing depreciation posted for the year |
| ZINSG |  | DZINSG |  | CURR | 13 | 2 | Interest posted for the year |
| AUFNG |  | AUFNG |  | CURR | 13 | 2 | Posted revaluation of accumulated ordinary depreciation |
| ANSWL |  | ANSWL |  | CURR | 13 | 2 | Transactions for the year affecting asset values |
| ABGAN |  | ABGAN |  | CURR | 13 | 2 | Total retirements and retiring transfers |
| ANSAZ |  | ANSAZ |  | CURR | 13 | 2 | Down payments on asset |
| AUFWM |  | AUFWM |  | CURR | 13 | 2 | Manual revaluation on replacement value |
| INVZM |  | INVZM |  | CURR | 13 | 2 | Investment grant for the year |
| NAFAM |  | NAFAM |  | CURR | 13 | 2 | Manually planned ordinary depreciation for the year |
| SAFAM |  | SAFAM |  | CURR | 13 | 2 | Manual special depreciation planned for the year |
| AAFAM |  | AAFAM |  | CURR | 13 | 2 | Manual unplanned depreciation for the year |
| MAFAM |  | MAFAM |  | CURR | 13 | 2 | Manual transfer of reserves for the year |
| ZINSM |  | DZINSM |  | CURR | 13 | 2 | Manual interest planned for the year |
| AUFNM |  | AUFNM |  | CURR | 13 | 2 | Manual revaluation of cumulative ordinary depreciation |
| ZUSNA |  | DZUSNA |  | CURR | 13 | 2 | Write-up on ordinary depreciation |
| ZUSSA |  | DZUSSA |  | CURR | 13 | 2 | Write-up on special depreciation |
| ZUSAA |  | DZUSAA |  | CURR | 13 | 2 | Write-up on unplanned depreciation |
| ZUSMA |  | DZUSMA |  | CURR | 13 | 2 | Write-up on transferred reserves |
| AUFWV |  | AUFWV |  | CURR | 13 | 2 | Proportional cumulative revaluation on replacement value |
| INVZV |  | INVZV |  | CURR | 13 | 2 | Proportional cumulative investment grants |
| NAFAV |  | NAFAV |  | CURR | 13 | 2 | Proportional accumulated ordinary depreciation |
| SAFAV |  | SAFAV |  | CURR | 13 | 2 | Proportional cumulative special depreciation |
| AAFAV |  | AAFAV |  | CURR | 13 | 2 | Proportional cumulative unplanned depreciation |
| MAFAV |  | MAFAV |  | CURR | 13 | 2 | Proportional cumulative transfer of reserves |
| AUFNV |  | AUFNV |  | CURR | 13 | 2 | Proportional cum. revaluation on ordinary depreciation |
| AUFWL |  | AUFWL |  | CURR | 13 | 2 | Proportional revaluation for the year on replacement value |
| INVZL |  | INVZL |  | CURR | 13 | 2 | Proportional investment grant for the year |
| NAFAL |  | NAFAL |  | CURR | 13 | 2 | Proportional ordinary depreciation for the year |
| SAFAL |  | SAFAL |  | CURR | 13 | 2 | Proportional special depreciation for the year |
| AAFAL |  | AAFAL |  | CURR | 13 | 2 | Proportional unplanned depreciation for the year |
| MAFAL |  | MAFAL |  | CURR | 13 | 2 | Proportional transfer of reserves for the year |
| AUFNL |  | AUFNL |  | CURR | 13 | 2 | Proportional revaluation of annual ordinary dep. |
| ANUPD |  | ANUPD |  | CHAR | 1 | 0 | Indicator: Type of change to table |
| KSANS |  | KSANS |  | CURR | 13 | 2 | Cumulative statistical acquisition value |
| SANSL |  | SANSL |  | CURR | 13 | 2 | Statistical aquisition value of current year |
| PSTBEG |  | PSTBEG |  | NUMC | 3 | 0 | FI-AA: Posting depreciation as of period xy |
| PSTEND |  | PSTEND |  | NUMC | 3 | 0 | FI-AA: Posting depreciation up to period xy |
| PSTCALC |  | PSTCALC |  | CHAR | 1 | 0 | FI-AA: New calculation of depreciation during posting |
| PSTPER |  | PSTPER |  | NUMC | 3 | 0 | FI-AA: Depreciation calculation from period X |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| AFABE | ANLC | ANLN1 | ANLB | ANLN1 |
| AFABE | ANLC | ANLN2 | ANLB | ANLN2 |
| AFABE | ANLC | AFABE | ANLB | AFABE |
| AFABE | * |  | ANLB | BDATU |
| AFABE | ANLC | MANDT | ANLB | MANDT |
| AFABE | ANLC | BUKRS | ANLB | BUKRS |
| ANLN1 | ANLC | BUKRS | ANLH | BUKRS |
| ANLN1 | ANLC | ANLN1 | ANLH | ANLN1 |
| ANLN1 | ANLC | MANDT | ANLH | MANDT |
| ANLN2 | ANLC | MANDT | ANLA | MANDT |
| ANLN2 | ANLC | BUKRS | ANLA | BUKRS |
| ANLN2 | ANLC | ANLN1 | ANLA | ANLN1 |
| ANLN2 | ANLC | ANLN2 | ANLA | ANLN2 |
| BUKRS | ANLC | MANDT | T001 | MANDT |
| BUKRS | ANLC | BUKRS | T001 | BUKRS |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/anlc.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
