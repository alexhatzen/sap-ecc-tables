---
table_name: QMAT
module: QM
short_description: "Inspection type - material parameters"
source_url: https://leanx.eu/en/sap/table/qmat.html
scraped_date: 2026-07-27
field_count: 34
key_field_count: 4
fk_relationship_count: 13
---

# QMAT — Inspection type - material parameters

## Overview
QMAT (Inspection type - material parameters) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link QMAT to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| ART | Y | QPART | TQ30 | CHAR | 8 | 0 | Inspection Type |
| MATNR | Y | MATNR | MARA | CHAR | 18 | 0 | Material Number |
| WERKS | Y | WERKS_D | T001W | CHAR | 4 | 0 | Plant |
| PPL |  | QPPL |  | CHAR | 1 | 0 | Inspection with Task List |
| SPEZUEBER |  | QSPEZUEBER |  | CHAR | 1 | 0 | Inspect with Material Specification |
| CONF |  | QCONF |  | CHAR | 1 | 0 | Inspection Specifications from Configuration |
| TLS |  | QCHARG |  | CHAR | 1 | 0 | Inspection Specifications from Batch Determination |
| APP |  | QAPP_D |  | CHAR | 1 | 0 | Automatic Specification Assignment |
| MER |  | QMERK |  | CHAR | 1 | 0 | Inspect by Characteristics |
| INSMK |  | QINSMK |  | CHAR | 1 | 0 | Post to Inspection Stock |
| AVE |  | QAUTO_VE |  | CHAR | 1 | 0 | Automatic Usage Decision Planned |
| STICHPRVER |  | QSTPRVER |  | CHAR | 8 | 0 | Sampling Procedure |
| DYNREGEL |  | QDYNREGEL |  | CHAR | 3 | 0 | Dynamic Modification Rule |
| SPROZ |  | QSPROZ |  | DEC | 3 | 0 | Inspection Percentage |
| HPZ |  | QHPZ |  | CHAR | 1 | 0 | 100% Inspection |
| DYN |  | QDYN |  | CHAR | 1 | 0 | Skips Allowed |
| MPB |  | QMPB |  | CHAR | 1 | 0 | Enter the Sample Manually |
| MST |  | QMST |  | CHAR | 1 | 0 | Trigger Sample Calculation Manually |
| EIN |  | QEINZ |  | CHAR | 1 | 0 | Serial Number Management Possible |
| MPDAU |  | QMPDAU |  | DEC | 3 | 0 | Average Inspection Duration |
| CHG |  | Q1WELOS | TQ32C | CHAR | 1 | 0 | Control of Inspection Lot Creation (Lot Summary) |
| QKZVERF |  | QKZVERF | TQ06 | CHAR | 2 | 0 | Procedure for Calculating Quality Score |
| QPMAT |  | QAUSSCHUSS |  | DEC | 6 | 4 | Allowed Share of Scrap (Percent) in Inspection Lot |
| KZPRFKOST |  | QKZPRFKOST |  | CHAR | 1 | 0 | Record Appraisal Costs in Individual QM Order |
| AUFNR_CO |  | QAUFNR_CO | AUFK | CHAR | 12 | 0 | Order Number for Recording Appraisal Costs |
| AKTIV |  | QMATAKTIV |  | CHAR | 1 | 0 | Inspection Type - Material Combination is Active |
| APA |  | QAPA |  | CHAR | 1 | 0 | Preferred Inspection Type |
| AFR |  | QAFR |  | CHAR | 1 | 0 | Inspection for Handling Unit |
| MMA |  | Q_UNUSED01 |  | CHAR | 1 | 0 | Field Not Used as of 3.0 Field Reserved for SAP |
| FEH |  | Q_UNUSED01 |  | CHAR | 1 | 0 | Field Not Used as of 3.0 Field Reserved for SAP |
| PRFRQ |  | QPRFRQ |  | DEC | 3 | 0 | Field Not Used as of 3.0 Field Reserved for SAP |
| NKMPR |  | QNKMPR |  | DATS | 8 | 0 | Field Not Used as of 3.0 Field Reserved for SAP |
| MS_FLAG |  | Q_MS_FLG |  | CHAR | 1 | 0 | Indicator: Multiple Specifications |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| ART | QMAT | MANDT | TQ30 | MANDT |
| ART | QMAT | ART | TQ30 | ART |
| AUFNR_CO | QMAT | MANDT | AUFK | MANDT |
| AUFNR_CO | QMAT | AUFNR_CO | AUFK | AUFNR |
| CHG | TQ32 | HERKUNFT | TQ32C | HERKUNFT |
| CHG | QMAT | CHG | TQ32C | EINWELOS |
| MANDT | QMAT | MANDT | T000 | MANDT |
| MATNR | QMAT | MANDT | MARA | MANDT |
| MATNR | QMAT | MATNR | MARA | MATNR |
| QKZVERF | QMAT | MANDT | TQ06 | MANDT |
| QKZVERF | QMAT | QKZVERF | TQ06 | QKZVERF |
| WERKS | QMAT | WERKS | T001W | WERKS |
| WERKS | QMAT | MANDT | T001W | MANDT |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/qmat.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
