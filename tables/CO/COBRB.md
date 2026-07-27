---
table_name: COBRB
module: CO
short_description: "Distribution Rules Settlement Rule Order Settlement"
source_url: https://leanx.eu/en/sap/table/cobrb.html
scraped_date: 2026-07-27
field_count: 59
key_field_count: 4
fk_relationship_count: 42
---

# COBRB — Distribution Rules Settlement Rule Order Settlement

## Overview
COBRB (Distribution Rules Settlement Rule Order Settlement) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link COBRB to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| OBJNR | Y | J_OBJNR | ONR00 | CHAR | 22 | 0 | Object number |
| BUREG | Y | BRSGR |  | NUMC | 3 | 0 | Distribution rule group |
| LFDNR | Y | BR_LFDNR |  | NUMC | 3 | 0 | Sequence number of distribution rule |
| PERBZ |  | PERBZ_LD |  | CHAR | 3 | 0 | Settlement type |
| URZUO |  | URZUO | TSC0D | CHAR | 3 | 0 | Source Assignment |
| GABJA |  | GABJA |  | NUMC | 4 | 0 | Valid-from year |
| GABPE |  | GABPE |  | NUMC | 3 | 0 | Valid-from period |
| GBISJ |  | GBISJ |  | NUMC | 4 | 0 | Valid-to year |
| GBISP |  | GBISP |  | NUMC | 3 | 0 | Valid to |
| PROZS |  | BRGPROZS |  | DEC | 5 | 2 | Settlement percentage rate |
| AQZIF |  | AQZIF |  | DEC | 10 | 0 | Equivalence number for order settlement |
| BMENG |  | BRGMENGE |  | QUAN | 15 | 3 | Quantity for settlement |
| BEINH |  | BRGMEINH | T006 | UNIT | 3 | 0 | Unit of measure |
| BETRR |  | BETRR |  | CURR | 15 | 2 | Amount for amount rule |
| BWAER |  | BRGBWAER | TCURC | CUKY | 5 | 0 | Currency for the amount in the amount rule |
| BRTYP |  | BRTYP |  | CHAR | 2 | 0 | Amount rule type |
| BREST |  | AMOUNTREST |  | CURR | 15 | 2 | Remaining Amount for Amount Settlement w. Amount Rule Cat. |
| ERSJA |  | ERSJA |  | NUMC | 4 | 0 | Year first used |
| ERSPE |  | ERSPE |  | NUMC | 3 | 0 | Period of first use |
| LETJA |  | LETJA |  | NUMC | 4 | 0 | Year last used |
| LETPE |  | LETPE |  | NUMC | 3 | 0 | Period of last use |
| ZINCL |  | DZINCL |  | CHAR | 1 | 0 | "Including overheads" - indicator |
| DFREG |  | DFREG | TKB2A | CHAR | 3 | 0 | Default Rule |
| AVORG |  | AVORG | TJ01 | CHAR | 4 | 0 | Settlement transaction |
| VERSN |  | VERSN |  | CHAR | 3 | 0 | Version |
| KONTY |  | KONTY |  | CHAR | 2 | 0 | Account assignment category |
| KOKRS |  | BRGKOKRS | TKA01 | CHAR | 4 | 0 | Controlling area of receiver |
| WERKS |  | WERKS_D |  | CHAR | 4 | 0 | Plant |
| GSBER |  | GSBER |  | CHAR | 4 | 0 | Business Area |
| BUKRS |  | BUKRS | T001 | CHAR | 4 | 0 | Company Code |
| HKONT |  | SAKNR | SKA1 | CHAR | 10 | 0 | G/L Account Number |
| PRCTR |  | PRCTR |  | CHAR | 10 | 0 | Profit Center |
| KOSTL |  | BRGKOSTL |  | CHAR | 10 | 0 | Receiver cost center |
| AUFNR |  | AUFNR | AUFK | CHAR | 12 | 0 | Order Number |
| PS_PSP_PNR |  | PS_PSP_PNR |  | NUMC | 8 | 0 | Work Breakdown Structure Element (WBS Element) |
| ANLN1 |  | ANLN1 |  | CHAR | 12 | 0 | Main Asset Number |
| ANLN2 |  | ANLN2 |  | CHAR | 4 | 0 | Asset Subnumber |
| MATNR |  | MATNR |  | CHAR | 18 | 0 | Material Number |
| BWTAR |  | BWTAR_D | T149D | CHAR | 10 | 0 | Valuation Type |
| NPLNR |  | NPLNR | AUFK | CHAR | 12 | 0 | Network Number for Account Assignment |
| AUFPL |  | CO_AUFPL |  | NUMC | 10 | 0 | Routing number of operations in the order |
| APLZL |  | CIM_COUNT |  | NUMC | 8 | 0 | Internal counter |
| PAOBJNR |  | RKEOBJNR |  | NUMC | 10 | 0 | Profitability Segment Number (CO-PA) |
| PASUBNR |  | RKESUBNR |  | NUMC | 4 | 0 | Profitability segment changes (CO-PA) |
| KDAUF |  | KDAUF | VBUK | CHAR | 10 | 0 | Sales Order Number |
| KDPOS |  | KDPOS |  | NUMC | 6 | 0 | Item Number in Sales Order |
| RECID |  | JV_RECIND | T8JJ | CHAR | 2 | 0 | Recovery Indicator |
| RIFIND |  | JV_RIFIND |  | CHAR | 1 | 0 | Derivation Rule for Recovery Indicator in Settlement (JV) |
| POSNR |  | CO_POSNR |  | NUMC | 4 | 0 | Order Item Number |
| KSTRG |  | KSTRG |  | CHAR | 12 | 0 | Cost Object |
| PRZNR |  | CO_PRZNR |  | CHAR | 12 | 0 | Business Process |
| REC_OBJNR1 |  | SREC_OBJNR | ONR00 | CHAR | 22 | 0 | Object number for settlement receiver |
| REC_OBJNR2 |  | SREC_OBJNR | ONR00 | CHAR | 22 | 0 | Object number for settlement receiver |
| MRULE |  | MANIPRULE | T8JL1 | CHAR | 4 | 0 | Manipulation Rule |
| EXTNR |  | COBR_EXTNR |  | NUMC | 3 | 0 | Distribution Rule Number |
| STRAT |  | CO_STRAT |  | NUMC | 3 | 0 | Method for Determining the Tracing Factor for Settlement |
| ANBWA |  | ANBWA | TABW | CHAR | 3 | 0 | Asset Transaction Type |
| SRSTRAT |  | SR_STRAT | TKB10SA | CHAR | 3 | 0 | Strategy for automatic generation of settlement rules |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| ANBWA | COBRB | ANBWA | TABW | BWASL |
| ANBWA | COBRB | MANDT | TABW | MANDT |
| AUFNR | COBRB | MANDT | AUFK | MANDT |
| AUFNR | COBRB | AUFNR | AUFK | AUFNR |
| AVORG | COBRB | AVORG | TJ01 | VRGNG |
| BEINH | COBRB | MANDT | T006 | MANDT |
| BEINH | COBRB | BEINH | T006 | MSEHI |
| BUKRS | COBRB | MANDT | T001 | MANDT |
| BUKRS | COBRB | BUKRS | T001 | BUKRS |
| BWAER | COBRB | MANDT | TCURC | MANDT |
| BWAER | COBRB | BWAER | TCURC | WAERS |
| BWTAR | COBRB | MANDT | T149D | MANDT |
| BWTAR | COBRB | BWTAR | T149D | BWTAR |
| DFREG | COBRB | MANDT | TKB2A | MANDT |
| DFREG | COBRB | DFREG | TKB2A | DFREG |
| HKONT | T001 | KTOPL | SKA1 | KTOPL |
| HKONT | COBRB | HKONT | SKA1 | SAKNR |
| HKONT | COBRB | MANDT | SKA1 | MANDT |
| KDAUF | COBRB | MANDT | VBUK | MANDT |
| KDAUF | COBRB | KDAUF | VBUK | VBELN |
| KOKRS | COBRB | KOKRS | TKA01 | KOKRS |
| KOKRS | COBRB | MANDT | TKA01 | MANDT |
| MANDT | COBRB | MANDT | T000 | MANDT |
| MRULE | COBRB | MANDT | T8JL1 | MANDT |
| MRULE | COBRB | KOKRS | T8JL1 | KOKRS |
| MRULE | COBRB | MRULE | T8JL1 | MRULE |
| NPLNR | COBRB | MANDT | AUFK | MANDT |
| NPLNR | COBRB | NPLNR | AUFK | AUFNR |
| OBJNR | COBRB | MANDT | ONR00 | MANDT |
| OBJNR | COBRB | OBJNR | ONR00 | OBJNR |
| RECID | COBRB | RECID | T8JJ | RECID |
| RECID | COBRB | MANDT | T8JJ | MANDT |
| RECID | COBRB | BUKRS | T8JJ | BUKRS |
| REC_OBJNR1 | COBRB | MANDT | ONR00 | MANDT |
| REC_OBJNR1 | COBRB | REC_OBJNR1 | ONR00 | OBJNR |
| REC_OBJNR2 | COBRB | MANDT | ONR00 | MANDT |
| REC_OBJNR2 | COBRB | REC_OBJNR2 | ONR00 | OBJNR |
| SRSTRAT | COBRB | SRSTRAT | TKB10SA | STRAT |
| URZUO | COBRA | URSCH | TSC0D | SCNAM |
| URZUO | COBRB | URZUO | TSC0D | SCZUO |
| URZUO | COBRB | MANDT | TSC0D | MANDT |
| URZUO | 'U' |  | TSC0D | SCTYP |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/cobrb.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
