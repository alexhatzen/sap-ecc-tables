---
table_name: ANKA
module: FI
short_description: "Asset classes: general data"
source_url: https://leanx.eu/en/sap/table/anka.html
scraped_date: 2026-07-27
field_count: 58
key_field_count: 2
fk_relationship_count: 44
---

# ANKA — Asset classes: general data

## Overview
ANKA (Asset classes: general data) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link ANKA to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT |  | CLNT | 3 | 0 | Client |
| ANLKL | Y | ANLKL |  | CHAR | 8 | 0 | Asset Class |
| ERNAM |  | ERNAM |  | CHAR | 12 | 0 | Name of Person who Created the Object |
| ERDAT |  | ERDAT |  | DATS | 8 | 0 | Date on Which Record Was Created |
| AENAM |  | AENAM |  | CHAR | 12 | 0 | Name of Person Who Changed Object |
| AEDAT |  | AEDAT_ANLA |  | DATS | 8 | 0 | Changed on |
| XLOEV |  | XLOEV_ANKA |  | CHAR | 1 | 0 | Ind.: Asseet class marked for deletion |
| XSPEA |  | XSPEA_ANKA |  | CHAR | 1 | 0 | Indicator: Asset class is blocked |
| XOPVW |  | OPVWA |  | CHAR | 1 | 0 | Asset under construct. with line item settlement |
| NUMKR |  | NUMKR |  | CHAR | 2 | 0 | Number range |
| KTOGR |  | KTOGR | T095A | CHAR | 8 | 0 | Account determination |
| ANKAR |  | ANKAR |  | CHAR | 16 | 0 | Layout set name for asset history |
| FELEI |  | FELEI | T082A | CHAR | 4 | 0 | Screen layout for Asset Accounting |
| BEGRU |  | BEGRU |  | CHAR | 4 | 0 | Authorization Group |
| ZUAWA |  | DZUAWA | TZUN | CHAR | 3 | 0 | Key for sorting according to assignment numbers |
| GSBER |  | GSBER | TGSB | CHAR | 4 | 0 | Business Area |
| WERKS |  | WERKS_D | T001W | CHAR | 4 | 0 | Plant |
| KOSTL |  | KOSTL |  | CHAR | 10 | 0 | Cost Center |
| LSTAR |  | LSTAR |  | CHAR | 6 | 0 | Activity Type |
| ANEQK |  | ANEQK |  | NUMC | 1 | 0 | Indicator: Historical management |
| ANEQS |  | ANEQS |  | NUMC | 1 | 0 | Completeness indicator for the asset |
| MACKZ |  | MACKZ |  | CHAR | 1 | 0 | Matchcode indicator |
| LAND1 |  | AM_LAND1 | T005 | CHAR | 3 | 0 | Asset's country of origin |
| LIFNR |  | AM_LIFNR | LFA1 | CHAR | 10 | 0 | Account number of vendor (other key word) |
| LIEFE |  | LIEFE |  | CHAR | 30 | 0 | Name of asset supplier |
| ANLUE |  | ANLUE | T087U | CHAR | 12 | 0 | Asset super number |
| EIGKZ |  | EIGKZ | T097 | CHAR | 1 | 0 | Property indicator |
| VMGLI |  | VMGLI | T092 | CHAR | 4 | 0 | Property classification key |
| XVRMW |  | XVRMW |  | CHAR | 1 | 0 | Manual net worth tax value |
| INVSL |  | INVSL |  | CHAR | 2 | 0 | Investment support key |
| ORD41 |  | ORD41 | T087 | CHAR | 4 | 0 | Evaluation group 1 |
| ORD42 |  | ORD42 | T087 | CHAR | 4 | 0 | Evaluation group 2 |
| ORD43 |  | ORD43 | T087 | CHAR | 4 | 0 | Evaluation group 3 |
| ORD44 |  | ORD44 | T087 | CHAR | 4 | 0 | Evaluation group 4 |
| IZWEK |  | IZWEK | T087I | CHAR | 2 | 0 | Reason for investment |
| HERST |  | HERST |  | CHAR | 30 | 0 | Manufacturer of asset |
| MEINS |  | MEINS | T006 | UNIT | 3 | 0 | Base Unit of Measure |
| FEINS |  | FEINS | T006 | UNIT | 3 | 0 | Area unit |
| INKEN |  | INKEN |  | CHAR | 1 | 0 | Inventory indicator |
| FIAMT |  | FIAMT |  | CHAR | 25 | 0 | Local tax office |
| STADT |  | ORT01_ANLA |  | CHAR | 25 | 0 | Municipality |
| ANLTP |  | ANLTP |  | NUMC | 1 | 0 | Asset Category |
| XUNTV |  | XUNTV |  | CHAR | 1 | 0 | External/internal asset subnumber assignment |
| XAKTIV |  | XAKTIV |  | CHAR | 1 | 0 | Indicator: Capitalize fixed asset |
| LEAFI |  | LEAFI |  | CHAR | 10 | 0 | Leasing company |
| LEJAR |  | LEJAR |  | NUMC | 3 | 0 | Length of lease in years |
| LEPER |  | LEPER |  | NUMC | 3 | 0 | Length of lease in periods |
| LRYTH |  | LRYTH |  | NUMC | 3 | 0 | Lease payment cycle |
| LMZIN |  | LMZIN |  | DEC | 7 | 4 | Leasing monthly interest rate (Capital Lease) |
| LEANZ |  | LEANZ |  | DEC | 5 | 0 | Number of lease payments |
| LETXT |  | LETXT |  | CHAR | 50 | 0 | Leasing data text |
| AIMMO |  | AIMMO |  | NUMC | 1 | 0 | Indicator: real estate |
| GDLGRP |  | GDLGRP | T087G | CHAR | 8 | 0 | Evaluation group 5 |
| XERWRT |  | XERWRT |  | CHAR | 1 | 0 | Indicator: Ignore memo value |
| XANLGR |  | XANLGR |  | CHAR | 1 | 0 | Indicator: asset class managed as group asset |
| XINVM |  | IM_XINVM |  | CHAR | 1 | 0 | Asset under Construction for Investment Measures |
| LEART |  | LEART | T083L | CHAR | 2 | 0 | Leasing type |
| ABGSL |  | IM_ABGR_SL | TKKAA | CHAR | 6 | 0 | Capitalization Key for Investment Measure |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| ABGSL | ANKA | MANDT | TKKAA | MANDT |
| ABGSL | ANKA | ABGSL | TKKAA | ABGSL |
| ANLUE | ANKA | ANLUE | T087U | ANLUE |
| ANLUE | ANKA | MANDT | T087U | MANDT |
| EIGKZ | ANKA | EIGKZ | T097 | EIGKZ |
| EIGKZ | ANKA | MANDT | T097 | MANDT |
| FEINS | ANKA | MANDT | T006 | MANDT |
| FEINS | ANKA | FEINS | T006 | MSEHI |
| FELEI | 'A' |  | T082A | FEGTB |
| FELEI | ANKA | FELEI | T082A | FELEI |
| FELEI | ANKA | MANDT | T082A | MANDT |
| GDLGRP | ANKA | MANDT | T087G | MANDT |
| GDLGRP | ANKA | GDLGRP | T087G | GDLGRP |
| GSBER | ANKA | MANDT | TGSB | MANDT |
| GSBER | ANKA | GSBER | TGSB | GSBER |
| IZWEK | ANKA | MANDT | T087I | MANDT |
| IZWEK | ANKA | IZWEK | T087I | IZWEK |
| KTOGR | ANKA | MANDT | T095A | MANDT |
| KTOGR | ANKA | KTOGR | T095A | KTOGR |
| LAND1 | ANKA | MANDT | T005 | MANDT |
| LAND1 | ANKA | LAND1 | T005 | LAND1 |
| LEART | ANKA | MANDT | T083L | MANDT |
| LEART | ANKA | LEART | T083L | LEART |
| LIFNR | ANKA | MANDT | LFA1 | MANDT |
| LIFNR | ANKA | LIFNR | LFA1 | LIFNR |
| MEINS | ANKA | MANDT | T006 | MANDT |
| MEINS | ANKA | MEINS | T006 | MSEHI |
| ORD41 | '1' |  | T087 | ORDNR |
| ORD41 | ANKA | ORD41 | T087 | ORD4X |
| ORD41 | ANKA | MANDT | T087 | MANDT |
| ORD42 | ANKA | MANDT | T087 | MANDT |
| ORD42 | '2' |  | T087 | ORDNR |
| ORD42 | ANKA | ORD42 | T087 | ORD4X |
| ORD43 | '3' |  | T087 | ORDNR |
| ORD43 | ANKA | ORD43 | T087 | ORD4X |
| ORD43 | ANKA | MANDT | T087 | MANDT |
| ORD44 | ANKA | MANDT | T087 | MANDT |
| ORD44 | '4' |  | T087 | ORDNR |
| ORD44 | ANKA | ORD44 | T087 | ORD4X |
| VMGLI | ANKA | MANDT | T092 | MANDT |
| VMGLI | ANKA | VMGLI | T092 | VMGLI |
| WERKS | ANKA | MANDT | T001W | MANDT |
| WERKS | ANKA | WERKS | T001W | WERKS |
| ZUAWA | ANKA | ZUAWA | TZUN | ZUAWA |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/anka.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
