---
table_name: KEKO
module: CO
short_description: "Product Costing - Header Data"
source_url: https://leanx.eu/en/sap/table/keko.html
scraped_date: 2026-07-27
field_count: 137
key_field_count: 8
fk_relationship_count: 47
---

# KEKO — Product Costing - Header Data

## Overview
KEKO (Product Costing - Header Data) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link KEKO to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT |  | CLNT | 3 | 0 | Client |
| BZOBJ | Y | CK_OBJ |  | CHAR | 1 | 0 | Reference Object |
| KALNR | Y | CK_KALNR1 | CKHS | NUMC | 12 | 0 | Cost Estimate Number - Product Costing |
| KALKA | Y | CK_KALKA |  | CHAR | 2 | 0 | Costing Type |
| KADKY | Y | CK_KADKY |  | DATS | 8 | 0 | Costing Date (Key) |
| TVERS | Y | CK_TVERS |  | NUMC | 2 | 0 | Costing Version |
| BWVAR | Y | CK_BWVAR | TCK05 | CHAR | 3 | 0 | Valuation Variant in Costing |
| KKZMA | Y | CK_KKZMA |  | CHAR | 1 | 0 | Costs Entered Manually in Additive or Automatic Cost Est. |
| MATNR |  | MATNR | MARA | CHAR | 18 | 0 | Material Number |
| WERKS |  | WERKS_D | T001W | CHAR | 4 | 0 | Plant |
| BWKEY |  | BWKEY | T001K | CHAR | 4 | 0 | Valuation Area |
| BWTAR |  | BWTAR_D | T149D | CHAR | 10 | 0 | Valuation Type |
| KOKRS |  | KOKRS | TKA01 | CHAR | 4 | 0 | Controlling Area |
| KADAT |  | CK_ABDAT |  | DATS | 8 | 0 | Costing Date From |
| BIDAT |  | CK_BIDAT |  | DATS | 8 | 0 | Costing Date To |
| KADAM |  | CK_ABDAT |  | DATS | 8 | 0 | Costing Date From |
| BIDAM |  | CK_BIDAT |  | DATS | 8 | 0 | Costing Date To |
| BWDAT |  | CK_BWDAT |  | DATS | 8 | 0 | Valuation Date of a Cost Estimate |
| ALDAT |  | CK_BRDAT |  | DATS | 8 | 0 | Quantity Structure Date for Costing |
| BEDAT |  | CK_BEDAT |  | DATS | 8 | 0 | Requirements Date |
| VERID |  | VERID |  | CHAR | 4 | 0 | Production Version |
| STNUM |  | STNUM |  | CHAR | 8 | 0 | Bill of material |
| STLAN |  | STLAN |  | CHAR | 1 | 0 | BOM Usage |
| STALT |  | STALT |  | CHAR | 2 | 0 | Alternative BOM |
| STCNT |  | CIM_COUNT |  | NUMC | 8 | 0 | Internal counter |
| PLNNR |  | PLNNR |  | CHAR | 8 | 0 | Key for Task List Group |
| PLNTY |  | PLNTY |  | CHAR | 1 | 0 | Task List Type |
| PLNAL |  | PLNAL |  | CHAR | 2 | 0 | Group Counter |
| PLNCT |  | CIM_COUNT |  | NUMC | 8 | 0 | Internal counter |
| LOEKZ |  | CK_LOEKZ |  | CHAR | 1 | 0 | Deletion Indicator for Product Costing |
| LOSGR |  | CK_LOSGR |  | QUAN | 13 | 3 | Lot Size for Product Costing |
| MEINS |  | CK_MEINH_BEW | T006 | UNIT | 3 | 0 | Valuation Unit of Measure |
| ERFNM |  | CK_KALKUSR |  | CHAR | 12 | 0 | Costed by User |
| ERFMA |  | CK_ERFMA |  | CHAR | 12 | 0 | User ID of Person Who Created Additive Cost Estimate |
| CPUDT |  | CK_CPUDT |  | DATS | 8 | 0 | Date on Which Cost Estimate Was Created |
| CPUDM |  | CK_CPUDM |  | DATS | 8 | 0 | Date on Which Additive Cost Estimate Was Saved |
| CPUTIME |  | SYUZEIT |  | TIMS | 6 | 0 | System Time |
| FEH_ANZ |  | CK_FEH_ANZ |  | INT4 | 10 | 0 | No. System Messages in Selection/Qty Structure Determination |
| FEH_K_ANZ |  | CK_FEH_ANK |  | INT4 | 10 | 0 | Number of System Messages in Costing |
| FEH_STA |  | CK_FEH_STA |  | CHAR | 2 | 0 | Costing Status |
| MAXMSG |  | SYMSGTY |  | CHAR | 1 | 0 | Message Type |
| FREIG |  | CK_FREIG |  | CHAR | 1 | 0 | Release of Standard Cost Estimate |
| MKALK |  | CK_MKALK |  | CHAR | 1 | 0 | Mixed Costing Indicator |
| BALTKZ |  | CK_BALT_FLAG |  | CHAR | 1 | 0 | Cost Estimate for a Procurement Alternative |
| KALNR_BA |  | CKKALNRBA |  | NUMC | 12 | 0 | Cost Estimate Number of Procurement Alternative |
| BTYP |  | CKML_BTYP |  | CHAR | 4 | 0 | Process Category |
| MISCH_VERH |  | CK_MISCHVERH |  | DEC | 13 | 3 | Mixed Costing: Mixing Ratio |
| BWVAR_BA |  | CK_BWVAR_BA |  | CHAR | 3 | 0 | Valuation Variant of Procurement Alternative |
| PLSCN |  | PLSCN |  | NUMC | 3 | 0 | Planning Scenario of Long-Term Planning |
| PLMNG |  | CKI_PLMNG |  | QUAN | 15 | 3 | Production Plan Quantity Transferred to the Cost Estimate |
| SOBSL |  | CK_SOBSK |  | CHAR | 2 | 0 | Special Procurement Key for the Costing Object |
| SOBES |  | SOBES |  | CHAR | 1 | 0 | Special procurement type |
| SOWRK |  | CK_SOWRK |  | CHAR | 4 | 0 | Special Procurement Plant - Costing |
| SOBWT |  | CK_SOBWT |  | CHAR | 10 | 0 | Valuation Type from Special Procurement |
| SODIR |  | CLCOR |  | CHAR | 1 | 0 | Indicator for direct production (collective order) |
| SODUM |  | DUMPS |  | CHAR | 1 | 0 | Phantom item indicator |
| KALSM |  | CK_KALSM | T683 | CHAR | 6 | 0 | Costing Sheet for Calculating Overhead |
| AUFZA |  | AUFZA |  | CHAR | 1 | 0 | Overhead type |
| BWSMR |  | CK_BWSMR |  | CHAR | 1 | 0 | Valuation Strategy for Raw Materials and Purchased Parts |
| SUBSTRAT |  | CK_SUBSTRAT |  | CHAR | 1 | 0 | Substrategy for Material Valuat. with Purchasing Info Record |
| KLVAR |  | CK_KLVAR | TCK03 | CHAR | 4 | 0 | Costing Variant |
| KOSGR |  | CK_KOSGR | TCK14 | CHAR | 10 | 0 | Costing Overhead Group |
| ZSCHL |  | AUFZSCHL | TKZSL | CHAR | 6 | 0 | Overhead key |
| POPER |  | POPER |  | NUMC | 3 | 0 | Posting period |
| BDATJ |  | BDATJ |  | NUMC | 4 | 0 | Posting Date YYYY |
| STKOZ |  | CIM_COUNT |  | NUMC | 8 | 0 | Internal counter |
| ZAEHL |  | CIM_COUNT |  | NUMC | 8 | 0 | Internal counter |
| TOPKA |  | CK_TOPKA |  | CHAR | 1 | 0 | Top Cost Estimate (Point-of-Entry Position) |
| CMF_NR |  | CMF_NR |  | NUMC | 12 | 0 | Error Management Number |
| OCS_COUNT |  | CMF_OCSCNT |  | NUMC | 5 | 0 | Number of OCS Messages Sent |
| OBJNR |  | J_OBJNR |  | CHAR | 22 | 0 | Object number |
| ERZKA |  | CK_ERZKA |  | CHAR | 1 | 0 | Cost Estimate Created with Product Costing |
| LOSAU |  | CK_LOSAU |  | QUAN | 13 | 3 | Lot Size Taking Scrap into Account |
| AUSID |  | CK_AUSID |  | CHAR | 1 | 0 | Assembly/Operation Scrap Included |
| AUSSS |  | AUSSS |  | DEC | 5 | 2 | Assembly scrap in percent |
| SAPRL |  | KK_SAPRL |  | CHAR | 4 | 0 | Release the document as it was last saved |
| KZROH |  | CK_KZROH |  | CHAR | 1 | 0 | Material Component |
| AUFPL |  | CK_AUFPL |  | NUMC | 10 | 0 | Routing No. for Operations with Non-Order-Related Production |
| CUOBJ |  | CK_CUOBJ |  | NUMC | 18 | 0 | Object Number for Conf. Objects |
| CUOBJID |  | CK_CUOBJID |  | CHAR | 1 | 0 | Indicator for Configurable Objects |
| TECHS |  | TECHS |  | CHAR | 12 | 0 | Parameter Variant/Standard Variant |
| TYPE |  | CK_TYPE | MARA | CHAR | 18 | 0 | Configured Material (Variant) |
| WRKLT |  | CK_WRKLT |  | CHAR | 4 | 0 | Plant (Variant) |
| VORMDAT |  | CK_VORMDAT |  | DATS | 8 | 0 | Date on Which Cost Estimate Was Marked |
| VORMUSR |  | CK_VORMUSR |  | CHAR | 12 | 0 | User Who Marked Cost Estimate in Material Master |
| FREIDAT |  | CK_FREIDAT |  | DATS | 8 | 0 | Date on Which Cost Estimate Released in Material Master |
| FREIUSR |  | CK_FREIUSR |  | CHAR | 12 | 0 | User Who Released Cost Estimate in Material Master Record |
| UEBID |  | CK_UEBID |  | CHAR | 4 | 0 | Transfer Control |
| PROZESS |  | CK_PROZESS |  | CHAR | 18 | 0 | Process Through Which Co-Product Was Costed |
| PR_VERID |  | CK_VERID | MKAL | CHAR | 4 | 0 | Production Version To Be Costed |
| CSPLIT |  | CSPLIT |  | CHAR | 4 | 0 | Apportionment Structure |
| KZKUP |  | KZKUPMAT |  | CHAR | 1 | 0 | Indicator: Material can be co-product |
| FXPRU |  | CK_FIXPRKU |  | CHAR | 1 | 0 | Fixed-Price Co-Product |
| CFXPR |  | CK_CONTFIXPRICE |  | CHAR | 1 | 0 | Cost Estimate Contains Fixed-Price Co-Products |
| ZIFFR |  | CK_ZIFFR |  | DEC | 3 | 0 | Equivalence Number |
| SUMZIFFR |  | CK_SUMZIFFR |  | DEC | 5 | 0 | Sum of Equivalence Numbers of Co-Products for a Process |
| AFAKT |  | CK_SPLITFAC |  | FLTP | 16 | 16 | Costg.: Apportionment Factor for Itemiz. Line in Joint Prod. |
| VBELN |  | VBELN |  | CHAR | 10 | 0 | Sales and Distribution Document Number |
| POSNR |  | POSNR |  | NUMC | 6 | 0 | Item number of the SD document |
| PSPNR |  | WB_POSNR |  | NUMC | 8 | 0 | Work Breakdown Structure Element (WBS element) |
| SBDKZ |  | SBDKZ |  | CHAR | 1 | 0 | Dependent requirements ind. for individual and coll. reqmts |
| MLMAA |  | CK_ML_MAAC |  | CHAR | 1 | 0 | Material ledger activated at material level |
| BESKZ |  | BESKZ |  | CHAR | 1 | 0 | Procurement Type |
| DISST |  | DISST |  | CHAR | 3 | 0 | Low-Level Code |
| KALST |  | CK_KALST |  | NUMC | 4 | 0 | Costing Level |
| TEMPLATE |  | ABC_TEMPL |  | CHAR | 10 | 0 | Template |
| PATNR |  | NKPRTN |  | NUMC | 6 | 0 | Partner number for costing |
| PART_VRSN |  | CK_PARVRSN |  | NUMC | 2 | 0 | Partner Version |
| ELEHK |  | CK_ELESMHK |  | CHAR | 2 | 0 | Cost Component Structure - CGM and Sales/Administr. Costs |
| ELEHKNS |  | CK_ELESMNS |  | CHAR | 2 | 0 | Cost Component Structure for Auxiliary Cost Component Split |
| VOCNT |  | CK_VOCNT |  | NUMC | 1 | 0 | Counter for Marking a Cost Estimate |
| GSBER |  | GSBER |  | CHAR | 4 | 0 | Business Area |
| PRCTR |  | PRCTR |  | CHAR | 10 | 0 | Profit Center |
| TPVAR |  | TPVARIANT | TPVAR1 | CHAR | 3 | 0 | Variant for Finding Transfer Price |
| KURST |  | KURST | TCURV | CHAR | 4 | 0 | Exchange Rate Type |
| MGTYP |  | CKML_MGTYP | CKMLMV006 | CHAR | 5 | 0 | Quantity Structure Type |
| HWAER |  | HWAER |  | CUKY | 5 | 0 | Local Currency |
| FWAER_KPF |  | WAERS |  | CUKY | 5 | 0 | Currency Key |
| REFID |  | CK_REFID |  | NUMC | 2 | 0 | Reference Variant |
| MEINH_WS |  | LRMEI_WS |  | UNIT | 3 | 0 | Batch-specific matl unit of measure (proportion/prod. unit) |
| KZWSO |  | KZWSO |  | CHAR | 1 | 0 | Units of measure usage |
| ASL |  | CK_ASL |  | CHAR | 1 | 0 | Cost Estimate of an Order BOM |
| KALAID |  | CK_KALAID |  | CHAR | 8 | 0 | Name of Costing Run |
| KALADAT |  | CK_KALADAT |  | DATS | 8 | 0 | Costing Run Date |
| OTYP |  | CKML_OTYP |  | CHAR | 2 | 0 | Object Type |
| BAPI_CREATED |  | CK_BAPI |  | CHAR | 1 | 0 | Cost Estimate Generated by BAPI |
| /CWM/XCWMAT |  | /CWM/XCWMAT |  | CHAR | 1 | 0 | Material Is Activated for Catch Weight |
| /CWM/LOSGR_BAS |  | /CWM/CK_LOSGR_BAS |  | QUAN | 13 | 3 | Costing Lot Size in Base Unit of Measure |
| /CWM/MEINH_BAS |  | MEINS |  | UNIT | 3 | 0 | Base Unit of Measure |
| /CWM/LOSGR_BEW |  | /CWM/CK_LOSGR_BEW |  | QUAN | 13 | 3 | Costing Lot Size in Valuation Unit of Measure |
| /CWM/MEINH_BEW |  | /CWM/CK_MEINH_BEW |  | UNIT | 3 | 0 | Valuation Unit of Measure |
| CRULE |  | CSPLITRULE |  | CHAR | 1 | 0 | Cost Apportionment Methods |
| BWSMR_PR_LABEL |  | CON_FIN_PRICE_LABEL |  | CHAR | 3 | 0 | Price Type |
| CON_FIN_UPDT_DAY |  | CON_FIN_CK_UPDTM_DAY |  | CHAR | 1 | 0 | Key Date Costing with Release Status Possible |
| CON_FIN_PR_UPDT |  | CON_FIN_CK_PR_UPDT |  | CHAR | 1 | 0 | Cost Estimate Updated Price in Price Table |
| PRICE_LABEL |  | CON_FIN_PRICE_LABEL |  | CHAR | 3 | 0 | Price Type |
| PRICE_LABEL_VIEW |  | CK_SICHT |  | NUMC | 2 | 0 | Cost Component View |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| BWKEY | KEKO | MANDT | T001K | MANDT |
| BWKEY | KEKO | BWKEY | T001K | BWKEY |
| BWTAR | KEKO | MANDT | T149D | MANDT |
| BWTAR | KEKO | BWTAR | T149D | BWTAR |
| BWVAR | KEKO | MANDT | TCK05 | MANDT |
| BWVAR | KEKO | BWVAR | TCK05 | BWVAR |
| KALNR | KEKO | MANDT | CKHS | MANDT |
| KALNR | KEKO | TVERS | CKHS | TVERS |
| KALNR | * |  | CKHS | LEDNR |
| KALNR | KEKO | BWVAR | CKHS | BWVAR |
| KALNR | KEKO | BZOBJ | CKHS | BZOBJ |
| KALNR | KEKO | KKZMA | CKHS | KKZMA |
| KALNR | KEKO | KALNR | CKHS | KALNR |
| KALNR | KEKO | KALKA | CKHS | KALKA |
| KALNR | KEKO | KADKY | CKHS | KADKY |
| KALSM | KEKO | MANDT | T683 | MANDT |
| KALSM | * |  | T683 | KVEWE |
| KALSM | * |  | T683 | KAPPL |
| KALSM | KEKO | KALSM | T683 | KALSM |
| KLVAR | KEKO | KLVAR | TCK03 | KLVAR |
| KLVAR | KEKO | MANDT | TCK03 | MANDT |
| KOKRS | KEKO | MANDT | TKA01 | MANDT |
| KOKRS | KEKO | KOKRS | TKA01 | KOKRS |
| KOSGR | KEKO | MANDT | TCK14 | MANDT |
| KOSGR | KEKO | BWKEY | TCK14 | BWKEY |
| KOSGR | KEKO | KOSGR | TCK14 | KOSGR |
| KURST | * |  | TCURV | MANDT |
| KURST | KEKO | KURST | TCURV | KURST |
| MATNR | KEKO | MANDT | MARA | MANDT |
| MATNR | KEKO | MATNR | MARA | MATNR |
| MEINS | KEKO | MANDT | T006 | MANDT |
| MEINS | KEKO | MEINS | T006 | MSEHI |
| MGTYP | SY | MANDT | CKMLMV006 | MANDT |
| MGTYP | KEKO | MGTYP | CKMLMV006 | MGTYP |
| PR_VERID | KEKO | PROZESS | MKAL | MATNR |
| PR_VERID | KEKO | WERKS | MKAL | WERKS |
| PR_VERID | KEKO | PR_VERID | MKAL | VERID |
| PR_VERID | KEKO | MANDT | MKAL | MANDT |
| TPVAR | * |  | TPVAR1 | MANDT |
| TPVAR | * |  | TPVAR1 | KOKRS |
| TPVAR | KEKO | TPVAR | TPVAR1 | VARIANT |
| TYPE | KEKO | MANDT | MARA | MANDT |
| TYPE | KEKO | TYPE | MARA | MATNR |
| WERKS | KEKO | WERKS | T001W | WERKS |
| WERKS | KEKO | MANDT | T001W | MANDT |
| ZSCHL | KEKO | ZSCHL | TKZSL | ZSCHL |
| ZSCHL | KEKO | MANDT | TKZSL | MANDT |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/keko.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
