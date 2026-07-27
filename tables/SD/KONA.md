---
table_name: KONA
module: SD
short_description: "Agreements"
source_url: https://leanx.eu/en/sap/table/kona.html
scraped_date: 2026-07-27
field_count: 65
key_field_count: 2
fk_relationship_count: 67
---

# KONA — Agreements

## Overview
KONA (Agreements) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link KONA to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| KNUMA | Y | KNUMA |  | CHAR | 10 | 0 | Agreement (various conditions grouped together) |
| VKORG |  | VKORG | TVKO | CHAR | 4 | 0 | Sales Organization |
| VTWEG |  | VTWEG | TVKOV | CHAR | 2 | 0 | Distribution Channel |
| SPART |  | SPART | TVTA | CHAR | 2 | 0 | Division |
| VKBUR |  | VKBUR | TVKBZ | CHAR | 4 | 0 | Sales Office |
| VKGRP |  | VKGRP | TVBVK | CHAR | 3 | 0 | Sales Group |
| BOART |  | BOART | T6B1 | CHAR | 4 | 0 | Agreement type |
| ABTYP |  | BOABTYP |  | CHAR | 1 | 0 | Category of the rebate agreement |
| KAPPL |  | KAPPL | T681A | CHAR | 2 | 0 | Application |
| ERNAM |  | ERNAM |  | CHAR | 12 | 0 | Name of Person who Created the Object |
| ERDAT |  | ERDAT |  | DATS | 8 | 0 | Date on Which Record Was Created |
| ERZET |  | ERZET |  | TIMS | 6 | 0 | Entry time |
| AENAM |  | AENAM |  | CHAR | 12 | 0 | Name of Person Who Changed Object |
| AEDAT |  | AEDAT |  | DATS | 8 | 0 | Changed On |
| AEZET |  | AEZET |  | TIMS | 6 | 0 | Time last change was made |
| BONEM |  | BONEM | KNA1 | CHAR | 10 | 0 | Rebate recipient |
| WAERS |  | WAERS | TCURC | CUKY | 5 | 0 | Currency Key |
| MAXBO |  | MAXBO |  | CURR | 13 | 2 | Maximum rebate (not used) |
| ABREX |  | ABREX |  | CHAR | 20 | 0 | External description for agreement |
| EKORG |  | EKORG | T024E | CHAR | 4 | 0 | Purchasing Organization |
| BOLIF |  | BOGEW | LFA1 | CHAR | 10 | 0 | Condition granter |
| ABSPZ |  | ABSPZ |  | CHAR | 1 | 0 | Scope of verification level of rebate agreement |
| BOSTA |  | BOSTA |  | CHAR | 1 | 0 | Status of the agreement |
| DATAB |  | ABDATAB |  | DATS | 8 | 0 | Agreement valid-from date |
| DATBI |  | ABDATBI |  | DATS | 8 | 0 | Agreement valid-to date |
| KOBOG |  | KOBOG | T6B2 | CHAR | 4 | 0 | Condition type/table group for agreements |
| BOTEXT |  | BOTEXT |  | CHAR | 40 | 0 | Description of agreement (e.g. sales deal, promotion) |
| ZLSCH |  | DZLSCH | T042Z | CHAR | 1 | 0 | Payment Method |
| VALTG |  | VALTG |  | NUMC | 2 | 0 | Additional value days |
| VALDT |  | VALDT |  | DATS | 8 | 0 | Fixed value date |
| ZTERM |  | DZTERM |  | CHAR | 4 | 0 | Terms of Payment Key |
| UKNUMA |  | KNUMA_UEB | KONA | CHAR | 10 | 0 | Higher-level agreement |
| IDENT1 |  | WFCID1 | TFACD | CHAR | 2 | 0 | Settlement calendar for rebate arrangements |
| IDENT2 |  | WFCID2 | TFACD | CHAR | 2 | 0 | Arrangement calendar for rebate arrangements |
| UMNAM |  | UMNAM |  | CHAR | 12 | 0 | Person responsible for BVol. comparison f. final settlement |
| UMSDA |  | UMSDA |  | DATS | 8 | 0 | Date of last business volume comparison for final settlement |
| UMSAE |  | UMSAEF |  | CHAR | 1 | 0 | Business volume comparison required for final settlement |
| EKGRP |  | EKGRP | T024 | CHAR | 3 | 0 | Purchasing Group |
| AKTNR |  | WAKTION | WAKH | CHAR | 10 | 0 | Promotion |
| ABEIN |  | ABEIN |  | CHAR | 1 | 0 | Scope of statem. f. rebate arr. (Purchasing) -no longer used |
| BUKRS |  | BUKRS_AB | T001 | CHAR | 4 | 0 | Company code for subsequent settlement |
| VKNUMA |  | KNUMA_VOR | KONA | CHAR | 10 | 0 | Preceding arrangement for automatic renewal |
| FORZP |  | FORZP |  | CHAR | 1 | 0 | Subsequent settlement: time of LIS update |
| FOART |  | FOART_NA |  | CHAR | 1 | 0 | Subsequent settlement: update type (scale/condition basis) |
| IDENT3 |  | WFCID3 | TFACD | CHAR | 2 | 0 | Settlement periods for agreements |
| ABPAR |  | WABPAR |  | CHAR | 1 | 0 | Indicator for type of settlement partner (vendor/customer) |
| KFRST |  | KFRST |  | CHAR | 1 | 0 | Release status |
| ANGRP |  | ANGRP | TMAN2 | CHAR | 2 | 0 | Trigger Group Message Determination |
| ANBEDNFE |  | ANBEDNFE | TMAN3 | CHAR | 4 | 0 | Trigger condition, message determination |
| NAUMF_ENAW |  | NAUMF_ENAW | TMAB | CHAR | 2 | 0 | Default aggregation level "Detailed statement" |
| NAUMF_SNAW |  | NAUMF_SNAW | TMAB | CHAR | 2 | 0 | Default aggregation level "Statement of statistical data" |
| NAUMF_ANAW |  | NAUMF_ANAW | TMAB | CHAR | 2 | 0 | Default Summarization Level: "Statement of Settlement Docs" |
| UMSAEP |  | UMSAEP |  | CHAR | 1 | 0 | Business volume comparison required for parital settlement |
| UMNAMP |  | UMNAMP |  | CHAR | 12 | 0 | Pers. responsible for last BVol. comparison, partial settlm. |
| UMSDAP |  | UMSDAP |  | DATS | 8 | 0 | Date of last business vol. comparison for partial settlement |
| /BEV1/RBRTT |  | RANTYP |  | CHAR | 1 | 0 | Contract Type |
| /BEV1/RBRTN |  | RANL |  | CHAR | 13 | 0 | Contract Number |
| /BEV1/RBEWA |  | SBEWART |  | CHAR | 4 | 0 | Flow Type |
| BON_ENH_VAKEY |  | BON_ENH_VAKEY |  | CHAR | 1 | 0 | Indicates Enhanced Rebate Settlement |
| BON_ENH_INDIRECT |  | BON_ENH_INDIRECT |  | CHAR | 1 | 0 | Indicator for Indirect Settlement Types |
| BON_ENH_PERIOD_S |  | BON_ENH_PERIOD_S |  | CHAR | 1 | 0 | Indicates Periodic Settlement |
| BON_ENH_CTYP |  | RANTYP |  | CHAR | 1 | 0 | Contract Type |
| BON_ENH_CNO |  | RANL |  | CHAR | 13 | 0 | Contract Number |
| BON_ENH_TTYP |  | SBEWART |  | CHAR | 4 | 0 | Flow Type |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| AKTNR | KONA | MANDT | WAKH | MANDT |
| AKTNR | KONA | AKTNR | WAKH | AKTNR |
| ANBEDNFE | KONA | MANDT | TMAN3 | MANDT |
| ANBEDNFE | '60' |  | TMAN3 | ANOBJTYP |
| ANBEDNFE | KONA | ANGRP | TMAN3 | ANGRP |
| ANBEDNFE | KONA | ANBEDNFE | TMAN3 | ANBEDNFE |
| ANGRP | KONA | ANGRP | TMAN2 | ANGRP |
| ANGRP | KONA | MANDT | TMAN2 | MANDT |
| ANGRP | '60' |  | TMAN2 | ANOBJTYP |
| BOART | KONA | MANDT | T6B1 | MANDT |
| BOART | KONA | BOART | T6B1 | BOART |
| BOLIF | KONA | MANDT | LFA1 | MANDT |
| BOLIF | KONA | BOLIF | LFA1 | LIFNR |
| BONEM | KONA | MANDT | KNA1 | MANDT |
| BONEM | KONA | BONEM | KNA1 | KUNNR |
| BUKRS | KONA | MANDT | T001 | MANDT |
| BUKRS | KONA | BUKRS | T001 | BUKRS |
| EKGRP | KONA | MANDT | T024 | MANDT |
| EKGRP | KONA | EKGRP | T024 | EKGRP |
| EKORG | KONA | MANDT | T024E | MANDT |
| EKORG | KONA | EKORG | T024E | EKORG |
| IDENT1 | KONA | IDENT1 | TFACD | IDENT |
| IDENT2 | KONA | IDENT2 | TFACD | IDENT |
| IDENT3 | KONA | IDENT3 | TFACD | IDENT |
| KAPPL | KONA | KAPPL | T681A | KAPPL |
| KOBOG | KONA | KAPPL | T6B2 | KAPPL |
| KOBOG | KONA | KOBOG | T6B2 | KOBOG |
| KOBOG | KONA | MANDT | T6B2 | MANDT |
| MANDT | KONA | MANDT | T000 | MANDT |
| NAUMF_ANAW | KONA | NAUMF_ANAW | TMAB | NAUMF |
| NAUMF_ANAW | KONA | MANDT | TMAB | MANDT |
| NAUMF_ANAW | KONA | KAPPL | TMAB | KAPPL |
| NAUMF_ANAW | '03' |  | TMAB | CONDENSE_TYPE |
| NAUMF_ENAW | KONA | MANDT | TMAB | MANDT |
| NAUMF_ENAW | KONA | KAPPL | TMAB | KAPPL |
| NAUMF_ENAW | '01' |  | TMAB | CONDENSE_TYPE |
| NAUMF_ENAW | KONA | NAUMF_ENAW | TMAB | NAUMF |
| NAUMF_SNAW | KONA | KAPPL | TMAB | KAPPL |
| NAUMF_SNAW | '02' |  | TMAB | CONDENSE_TYPE |
| NAUMF_SNAW | KONA | NAUMF_SNAW | TMAB | NAUMF |
| NAUMF_SNAW | KONA | MANDT | TMAB | MANDT |
| SPART | KONA | SPART | TVTA | SPART |
| SPART | KONA | MANDT | TVTA | MANDT |
| SPART | KONA | VKORG | TVTA | VKORG |
| SPART | KONA | VTWEG | TVTA | VTWEG |
| UKNUMA | KONA | MANDT | KONA | MANDT |
| UKNUMA | KONA | UKNUMA | KONA | KNUMA |
| VKBUR | KONA | SPART | TVKBZ | SPART |
| VKBUR | KONA | VKBUR | TVKBZ | VKBUR |
| VKBUR | KONA | MANDT | TVKBZ | MANDT |
| VKBUR | KONA | VKORG | TVKBZ | VKORG |
| VKBUR | KONA | VTWEG | TVKBZ | VTWEG |
| VKGRP | KONA | MANDT | TVBVK | MANDT |
| VKGRP | KONA | VKBUR | TVBVK | VKBUR |
| VKGRP | KONA | VKGRP | TVBVK | VKGRP |
| VKNUMA | KONA | MANDT | KONA | MANDT |
| VKNUMA | KONA | VKNUMA | KONA | KNUMA |
| VKORG | KONA | MANDT | TVKO | MANDT |
| VKORG | KONA | VKORG | TVKO | VKORG |
| VTWEG | KONA | VKORG | TVKOV | VKORG |
| VTWEG | KONA | VTWEG | TVKOV | VTWEG |
| VTWEG | KONA | MANDT | TVKOV | MANDT |
| WAERS | KONA | MANDT | TCURC | MANDT |
| WAERS | KONA | WAERS | TCURC | WAERS |
| ZLSCH | T001 | LAND1 | T042Z | LAND1 |
| ZLSCH | KONA | ZLSCH | T042Z | ZLSCH |
| ZLSCH | KONA | MANDT | T042Z | MANDT |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/kona.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
