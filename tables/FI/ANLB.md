---
table_name: ANLB
module: FI
short_description: "Depreciation terms"
source_url: https://leanx.eu/en/sap/table/anlb.html
scraped_date: 2026-07-27
field_count: 49
key_field_count: 6
fk_relationship_count: 35
---

# ANLB — Depreciation terms

## Overview
ANLB (Depreciation terms) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link ANLB to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT |  | CLNT | 3 | 0 | Client |
| BUKRS | Y | BUKRS | T001 | CHAR | 4 | 0 | Company Code |
| ANLN1 | Y | ANLN1 | ANLH | CHAR | 12 | 0 | Main Asset Number |
| ANLN2 | Y | ANLN2 | ANLA | CHAR | 4 | 0 | Asset Subnumber |
| AFABE | Y | AFABE_D | T093 | NUMC | 2 | 0 | Real depreciation area |
| BDATU | Y | BDATU |  | DATS | 8 | 0 | Date validity ends |
| ADATU |  | ADATU |  | DATS | 8 | 0 | Date for beginning of validity |
| ERNAM |  | ERNAM |  | CHAR | 12 | 0 | Name of Person who Created the Object |
| ERDAT |  | ERDAT |  | DATS | 8 | 0 | Date on Which Record Was Created |
| AENAM |  | AENAM |  | CHAR | 12 | 0 | Name of Person Who Changed Object |
| AEDAT |  | AEDAT_ANLA |  | DATS | 8 | 0 | Changed on |
| XLOEV |  | XLOEV |  | CHAR | 1 | 0 | Indicator: Account marked for deletion? |
| XSPEB |  | XSPEB |  | CHAR | 1 | 0 | Indicator: Is Account Blocked for Posting? |
| FELEI |  | FELEI | T082A | CHAR | 4 | 0 | Screen layout for Asset Accounting |
| XNEGA |  | XNEGA |  | CHAR | 1 | 0 | Indicator: Negative values allowed |
| XGWGK |  | XGWGK |  | NUMC | 1 | 0 | Low-value asset amount and quantity check |
| XUNTA |  | XUNTA |  | CHAR | 1 | 0 | Indicator: Depreciate main asset number totally |
| AFABG |  | AFABG |  | DATS | 8 | 0 | Depreciation calculation start date |
| ZINBG |  | DZINBG |  | DATS | 8 | 0 | Start date for interest calculation |
| SAFBG |  | SAFBG |  | DATS | 8 | 0 | Start date for special depreciation |
| INVSL |  | INVSL | T085 | CHAR | 2 | 0 | Investment support key |
| AFASL |  | AFASL | T090NA | CHAR | 4 | 0 | Depreciation key |
| NDJAR |  | NDJAR |  | NUMC | 3 | 0 | Planned useful life in years |
| NDPER |  | NDPER |  | NUMC | 3 | 0 | Planned useful life in periods |
| NAPRZ |  | NAPRZ |  | DEC | 7 | 4 | Ordinary depreciation percentage rate |
| SAPRZ |  | SAPRZ |  | DEC | 7 | 4 | Special depreciation percentage rate |
| WBIND |  | WBIND | T094A | CHAR | 5 | 0 | Index series for replacement values |
| ALIND |  | ALIND | T094A | CHAR | 5 | 0 | Index series for replacement values by age |
| APROP |  | APROP |  | DEC | 7 | 4 | Variable depreciation portion |
| UMJAR |  | UMJAR |  | NUMC | 4 | 0 | Depreciation key for the changeover year |
| NDURJ |  | NDURJ |  | NUMC | 3 | 0 | Original useful life in years |
| NDURP |  | NDURP |  | NUMC | 3 | 0 | Original useful life in periods |
| SCHRW |  | SCHRW |  | CURR | 13 | 2 | Asset scrap value |
| LGJAN |  | LGJAN |  | NUMC | 4 | 0 | Last fiscal year for the annual values in Asset Acct. |
| PERFY |  | PERFY |  | NUMC | 3 | 0 | Period scaling in depreciation start year |
| ANUPD |  | ANUPD |  | CHAR | 1 | 0 | Indicator: Type of change to table |
| AUFWTG |  | AUFWTG |  | NUMC | 2 | 0 | Revaluation |
| XAFBE |  | XAFBE |  | CHAR | 1 | 0 | Indicator: Depreciation area is deactivated |
| ANLGR |  | ANLGR | ANLH | CHAR | 12 | 0 | Group asset |
| ANLGR2 |  | ANLGR2 | ANLA | CHAR | 4 | 0 | Subnumber of group asset |
| VYEAR |  | VYEAR |  | NUMC | 4 | 0 | Acquisition year of the asset (manually changeable) |
| VMNTH |  | VMNTH |  | NUMC | 3 | 0 | Asset Accounting: Acquis. month (in depreciation area) |
| INBDA |  | INBDA |  | DATS | 8 | 0 | Asset Accounting: Date of operating readiness |
| ABGDAT_B |  | ABGDAT_B |  | DATS | 8 | 0 | Value date of last retirement for the depreciation area |
| J_1AARVKEY |  | J_1AARVKEY | J_1AAA2 | CHAR | 4 | 0 | Revaluation Key |
| J_1AALTDAT |  | J_1AALTDAT |  | DATS | 8 | 0 | Last Revaluation Date |
| J_1AALTIDX |  | J_1AALTIDX |  | CHAR | 5 | 0 | Last Index Used |
| SCHRW_PROZ |  | SCHRW_PROZ |  | DEC | 14 | 11 | Scrap Value as Percentage of APC |
| UMPER |  | UMPER |  | NUMC | 3 | 0 | Changeover Period of Depreciation Key |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| AFABE | ANLB | MANDT | T093 | MANDT |
| AFABE | T093C | AFAPL | T093 | AFAPL |
| AFABE | ANLB | AFABE | T093 | AFABER |
| AFASL | ANLB | AFASL | T090NA | AFASL |
| AFASL | SY | MANDT | T090NA | MANDT |
| AFASL | T093C | AFAPL | T090NA | AFAPL |
| ALIND | ANLB | ALIND | T094A | WBIND |
| ALIND | ANLB | MANDT | T094A | MANDT |
| ANLGR | ANLB | MANDT | ANLH | MANDT |
| ANLGR | ANLB | BUKRS | ANLH | BUKRS |
| ANLGR | ANLB | ANLGR | ANLH | ANLN1 |
| ANLGR2 | ANLB | MANDT | ANLA | MANDT |
| ANLGR2 | ANLB | BUKRS | ANLA | BUKRS |
| ANLGR2 | ANLB | ANLGR | ANLA | ANLN1 |
| ANLGR2 | ANLB | ANLGR2 | ANLA | ANLN2 |
| ANLN1 | ANLB | MANDT | ANLH | MANDT |
| ANLN1 | ANLB | BUKRS | ANLH | BUKRS |
| ANLN1 | ANLB | ANLN1 | ANLH | ANLN1 |
| ANLN2 | ANLB | ANLN1 | ANLA | ANLN1 |
| ANLN2 | ANLB | ANLN2 | ANLA | ANLN2 |
| ANLN2 | ANLB | MANDT | ANLA | MANDT |
| ANLN2 | ANLB | BUKRS | ANLA | BUKRS |
| BUKRS | ANLB | MANDT | T001 | MANDT |
| BUKRS | ANLB | BUKRS | T001 | BUKRS |
| FELEI | ANLB | MANDT | T082A | MANDT |
| FELEI | RA01M | FEG_B | T082A | FEGTB |
| FELEI | ANLB | FELEI | T082A | FELEI |
| INVSL | ANLB | MANDT | T085 | MANDT |
| INVSL | T093C | AFAPL | T085 | AFAPL |
| INVSL | ANLB | INVSL | T085 | INVSL |
| J_1AARVKEY | ANLB | J_1AARVKEY | J_1AAA2 | J_1AARVKEY |
| J_1AARVKEY | * |  | J_1AAA2 | MANDT |
| J_1AARVKEY | * |  | J_1AAA2 | BUKRS |
| WBIND | ANLB | MANDT | T094A | MANDT |
| WBIND | ANLB | WBIND | T094A | WBIND |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/anlb.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
