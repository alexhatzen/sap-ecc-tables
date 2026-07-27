---
table_name: KONP
module: SD
short_description: "Conditions (Item)"
source_url: https://leanx.eu/en/sap/table/konp.html
scraped_date: 2026-07-27
field_count: 77
key_field_count: 3
fk_relationship_count: 38
---

# KONP — Conditions (Item)

## Overview
KONP (Conditions (Item)) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link KONP to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| KNUMH | Y | KNUMH |  | CHAR | 10 | 0 | Condition record number |
| KOPOS | Y | KOPOS |  | NUMC | 2 | 0 | Sequential number of the condition |
| KAPPL |  | KAPPL | T681A | CHAR | 2 | 0 | Application |
| KSCHL |  | KSCHA | T685 | CHAR | 4 | 0 | Condition type |
| KNUMT |  | KNUMT |  | CHAR | 10 | 0 | Number of texts |
| STFKZ |  | STFKZ |  | CHAR | 1 | 0 | Scale Type |
| KZBZG |  | KZBZG |  | CHAR | 1 | 0 | Scale basis indicator |
| KSTBM |  | KSTBM |  | QUAN | 15 | 3 | Condition scale quantity |
| KONMS |  | KONMS | T006 | UNIT | 3 | 0 | Condition scale unit of measure |
| KSTBW |  | KSTBW |  | CURR | 15 | 2 | Scale value |
| KONWS |  | KONWS | TCURC | CUKY | 5 | 0 | Scale currency |
| KRECH |  | KRECH |  | CHAR | 1 | 0 | Calculation type for condition |
| KBETR |  | KBETR_KOND |  | CURR | 11 | 2 | Rate (condition amount or percentage) where no scale exists |
| KONWA |  | KONWA | TCURC | CUKY | 5 | 0 | Rate unit (currency or percentage) |
| KPEIN |  | KPEIN |  | DEC | 5 | 0 | Condition pricing unit |
| KMEIN |  | KMEIN | T006 | UNIT | 3 | 0 | Condition unit |
| PRSCH |  | SCLGR |  | CHAR | 4 | 0 | Scale Group |
| KUMZA |  | KUMZA |  | DEC | 5 | 0 | Numerator for converting condition units to base units |
| KUMNE |  | KUMNE |  | DEC | 5 | 0 | Denominator for converting condition units to base units |
| MEINS |  | MEINS | T006 | UNIT | 3 | 0 | Base Unit of Measure |
| MXWRT |  | MXWRT |  | CURR | 11 | 2 | Lower limit of the condition rate/amount |
| GKWRT |  | GKWRT |  | CURR | 11 | 2 | Upper limit for the condition rate |
| PKWRT |  | PKWRT |  | CURR | 15 | 2 | Planned condition value |
| FKWRT |  | FKWRT |  | CURR | 15 | 2 | Cumulative guaranteed discount (not used) |
| RSWRT |  | RSWRT |  | CURR | 15 | 2 | Accumulated accruals values (not used) |
| KWAEH |  | KWAEH | TCURC | CUKY | 5 | 0 | Condition currency (for cumulation fields) |
| UKBAS |  | UKBAS |  | CURR | 15 | 2 | Planned condition basis |
| KZNEP |  | KZNEP | T686A | CHAR | 1 | 0 | Condition exclusion indicator |
| KUNNR |  | KUNNR | KNA1 | CHAR | 10 | 0 | Customer Number |
| LIFNR |  | LIFNR | LFA1 | CHAR | 10 | 0 | Account Number of Vendor or Creditor |
| MWSK1 |  | MWSKZ |  | CHAR | 2 | 0 | Tax on sales/purchases code |
| LOEVM_KO |  | LOEVM_KO |  | CHAR | 1 | 0 | Deletion Indicator for Condition Item |
| ZAEHK_IND |  | DZAEHK_IND |  | NUMC | 2 | 0 | Condition item index |
| BOMAT |  | BOMAT | MARA | CHAR | 18 | 0 | Material for rebate settlement |
| KBRUE |  | KBRUE |  | CURR | 11 | 2 | Accrual Amount |
| KSPAE |  | KSPAE |  | CHAR | 1 | 0 | Rebate was set up retroactively |
| BOSTA |  | BOSTA_CR |  | CHAR | 1 | 0 | Condition Record Status (Rebate) |
| KNUMA_PI |  | KNUMA_PI | KONA | CHAR | 10 | 0 | Promotion |
| KNUMA_AG |  | KNUMA_AG | KONA | CHAR | 10 | 0 | Sales deal |
| KNUMA_SQ |  | KNUMA_SQ | KONA | CHAR | 10 | 0 | Sales quote |
| VALTG |  | VALTG |  | NUMC | 2 | 0 | Additional value days |
| VALDT |  | VALDT |  | DATS | 8 | 0 | Fixed value date |
| ZTERM |  | DZTERM |  | CHAR | 4 | 0 | Terms of Payment Key |
| ANZAUF |  | ANZAUF |  | NUMC | 2 | 0 | Maximum number of sales orders per condition record |
| MIKBAS |  | MIKBAS |  | QUAN | 15 | 3 | Minimum condition base value |
| MXKBAS |  | MXKBAS |  | QUAN | 15 | 3 | Maximum condition base value |
| KOMXWRT |  | KOMXWRT |  | CURR | 13 | 2 | Maximum condition value |
| KLF_STG |  | KLF_STG |  | NUMC | 4 | 0 | Number of incremental scale |
| KLF_KAL |  | KLF_KAL |  | NUMC | 4 | 0 | Scale number for pricing |
| VKKAL |  | VKKAL |  | CHAR | 1 | 0 | Sales Price Calculation: Relevant to pricing |
| AKTNR |  | WAKTION |  | CHAR | 10 | 0 | Promotion |
| KNUMA_BO |  | KNUMA_BO | KONA | CHAR | 10 | 0 | Agreement (subsequent settlement) |
| MWSK2 |  | WT_WITHCD |  | CHAR | 2 | 0 | Withholding tax code |
| VERTT |  | RANTYP |  | CHAR | 1 | 0 | Contract Type |
| VERTN |  | RANL |  | CHAR | 13 | 0 | Contract Number |
| VBEWA |  | SBEWART | TZB0A | CHAR | 4 | 0 | Flow Type |
| MDFLG |  | MDFLG |  | CHAR | 1 | 0 | Indicator: Matrix maintenance |
| KFRST |  | KFRST |  | CHAR | 1 | 0 | Release status |
| UASTA |  | UASTA |  | CHAR | 1 | 0 | Status of business volume comparison for a condition |
| /BEV1/ECRTT |  | RANTYP |  | CHAR | 1 | 0 | Contract Type |
| /BEV1/ECRTN |  | RANL |  | CHAR | 13 | 0 | Contract Number |
| /BEV1/ECEWA |  | SBEWART |  | CHAR | 4 | 0 | Flow Type |
| OICHDOCNUM |  | OIRC_CHDOCNUM |  | CHAR | 10 | 0 | SSR price change document number |
| OIU_EP |  | OIU_EP |  | CHAR | 1 | 0 | Exploration and Production condition (PRA) |
| OIU_DMGRV |  | OIU_DMGRV |  | FLTP | 16 | 16 | Deemed gravity to override observed gravity in gravity eval. |
| OIU_DNTY |  | OIU_DENSTYP |  | CHAR | 1 | 0 | Density type |
| OIU_CLGRV |  | OIU_CLGRV |  | FLTP | 16 | 16 | Ceiling gravity to override gravity from transaction |
| OIU_FLGRV |  | OIU_FLGRV |  | FLTP | 16 | 16 | Floor gravity to override gravity from transaction |
| OIU_FLOOR |  | OIU_FLOOR |  | CURR | 11 | 2 | Floor rate for formula pricing |
| OIU_PERF |  | KPEIN |  | DEC | 5 | 0 | Condition pricing unit |
| OIU_CURF |  | OIU_CURR |  | CUKY | 5 | 0 | Currency for floor and ceiling rate |
| OIU_UOMF |  | OIU_UOMF |  | UNIT | 3 | 0 | Pricing UOM for floor rate |
| OIU_CEIL |  | OIU_CEIL |  | CURR | 11 | 2 | Ceiling rate for formula pricing |
| OIU_PERC |  | KPEIN |  | DEC | 5 | 0 | Condition pricing unit |
| OIU_CURC |  | OIU_CURR |  | CUKY | 5 | 0 | Currency for floor and ceiling rate |
| OIU_UOMC |  | OIU_UOMC |  | UNIT | 3 | 0 | Pricing UOM for ceiling rate |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| BOMAT | KONP | MANDT | MARA | MANDT |
| BOMAT | KONP | BOMAT | MARA | MATNR |
| KAPPL | KONP | KAPPL | T681A | KAPPL |
| KMEIN | KONP | KMEIN | T006 | MSEHI |
| KMEIN | KONP | MANDT | T006 | MANDT |
| KNUMA_AG | KONP | MANDT | KONA | MANDT |
| KNUMA_AG | KONP | KNUMA_AG | KONA | KNUMA |
| KNUMA_BO | KONP | MANDT | KONA | MANDT |
| KNUMA_BO | KONP | KNUMA_BO | KONA | KNUMA |
| KNUMA_PI | KONP | MANDT | KONA | MANDT |
| KNUMA_PI | KONP | KNUMA_PI | KONA | KNUMA |
| KNUMA_SQ | KONP | MANDT | KONA | MANDT |
| KNUMA_SQ | KONP | KNUMA_SQ | KONA | KNUMA |
| KONMS | KONP | MANDT | T006 | MANDT |
| KONMS | KONP | KONMS | T006 | MSEHI |
| KONWA | KONP | MANDT | TCURC | MANDT |
| KONWA | KONP | KONWA | TCURC | WAERS |
| KONWS | KONP | KONWS | TCURC | WAERS |
| KONWS | KONP | MANDT | TCURC | MANDT |
| KSCHL | KONP | MANDT | T685 | MANDT |
| KSCHL | 'A' |  | T685 | KVEWE |
| KSCHL | KONP | KAPPL | T685 | KAPPL |
| KSCHL | KONP | KSCHL | T685 | KSCHL |
| KUNNR | KONP | MANDT | KNA1 | MANDT |
| KUNNR | KONP | KUNNR | KNA1 | KUNNR |
| KWAEH | KONP | MANDT | TCURC | MANDT |
| KWAEH | KONP | KWAEH | TCURC | WAERS |
| KZNEP | KONP | KAPPL | T686A | KAPPL |
| KZNEP | KONP | KZNEP | T686A | KZNEP |
| KZNEP | KONP | MANDT | T686A | MANDT |
| LIFNR | KONP | LIFNR | LFA1 | LIFNR |
| LIFNR | KONP | MANDT | LFA1 | MANDT |
| MANDT | KONP | MANDT | T000 | MANDT |
| MEINS | KONP | MANDT | T006 | MANDT |
| MEINS | KONP | MEINS | T006 | MSEHI |
| VBEWA | KONP | MANDT | TZB0A | MANDT |
| VBEWA | KONP | VERTT | TZB0A | RANTYP |
| VBEWA | KONP | VBEWA | TZB0A | SBEWART |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/konp.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
