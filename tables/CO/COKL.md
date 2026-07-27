---
table_name: COKL
module: CO
short_description: "CO Object: Control Data for Activity Types"
source_url: https://leanx.eu/en/sap/table/cokl.html
scraped_date: 2026-07-27
field_count: 55
key_field_count: 5
fk_relationship_count: 46
---

# COKL — CO Object: Control Data for Activity Types

## Overview
COKL (CO Object: Control Data for Activity Types) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link COKL to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| LEDNR | Y | LEDNR |  | CHAR | 2 | 0 | Ledger for Controlling objects |
| OBJNR | Y | J_OBJNR | ONR00 | CHAR | 22 | 0 | Object number |
| GJAHR | Y | GJAHR |  | NUMC | 4 | 0 | Fiscal Year |
| VERSN | Y | VERSN | TKA09 | CHAR | 3 | 0 | Version |
| TARKZ |  | TARKZ | TKA10 | CHAR | 3 | 0 | Price Indicator: Calculate Allocation Price |
| VKSTA |  | VKSTA | CSKA | CHAR | 10 | 0 | Allocation Cost Element |
| AUFKZ |  | AUFKZ |  | CHAR | 1 | 0 | Indicator for allocation of activity-independent costs |
| AEQUI |  | AEQUI |  | DEC | 3 | 0 | Equivalence Numbers |
| WSLST |  | WSLPL |  | CHAR | 1 | 0 | Valuation Type for Planned Activity |
| WSKAP |  | WSKAP |  | CHAR | 1 | 0 | Valuation Type for Capacity |
| WSAUS |  | WSPML |  | CHAR | 1 | 0 | Valuation Type for Output |
| WSTKG |  | WSTKG |  | CHAR | 1 | 0 | Value determination type Fixed and variable price |
| WSTKF |  | WSTKF |  | CHAR | 1 | 0 | Value determination type Fixed price |
| FMLST |  | FMLPL |  | CHAR | 3 | 0 | Formula number planned activity |
| FMKAP |  | FMKAP |  | CHAR | 3 | 0 | Formula no. capacity |
| FMAUS |  | FMPML |  | CHAR | 3 | 0 | Formula number Output |
| FMTKG |  | FMTKG |  | CHAR | 3 | 0 | Formula number Fixed+variable price |
| FMTKF |  | FMTKF |  | CHAR | 3 | 0 | Formula number Fixed price |
| FCLST |  | FCLST | T821S | CHAR | 4 | 0 | Distribution Key: Plan Activity |
| FCKAP |  | FCKPZ | T821S | CHAR | 4 | 0 | Distribution Key: Capacity |
| FCAUS |  | FCAUS | T821S | CHAR | 4 | 0 | Distribution Key Output |
| FCAEQ |  | CO_FCXXX | T821S | CHAR | 4 | 0 | Distribution key |
| FCTKF |  | FCTKF | T821S | CHAR | 4 | 0 | Distribution Key: Fixed Price |
| FCTKV |  | CO_FCXXX | T821S | CHAR | 4 | 0 | Distribution key |
| FCTKG |  | FCTKG | T821S | CHAR | 4 | 0 | Distribution key total price |
| FCTOF |  | CO_FCXXX | T821S | CHAR | 4 | 0 | Distribution key |
| FCTOV |  | CO_FCXXX | T821S | CHAR | 4 | 0 | Distribution key |
| FCTOG |  | CO_FCXXX | T821S | CHAR | 4 | 0 | Distribution key |
| KKART |  | CO_KKART |  | CHAR | 4 | 0 | Costing variant |
| KALNR |  | CO_KALNR |  | NUMC | 12 | 0 | Cost Estimate Number |
| TXFLG |  | TXFLG |  | CHAR | 1 | 0 | Text indicator |
| KVEWE |  | KVEWE | T681V | CHAR | 1 | 0 | Usage of the condition table |
| KAPPL |  | KAPPL | T681A | CHAR | 2 | 0 | Application |
| KALSM |  | KALSM_D | T683 | CHAR | 6 | 0 | Procedure (Pricing, Output Control, Acct. Det., Costing,...) |
| PFSCHL |  | PFSCHL |  | CHAR | 6 | 0 | Pricing key |
| ABWCHKZ |  | ABWCHKZ |  | CHAR | 1 | 0 | Indicator for charging of variances |
| LLSTAR |  | LLSTAR |  | CHAR | 1 | 0 | Ind.: Activity type is control activity type? |
| KLSTAR |  | KLSTAR |  | CHAR | 1 | 0 | Ind.: Activity type is used in dependency for dep. costs? |
| RZLSTAR |  | LSTAR | CSLA | CHAR | 6 | 0 | Activity Type |
| RZLST |  | RZLPL |  | QUAN | 15 | 3 | Dep. activity qty. per unit of activity |
| RZKAP |  | RZKAP |  | QUAN | 15 | 3 | Recipe capacity per unit of activity |
| RZAUS |  | RZPML |  | QUAN | 15 | 3 | Dep. output quantity per unit of activity |
| RZFKT |  | RZFKT |  | DEC | 9 | 2 | Recipe factor |
| RZPRZ |  | RZPRZ |  | DEC | 9 | 2 | Depend.percentage |
| YRATE |  | CO_YRATE |  | CHAR | 1 | 0 | Price Calculation with Period-Based Average Prices |
| FIXVO |  | CO_FIXVO |  | CHAR | 1 | 0 | Predistribution of fixed costs for acty type/bus. process |
| TARKZ_I |  | CO_TARKZ_I | TKA10 | CHAR | 3 | 0 | Indicator: Actual Allocation Price |
| LATYP |  | LATYP |  | CHAR | 1 | 0 | Activity Type Category |
| LATYPI |  | LATYPI |  | CHAR | 1 | 0 | Variant Activity Type Category for Actual Postings |
| SWSMH |  | CO_SWSMH | TKA12 | CHAR | 3 | 0 | Cost component splitting switching structure |
| CI_KLVAR |  | COI_KLVAR |  | CHAR | 4 | 0 | Costing variant for cost component splitting |
| CI_KALNR |  | COI_KALNR |  | NUMC | 12 | 0 | Cost estimate number - cost component splitting |
| MANIST |  | CO_MANIST |  | CHAR | 1 | 0 | Indicator: Confirm quantity manually in actual |
| MANPLAN |  | CO_MANPLAN |  | CHAR | 1 | 0 | Indicator: Plan quantity manually set. |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| FCAEQ | COKL | MANDT | T821S | MANDT |
| FCAEQ | COKL | FCAEQ | T821S | SPRED |
| FCAUS | COKL | MANDT | T821S | MANDT |
| FCAUS | COKL | FCAUS | T821S | SPRED |
| FCKAP | COKL | MANDT | T821S | MANDT |
| FCKAP | COKL | FCKAP | T821S | SPRED |
| FCLST | COKL | MANDT | T821S | MANDT |
| FCLST | COKL | FCLST | T821S | SPRED |
| FCTKF | COKL | MANDT | T821S | MANDT |
| FCTKF | COKL | FCTKF | T821S | SPRED |
| FCTKG | COKL | FCTKG | T821S | SPRED |
| FCTKG | COKL | MANDT | T821S | MANDT |
| FCTKV | COKL | MANDT | T821S | MANDT |
| FCTKV | COKL | FCTKV | T821S | SPRED |
| FCTOF | COKL | MANDT | T821S | MANDT |
| FCTOF | COKL | FCTOF | T821S | SPRED |
| FCTOG | COKL | MANDT | T821S | MANDT |
| FCTOG | COKL | FCTOG | T821S | SPRED |
| FCTOV | COKL | MANDT | T821S | MANDT |
| FCTOV | COKL | FCTOV | T821S | SPRED |
| KALSM | COKL | MANDT | T683 | MANDT |
| KALSM | COKL | KVEWE | T683 | KVEWE |
| KALSM | COKL | KAPPL | T683 | KAPPL |
| KALSM | COKL | KALSM | T683 | KALSM |
| KAPPL | COKL | KAPPL | T681A | KAPPL |
| KVEWE | COKL | KVEWE | T681V | KVEWE |
| MANDT | COKL | MANDT | T000 | MANDT |
| OBJNR | COKL | MANDT | ONR00 | MANDT |
| OBJNR | COKL | OBJNR | ONR00 | OBJNR |
| RZLSTAR | SYST | DATUM | CSLA | DATBI |
| RZLSTAR | COKL | MANDT | CSLA | MANDT |
| RZLSTAR | TKA01 | KOKRS | CSLA | KOKRS |
| RZLSTAR | COKL | RZLSTAR | CSLA | LSTAR |
| SWSMH | COKL | MANDT | TKA12 | MANDT |
| SWSMH | TKA07 | ELEHK | TKA12 | ELEHK |
| SWSMH | COKL | SWSMH | TKA12 | SWSMH |
| TARKZ | COKL | MANDT | TKA10 | MANDT |
| TARKZ | COKL | TARKZ | TKA10 | TARKZ |
| TARKZ_I | COKL | MANDT | TKA10 | MANDT |
| TARKZ_I | COKL | TARKZ_I | TKA10 | TARKZ |
| VERSN | COKL | VERSN | TKA09 | VERSN |
| VERSN | COKL | MANDT | TKA09 | MANDT |
| VERSN | TKA01 | KOKRS | TKA09 | KOKRS |
| VKSTA | COKL | MANDT | CSKA | MANDT |
| VKSTA | TKA01 | KTOPL | CSKA | KTOPL |
| VKSTA | COKL | VKSTA | CSKA | KSTAR |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/cokl.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
