---
table_name: ANLA
module: FI
short_description: "Asset Master Record Segment"
source_url: https://leanx.eu/en/sap/table/anla.html
scraped_date: 2026-07-27
field_count: 136
key_field_count: 4
fk_relationship_count: 55
---

# ANLA — Asset Master Record Segment

## Overview
ANLA (Asset Master Record Segment) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link ANLA to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT |  | CLNT | 3 | 0 | Client |
| BUKRS | Y | BUKRS | T093C | CHAR | 4 | 0 | Company Code |
| ANLN1 | Y | ANLN1 | ANLH | CHAR | 12 | 0 | Main Asset Number |
| ANLN2 | Y | ANLN2 |  | CHAR | 4 | 0 | Asset Subnumber |
| ANLKL |  | ANLKL | ANKA | CHAR | 8 | 0 | Asset Class |
| GEGST |  | GEGST |  | CHAR | 8 | 0 | Technical asset number |
| ANLAR |  | ANLAR |  | CHAR | 5 | 0 | Asset types |
| ERNAM |  | ERNAM |  | CHAR | 12 | 0 | Name of Person who Created the Object |
| ERDAT |  | ERDAT |  | DATS | 8 | 0 | Date on Which Record Was Created |
| AENAM |  | AENAM |  | CHAR | 12 | 0 | Name of Person Who Changed Object |
| AEDAT |  | AEDAT_ANLA |  | DATS | 8 | 0 | Changed on |
| XLOEV |  | XLOEV |  | CHAR | 1 | 0 | Indicator: Account marked for deletion? |
| XSPEB |  | XSPEB_ANLA |  | CHAR | 1 | 0 | Indicator: Asset Locked to Acquisition Postings |
| FELEI |  | FELEI |  | CHAR | 4 | 0 | Screen layout for Asset Accounting |
| KTOGR |  | KTOGR | T095A | CHAR | 8 | 0 | Account determination |
| XOPVW |  | OPVWA |  | CHAR | 1 | 0 | Asset under construct. with line item settlement |
| ANLTP |  | ANLTP |  | NUMC | 1 | 0 | Asset Category |
| ZUJHR |  | DZUJAHR |  | NUMC | 4 | 0 | Fiscal year in which first acquisition was posted |
| ZUPER |  | DZUPER |  | NUMC | 3 | 0 | Period in which first acquisition was posted |
| ZUGDT |  | DZUGDAT |  | DATS | 8 | 0 | Asset value date of the first posting |
| AKTIV |  | AKTIVD |  | DATS | 8 | 0 | Asset capitalization date |
| ABGDT |  | ABGDAT |  | DATS | 8 | 0 | Asset value date for the last retirement |
| DEAKT |  | DEAKT |  | DATS | 8 | 0 | Deactivation date |
| GPLAB |  | GPLAB |  | DATS | 8 | 0 | Planned retirement date |
| BSTDT |  | BSTDT |  | DATS | 8 | 0 | Asset purchase order date |
| ORD41 |  | ORD41 | T087 | CHAR | 4 | 0 | Evaluation group 1 |
| ORD42 |  | ORD42 | T087 | CHAR | 4 | 0 | Evaluation group 2 |
| ORD43 |  | ORD43 | T087 | CHAR | 4 | 0 | Evaluation group 3 |
| ORD44 |  | ORD44 | T087 | CHAR | 4 | 0 | Evaluation group 4 |
| ANLUE |  | ANLUE | T087U | CHAR | 12 | 0 | Asset super number |
| ZUAWA |  | DZUAWA | TZUN | CHAR | 3 | 0 | Key for sorting according to assignment numbers |
| ANEQK |  | ANEQK |  | NUMC | 1 | 0 | Indicator: Historical management |
| ANEQS |  | ANEQS |  | NUMC | 1 | 0 | Completeness indicator for the asset |
| LIFNR |  | AM_LIFNR | LFA1 | CHAR | 10 | 0 | Account number of vendor (other key word) |
| LAND1 |  | AM_LAND1 | T005 | CHAR | 3 | 0 | Asset's country of origin |
| LIEFE |  | LIEFE |  | CHAR | 30 | 0 | Name of asset supplier |
| HERST |  | HERST |  | CHAR | 30 | 0 | Manufacturer of asset |
| EIGKZ |  | EIGKZ | T097 | CHAR | 1 | 0 | Property indicator |
| AIBN1 |  | AIBN1 |  | CHAR | 12 | 0 | Original asset that was transferred |
| AIBN2 |  | AIBN2 |  | CHAR | 4 | 0 | Original asset that was transferred |
| AIBDT |  | AIBDT |  | DATS | 8 | 0 | Original acquisition date of AuC/ transferred asset |
| URJHR |  | URJHR |  | NUMC | 4 | 0 | Fiscal year of original acquisition |
| URWRT |  | URWRT |  | CURR | 13 | 2 | Original acquisition value |
| ANTEI |  | ANTEI |  | DEC | 5 | 2 | In-house production percentage |
| PROJN |  | PROJN |  | CHAR | 16 | 0 | Old: Project number : No longer used --> PS_POSNR |
| EAUFN |  | AM_AUFNR |  | CHAR | 12 | 0 | Investment Order |
| MEINS |  | MEINS | T006 | UNIT | 3 | 0 | Base Unit of Measure |
| MENGE |  | AM_MENGE |  | QUAN | 13 | 3 | Quantity |
| TYPBZ |  | TYPBZ_ANLA |  | CHAR | 15 | 0 | Asset type name |
| IZWEK |  | IZWEK | T087I | CHAR | 2 | 0 | Reason for investment |
| INKEN |  | INKEN |  | CHAR | 1 | 0 | Inventory indicator |
| IVDAT |  | IVDAT_ANLA |  | DATS | 8 | 0 | Last inventory date |
| INVZU |  | INVZU_ANLA |  | CHAR | 15 | 0 | Supplementary inventory specifications |
| VMGLI |  | VMGLI | T092 | CHAR | 4 | 0 | Property classification key |
| XVRMW |  | XVRMW |  | CHAR | 1 | 0 | Manual net worth tax value |
| WRTMA |  | WRTMA |  | CURR | 13 | 2 | Manual net worth tax value |
| EHWRT |  | EHWRT |  | CURR | 13 | 2 | Assessed value |
| AUFLA |  | AUFLA_ANLA |  | DATS | 8 | 0 | Date of conveyance |
| EHWZU |  | EHWZU_ANLA |  | DATS | 8 | 0 | Date of last notice of assessment |
| EHWNR |  | EHWNR_ANLA |  | CHAR | 16 | 0 | Tax number of the notice of assessment |
| GRUVO |  | GRUVO_ANLA |  | DATS | 8 | 0 | Land Register of |
| GREIN |  | GREIN_ANLA |  | DATS | 8 | 0 | Land register entry on |
| GRBND |  | GRBND_ANLA |  | CHAR | 5 | 0 | Land register volume |
| GRBLT |  | GRBLT_ANLA |  | CHAR | 5 | 0 | Land register page |
| GRLFD |  | GRLFD_ANLA |  | CHAR | 4 | 0 | Land register entry: Sequence number |
| FLURK |  | FLURK_ANLA |  | CHAR | 4 | 0 | Land register map number |
| FLURN |  | FLURN_ANLA |  | CHAR | 10 | 0 | Plot number |
| FIAMT |  | FIAMT |  | CHAR | 25 | 0 | Local tax office |
| STADT |  | ORT01_ANLA |  | CHAR | 25 | 0 | Municipality |
| GRUND |  | GRUND | T098 | CHAR | 3 | 0 | Reason for manual valuation of net assets |
| FEINS |  | FEINS | T006 | UNIT | 3 | 0 | Area unit |
| GRUFL |  | GRUFL |  | QUAN | 13 | 3 | Surface area |
| INVNR |  | INVNR_ANLA |  | CHAR | 25 | 0 | Inventory number |
| VBUND |  | RASSC | T880 | CHAR | 6 | 0 | Company ID of trading partner |
| SPRAS |  | SPRAS | T002 | LANG | 1 | 0 | Language Key |
| TXT50 |  | TXA50_ANLT |  | CHAR | 50 | 0 | Asset description |
| TXA50 |  | TXA50_MORE |  | CHAR | 50 | 0 | Additional asset description |
| XLTXID |  | XLTXID |  | CHAR | 1 | 0 | Indicator: Long text active |
| XVERID |  | XVERID |  | CHAR | 1 | 0 | Long text indicator:Property values |
| XTCHID |  | XTCHID |  | CHAR | 1 | 0 | Indicator: Technical view long text |
| XKALID |  | XKALID |  | CHAR | 1 | 0 | Indicator: Long text active |
| XHERID |  | XHERID |  | CHAR | 1 | 0 | Indicator: Long text for manufacturer/origin |
| XLEAID |  | XLEAID |  | CHAR | 1 | 0 | Indicator: Leasing data long text |
| LEAFI |  | LEAFI | LFA1 | CHAR | 10 | 0 | Leasing company |
| LVDAT |  | LVDAT |  | DATS | 8 | 0 | Leasing agreement date |
| LKDAT |  | LKDAT |  | DATS | 8 | 0 | Leasing agreement notice date |
| LEABG |  | LEABG |  | DATS | 8 | 0 | Lease start date |
| LEJAR |  | LEJAR |  | NUMC | 3 | 0 | Length of lease in years |
| LEPER |  | LEPER |  | NUMC | 3 | 0 | Length of lease in periods |
| LRYTH |  | LRYTH |  | NUMC | 3 | 0 | Lease payment cycle |
| LEGEB |  | LEGEB |  | CURR | 13 | 2 | Periodic lease payment paid to leasing company/lessor |
| LBASW |  | LBASW |  | CURR | 13 | 2 | Leasing base value as new |
| LKAUF |  | LKAUF |  | CURR | 13 | 2 | Leased asset purchase price |
| LMZIN |  | LMZIN |  | DEC | 7 | 4 | Leasing monthly interest rate (Capital Lease) |
| LZINS |  | LZINS |  | DEC | 7 | 4 | Leasing interest rate (capital lease) |
| LTZBW |  | LTZBW |  | DATS | 8 | 0 | Posting date of the last lease payment |
| LKUZA |  | LKUZA |  | CURR | 13 | 2 | Total of posted leasing payments |
| LKUZI |  | LKUZI |  | CURR | 13 | 2 | Total leasing interest posted |
| LLAVB |  | LLAVB |  | CURR | 13 | 2 | Total of long-term leasing liability |
| LEANZ |  | LEANZ |  | DEC | 5 | 0 | Number of lease payments |
| LVTNR |  | LVTNR |  | CHAR | 15 | 0 | Leasing agreement number |
| LETXT |  | LETXT |  | CHAR | 50 | 0 | Leasing data text |
| XAKTIV |  | XAKTIV |  | CHAR | 1 | 0 | Indicator: Capitalize fixed asset |
| ANUPD |  | ANUPD |  | CHAR | 1 | 0 | Indicator: Type of change to table |
| LBLNR |  | LBLNR |  | CHAR | 10 | 0 | No. of last document with which posting to asset was made |
| XV0DT |  | XV0DT |  | DATS | 8 | 0 | Change date: View 0 |
| XV0NM |  | XV0NM |  | CHAR | 12 | 0 | Name of person in charge, who changed View0 |
| XV1DT |  | XV1DT |  | DATS | 8 | 0 | Change date: View 1 |
| XV1NM |  | XV1NM |  | CHAR | 12 | 0 | Name of person in charge, who changed view 1 |
| XV2DT |  | XV2DT |  | DATS | 8 | 0 | Change date: View 2 |
| XV2NM |  | XV2NM |  | CHAR | 12 | 0 | Name of the person in charge, who changed view 2 |
| XV3DT |  | XV3DT |  | DATS | 8 | 0 | Change date: View 3 |
| XV3NM |  | XV3NM |  | CHAR | 12 | 0 | Name of the person in charge, who changed view 3 |
| XV4DT |  | XV4DT |  | DATS | 8 | 0 | Change date: View 4 |
| XV4NM |  | XV4NM |  | CHAR | 12 | 0 | Name of the person in charge, who changed view 4 |
| XV5DT |  | XV5DT |  | DATS | 8 | 0 | Change date:View 5 |
| XV5NM |  | XV5NM |  | CHAR | 12 | 0 | Name of the person in charge who changed view 5 |
| XV6DT |  | XV6DT |  | DATS | 8 | 0 | Change date:View 6 |
| XV6NM |  | XV6NM |  | CHAR | 12 | 0 | Name of the person in charge who changed view 6 |
| AIMMO |  | AIMMO |  | NUMC | 1 | 0 | Indicator: real estate |
| OBJNR |  | J_OBJNR | ONR00 | CHAR | 22 | 0 | Object number |
| LEART |  | LEART | T083L | CHAR | 2 | 0 | Leasing type |
| LVORS |  | LVORS |  | CHAR | 1 | 0 | Advance payments |
| GDLGRP |  | GDLGRP | T087G | CHAR | 8 | 0 | Evaluation group 5 |
| POSNR |  | AM_POSNR | PRPS | NUMC | 8 | 0 | WBS element investment project |
| XERWRT |  | XERWRT |  | CHAR | 1 | 0 | Indicator: Ignore memo value |
| XAFABCH |  | XAFABCH |  | CHAR | 1 | 0 | Asset acquired used |
| XANLGR |  | XANLGR_1 |  | CHAR | 1 | 0 | Indicator: Asset is a group asset |
| MCOA1 |  | MCOA1 |  | CHAR | 30 | 0 | Search term for matchcode search |
| XINVM |  | IM_XINVM |  | CHAR | 1 | 0 | Asset under Construction for Investment Measures |
| SERNR |  | AM_SERNR |  | CHAR | 18 | 0 | Serial number |
| UMWKZ |  | AM_UMWKZ | T087K | CHAR | 5 | 0 | Reason for environmental investment |
| LRVDAT |  | AM_LRVDAT |  | DATS | 8 | 0 | Date of last revaluation |
| ACT_CHANGE_PM |  | AAPM_ACT_CHANGE_PM |  | CHAR | 1 | 0 | Change Asset Master Record from Equipment Master |
| HAS_TDDP |  | HAS_TDDP |  | CHAR | 1 | 0 | Asset Has Time-Dependent Valuation Parameters in ANLBZA |
| LAST_REORG_DATE |  | FAA_LAST_REORG |  | DATS | 8 | 0 | Date of Last Reorganization |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| ANLKL | ANLA | MANDT | ANKA | MANDT |
| ANLKL | ANLA | ANLKL | ANKA | ANLKL |
| ANLN1 | ANLA | MANDT | ANLH | MANDT |
| ANLN1 | ANLA | BUKRS | ANLH | BUKRS |
| ANLN1 | ANLA | ANLN1 | ANLH | ANLN1 |
| ANLUE | ANLA | MANDT | T087U | MANDT |
| ANLUE | ANLA | ANLUE | T087U | ANLUE |
| BUKRS | ANLA | MANDT | T093C | MANDT |
| BUKRS | ANLA | BUKRS | T093C | BUKRS |
| EIGKZ | ANLA | MANDT | T097 | MANDT |
| EIGKZ | ANLA | EIGKZ | T097 | EIGKZ |
| FEINS | ANLA | MANDT | T006 | MANDT |
| FEINS | ANLA | FEINS | T006 | MSEHI |
| GDLGRP | ANLA | MANDT | T087G | MANDT |
| GDLGRP | ANLA | GDLGRP | T087G | GDLGRP |
| GRUND | ANLA | MANDT | T098 | MANDT |
| GRUND | ANLA | GRUND | T098 | GRUND |
| IZWEK | ANLA | MANDT | T087I | MANDT |
| IZWEK | ANLA | IZWEK | T087I | IZWEK |
| KTOGR | ANLA | MANDT | T095A | MANDT |
| KTOGR | ANLA | KTOGR | T095A | KTOGR |
| LAND1 | ANLA | MANDT | T005 | MANDT |
| LAND1 | ANLA | LAND1 | T005 | LAND1 |
| LEAFI | ANLA | LEAFI | LFA1 | LIFNR |
| LEAFI | ANLA | MANDT | LFA1 | MANDT |
| LEART | ANLA | MANDT | T083L | MANDT |
| LEART | ANLA | LEART | T083L | LEART |
| LIFNR | ANLA | MANDT | LFA1 | MANDT |
| LIFNR | ANLA | LIFNR | LFA1 | LIFNR |
| MEINS | ANLA | MANDT | T006 | MANDT |
| MEINS | ANLA | MEINS | T006 | MSEHI |
| OBJNR | ANLA | MANDT | ONR00 | MANDT |
| OBJNR | ANLA | OBJNR | ONR00 | OBJNR |
| ORD41 | ANLA | MANDT | T087 | MANDT |
| ORD41 | '1' |  | T087 | ORDNR |
| ORD41 | ANLA | ORD41 | T087 | ORD4X |
| ORD42 | ANLA | ORD42 | T087 | ORD4X |
| ORD42 | ANLA | MANDT | T087 | MANDT |
| ORD42 | '2' |  | T087 | ORDNR |
| ORD43 | ANLA | MANDT | T087 | MANDT |
| ORD43 | '3' |  | T087 | ORDNR |
| ORD43 | ANLA | ORD43 | T087 | ORD4X |
| ORD44 | '4' |  | T087 | ORDNR |
| ORD44 | ANLA | ORD44 | T087 | ORD4X |
| ORD44 | ANLA | MANDT | T087 | MANDT |
| POSNR | ANLA | MANDT | PRPS | MANDT |
| POSNR | ANLA | POSNR | PRPS | PSPNR |
| SPRAS | ANLA | SPRAS | T002 | SPRAS |
| UMWKZ | ANLA | MANDT | T087K | MANDT |
| UMWKZ | ANLA | UMWKZ | T087K | UMWKZ |
| VBUND | ANLA | MANDT | T880 | MANDT |
| VBUND | ANLA | VBUND | T880 | RCOMP |
| VMGLI | ANLA | VMGLI | T092 | VMGLI |
| VMGLI | ANLA | MANDT | T092 | MANDT |
| ZUAWA | ANLA | ZUAWA | TZUN | ZUAWA |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/anla.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
