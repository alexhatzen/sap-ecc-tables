---
table_name: VBAP
module: SD
short_description: "Sales Document: Item Data"
source_url: https://leanx.eu/en/sap/table/vbap.html
scraped_date: 2026-07-27
field_count: 354
key_field_count: 3
fk_relationship_count: 251
---

# VBAP — Sales Document: Item Data

## Overview
VBAP (Sales Document: Item Data) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link VBAP to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| VBELN | Y | VBELN_VA | VBUK | CHAR | 10 | 0 | Sales Document |
| POSNR | Y | POSNR_VA | VBUP | NUMC | 6 | 0 | Sales Document Item |
| MATNR |  | MATNR | MARA | CHAR | 18 | 0 | Material Number |
| MATWA |  | MATWA | MARA | CHAR | 18 | 0 | Material entered |
| PMATN |  | PMATN | MARA | CHAR | 18 | 0 | Pricing Reference Material |
| CHARG |  | CHARG_D | MCHA | CHAR | 10 | 0 | Batch Number |
| MATKL |  | MATKL | T023 | CHAR | 9 | 0 | Material Group |
| ARKTX |  | ARKTX |  | CHAR | 40 | 0 | Short text for sales order item |
| PSTYV |  | PSTYV | TVPT | CHAR | 4 | 0 | Sales document item category |
| POSAR |  | POSAR |  | CHAR | 1 | 0 | Item type |
| LFREL |  | LFREL_AP |  | CHAR | 1 | 0 | Item is relevant for delivery |
| FKREL |  | FKREL |  | CHAR | 1 | 0 | Relevant for Billing |
| UEPOS |  | UEPOS |  | NUMC | 6 | 0 | Higher-level item in bill of material structures |
| GRPOS |  | GRPOS |  | NUMC | 6 | 0 | Item for which this item is an alternative |
| ABGRU |  | ABGRU_VA | TVAG | CHAR | 2 | 0 | Reason for rejection of quotations and sales orders |
| PRODH |  | PRODH_D | T179 | CHAR | 18 | 0 | Product hierarchy |
| ZWERT |  | DZWERT |  | CURR | 13 | 2 | Target Value for Outline Agreement in Document Currency |
| ZMENG |  | DZMENG |  | QUAN | 13 | 3 | Target quantity in sales units |
| ZIEME |  | DZIEME | T006 | UNIT | 3 | 0 | Target quantity UoM |
| UMZIZ |  | UMZIZ |  | DEC | 5 | 0 | Factor for converting sales units to base units (target qty) |
| UMZIN |  | UMZIN |  | DEC | 5 | 0 | Factor for converting sales units to base units (target qty) |
| MEINS |  | MEINS | T006 | UNIT | 3 | 0 | Base Unit of Measure |
| SMENG |  | SMENG |  | QUAN | 13 | 3 | Scale quantity in base unit of measure |
| ABLFZ |  | ABLFZ |  | QUAN | 13 | 3 | Rounding quantity for delivery |
| ABDAT |  | ABDAT |  | DATS | 8 | 0 | Reconciliation Date for Agreed Cumulative Quantity |
| ABSFZ |  | ABSFZ |  | QUAN | 13 | 3 | Allowed deviation in quantity (absolute) |
| POSEX |  | POSEX |  | CHAR | 6 | 0 | Item Number of the Underlying Purchase Order |
| KDMAT |  | MATNR_KU |  | CHAR | 35 | 0 | Material Number Used by Customer |
| KBVER |  | KBVER |  | DEC | 3 | 0 | Allowed deviation in quantity (in percent) |
| KEVER |  | KEVER |  | DEC | 3 | 0 | Days by which the quantity can be shifted |
| VKGRU |  | VKGRU | TVRMAVK | CHAR | 3 | 0 | Repair Processing: Classification of Items |
| VKAUS |  | ABRVW | TVLV | CHAR | 3 | 0 | Usage Indicator |
| GRKOR |  | GRKOR |  | NUMC | 3 | 0 | Delivery group (items are delivered together) |
| FMENG |  | FMENG |  | CHAR | 1 | 0 | Quantity is Fixed |
| UEBTK |  | UEBTK_V |  | CHAR | 1 | 0 | Unlimited overdelivery allowed |
| UEBTO |  | UEBTO |  | DEC | 3 | 1 | Overdelivery Tolerance Limit |
| UNTTO |  | UNTTO |  | DEC | 3 | 1 | Underdelivery Tolerance Limit |
| FAKSP |  | FAKSP_AP | TVFS | CHAR | 2 | 0 | Billing block for item |
| ATPKZ |  | ATPKZ |  | CHAR | 1 | 0 | Replacement part |
| RKFKF |  | RKFKF |  | CHAR | 1 | 0 | Method of billing for CO/PPC orders |
| SPART |  | SPART | TSPA | CHAR | 2 | 0 | Division |
| GSBER |  | GSBER | TGSB | CHAR | 4 | 0 | Business Area |
| NETWR |  | NETWR_AP |  | CURR | 15 | 2 | Net value of the order item in document currency |
| WAERK |  | WAERK | TCURC | CUKY | 5 | 0 | SD Document Currency |
| ANTLF |  | ANTLF |  | DEC | 1 | 0 | Maximum Number of Partial Deliveries Allowed Per Item |
| KZTLF |  | KZTLF |  | CHAR | 1 | 0 | Partial delivery at item level |
| CHSPL |  | CHSPL |  | CHAR | 1 | 0 | Batch split allowed |
| KWMENG |  | KWMENG |  | QUAN | 15 | 3 | Cumulative Order Quantity in Sales Units |
| LSMENG |  | LSMENG |  | QUAN | 15 | 3 | Cumulative required delivery qty (all dlv-relev.sched.lines) |
| KBMENG |  | KBMENG |  | QUAN | 15 | 3 | Cumulative confirmed quantity in sales unit |
| KLMENG |  | KLMENG |  | QUAN | 15 | 3 | Cumulative confirmed quantity in base unit |
| VRKME |  | VRKME | T006 | UNIT | 3 | 0 | Sales unit |
| UMVKZ |  | UMVKZ |  | DEC | 5 | 0 | Numerator (factor) for conversion of sales quantity into SKU |
| UMVKN |  | UMVKN |  | DEC | 5 | 0 | Denominator (Divisor) for Conversion of Sales Qty into SKU |
| BRGEW |  | BRGEW_AP |  | QUAN | 15 | 3 | Gross Weight of the Item |
| NTGEW |  | NTGEW_AP |  | QUAN | 15 | 3 | Net Weight of the Item |
| GEWEI |  | GEWEI | T006 | UNIT | 3 | 0 | Weight Unit |
| VOLUM |  | VOLUM_AP |  | QUAN | 15 | 3 | Volume of the item |
| VOLEH |  | VOLEH | T006 | UNIT | 3 | 0 | Volume unit |
| VBELV |  | VBELV | VBUK | CHAR | 10 | 0 | Originating document |
| POSNV |  | POSNV | VBUP | NUMC | 6 | 0 | Originating item |
| VGBEL |  | VGBEL | VBUK | CHAR | 10 | 0 | Document number of the reference document |
| VGPOS |  | VGPOS | VBUP | NUMC | 6 | 0 | Item number of the reference item |
| VOREF |  | VOREF |  | CHAR | 1 | 0 | Complete reference indicator |
| UPFLU |  | UPFLV |  | CHAR | 1 | 0 | Update indicator for sales document document flow |
| ERLRE |  | ERLRE |  | CHAR | 1 | 0 | Completion rule for quotation / contract |
| LPRIO |  | LPRIO | TPRIO | NUMC | 2 | 0 | Delivery Priority |
| WERKS |  | WERKS_EXT |  | CHAR | 4 | 0 | Plant (Own or External) |
| LGORT |  | LGORT_D | T001L | CHAR | 4 | 0 | Storage Location |
| VSTEL |  | VSTEL | TVST | CHAR | 4 | 0 | Shipping Point/Receiving Point |
| ROUTE |  | ROUTE | TVRO | CHAR | 6 | 0 | Route |
| STKEY |  | STKEY |  | CHAR | 1 | 0 | Origin of the bill of material |
| STDAT |  | STDAT |  | DATS | 8 | 0 | Key date of the bill of material |
| STLNR |  | STNUM |  | CHAR | 8 | 0 | Bill of material |
| STPOS |  | STPOS_VBAP |  | DEC | 5 | 0 | Bill of material item number VBAP not used |
| AWAHR |  | AWAHR |  | NUMC | 3 | 0 | Order probability of the item |
| ERDAT |  | ERDAT |  | DATS | 8 | 0 | Date on Which Record Was Created |
| ERNAM |  | ERNAM |  | CHAR | 12 | 0 | Name of Person who Created the Object |
| ERZET |  | ERZET |  | TIMS | 6 | 0 | Entry time |
| TAXM1 |  | TAXMT |  | CHAR | 1 | 0 | Tax classification material |
| TAXM2 |  | TAXMT |  | CHAR | 1 | 0 | Tax classification material |
| TAXM3 |  | TAXMT |  | CHAR | 1 | 0 | Tax classification material |
| TAXM4 |  | TAXMT |  | CHAR | 1 | 0 | Tax classification material |
| TAXM5 |  | TAXMT |  | CHAR | 1 | 0 | Tax classification material |
| TAXM6 |  | TAXMT |  | CHAR | 1 | 0 | Tax classification material |
| TAXM7 |  | TAXMT |  | CHAR | 1 | 0 | Tax classification material |
| TAXM8 |  | TAXMT |  | CHAR | 1 | 0 | Tax classification material |
| TAXM9 |  | TAXMT |  | CHAR | 1 | 0 | Tax classification material |
| VBEAF |  | VBEAF |  | DEC | 5 | 2 | Fixed shipping processing time in days (= setup time) |
| VBEAV |  | VBEAV |  | DEC | 5 | 2 | Variable shipping processing time in days |
| VGREF |  | VGREF |  | CHAR | 1 | 0 | Preceding document has resulted from reference |
| NETPR |  | NETPR |  | CURR | 11 | 2 | Net price |
| KPEIN |  | KPEIN |  | DEC | 5 | 0 | Condition pricing unit |
| KMEIN |  | KMEIN | T006 | UNIT | 3 | 0 | Condition unit |
| SHKZG |  | SHKZG_VA |  | CHAR | 1 | 0 | Returns Item |
| SKTOF |  | SKTOF |  | CHAR | 1 | 0 | Cash discount indicator |
| MTVFP |  | MTVFP | TMVF | CHAR | 2 | 0 | Checking Group for Availability Check |
| SUMBD |  | SUMBD |  | CHAR | 1 | 0 | Summing up of requirements |
| KONDM |  | KONDM | T178 | CHAR | 2 | 0 | Material Pricing Group |
| KTGRM |  | KTGRM | TVKM | CHAR | 2 | 0 | Account assignment group for this material |
| BONUS |  | BONUS | TVBO | CHAR | 2 | 0 | Volume rebate group |
| PROVG |  | PROVG | TVPR | CHAR | 2 | 0 | Commission group |
| EANNR |  | EANNR |  | CHAR | 13 | 0 | European Article Number (EAN) - obsolete!!!!! |
| PRSOK |  | PRSOK |  | CHAR | 1 | 0 | Pricing is OK |
| BWTAR |  | BWTAR_D | T149D | CHAR | 10 | 0 | Valuation Type |
| BWTEX |  | BWTEX |  | CHAR | 1 | 0 | Indicator: Separate valuation |
| XCHPF |  | XCHPF |  | CHAR | 1 | 0 | Batch management requirement indicator |
| XCHAR |  | XCHAR |  | CHAR | 1 | 0 | Batch management indicator (internal) |
| LFMNG |  | MINLF |  | QUAN | 13 | 3 | Minimum delivery quantity in delivery note processing |
| STAFO |  | STAFO |  | CHAR | 6 | 0 | Update group for statistics update |
| WAVWR |  | WAVWR |  | CURR | 13 | 2 | Cost in document currency |
| KZWI1 |  | KZWI1 |  | CURR | 13 | 2 | Subtotal 1 from pricing procedure for condition |
| KZWI2 |  | KZWI2 |  | CURR | 13 | 2 | Subtotal 2 from pricing procedure for condition |
| KZWI3 |  | KZWI3 |  | CURR | 13 | 2 | Subtotal 3 from pricing procedure for condition |
| KZWI4 |  | KZWI4 |  | CURR | 13 | 2 | Subtotal 4 from pricing procedure for condition |
| KZWI5 |  | KZWI5 |  | CURR | 13 | 2 | Subtotal 5 from pricing procedure for condition |
| KZWI6 |  | KZWI6 |  | CURR | 13 | 2 | Subtotal 6 from pricing procedure for condition |
| STCUR |  | STCUR_AP |  | DEC | 9 | 5 | Exchange rate for statistics (Exch.rate at time of creation) |
| AEDAT |  | AEDAT |  | DATS | 8 | 0 | Changed On |
| EAN11 |  | EAN11 |  | CHAR | 18 | 0 | International Article Number (EAN/UPC) |
| FIXMG |  | FIXMG |  | CHAR | 1 | 0 | Delivery date and quantity fixed |
| PRCTR |  | PRCTR |  | CHAR | 10 | 0 | Profit Center |
| MVGR1 |  | MVGR1 | TVM1 | CHAR | 3 | 0 | Material group 1 |
| MVGR2 |  | MVGR2 | TVM2 | CHAR | 3 | 0 | Material group 2 |
| MVGR3 |  | MVGR3 | TVM3 | CHAR | 3 | 0 | Material group 3 |
| MVGR4 |  | MVGR4 | TVM4 | CHAR | 3 | 0 | Material group 4 |
| MVGR5 |  | MVGR5 | TVM5 | CHAR | 3 | 0 | Material group 5 |
| KMPMG |  | KMPMG |  | QUAN | 13 | 3 | Component quantity |
| SUGRD |  | SUGRD | TVSU | CHAR | 4 | 0 | Reason for material substitution |
| SOBKZ |  | SOBKZ | T148 | CHAR | 1 | 0 | Special Stock Indicator |
| VPZUO |  | VPZUO |  | CHAR | 1 | 0 | Allocation Indicator |
| PAOBJNR |  | RKEOBJNR |  | NUMC | 10 | 0 | Profitability Segment Number (CO-PA) |
| PS_PSP_PNR |  | PS_PSP_PNR | PRPS | NUMC | 8 | 0 | Work Breakdown Structure Element (WBS Element) |
| AUFNR |  | AUFNR | AUFK | CHAR | 12 | 0 | Order Number |
| VPMAT |  | VPMAT | MARA | CHAR | 18 | 0 | Planning material |
| VPWRK |  | VPWRK | T001W | CHAR | 4 | 0 | Planning plant |
| PRBME |  | PRBME | T006 | UNIT | 3 | 0 | Base unit of measure for product group |
| UMREF |  | UMREFF |  | FLTP | 16 | 16 | Conversion factor: quantities |
| KNTTP |  | KNTTP | T163K | CHAR | 1 | 0 | Account Assignment Category |
| KZVBR |  | KZVBR |  | CHAR | 1 | 0 | Consumption Posting |
| SERNR |  | SERNR | SNUM | CHAR | 8 | 0 | BOM explosion number |
| OBJNR |  | OBJPO | ONR00 | CHAR | 22 | 0 | Object number at item level |
| ABGRS |  | ABGR_SCHL | TKKAA | CHAR | 6 | 0 | Results Analysis Key |
| BEDAE |  | BEDAE | T459A | CHAR | 4 | 0 | Requirements type |
| CMPRE |  | CMPRE |  | CURR | 11 | 2 | Item credit price |
| CMTFG |  | CMTFG |  | CHAR | 1 | 0 | ID for partial release of order item, credit block |
| CMPNT |  | CMPNT |  | CHAR | 1 | 0 | ID: Item with active credit function / relevant for credit |
| CMKUA |  | CMKUA |  | DEC | 9 | 5 | Credit data exchange rate for requested delivery date |
| CUOBJ |  | CUOBJ_VA |  | NUMC | 18 | 0 | Configuration |
| CUOBJ_CH |  | CUOBJ_CH |  | NUMC | 18 | 0 | Internal object number of the batch classification |
| CEPOK |  | CEPOK |  | CHAR | 1 | 0 | Status expected price |
| KOUPD |  | KOUPD |  | CHAR | 1 | 0 | Condition update |
| SERAIL |  | SERAIL | T377P | CHAR | 4 | 0 | Serial Number Profile |
| ANZSN |  | ANZSN |  | INT4 | 10 | 0 | Number of serial numbers |
| NACHL |  | NACHL |  | CHAR | 1 | 0 | Customer has not posted goods receipt |
| MAGRV |  | MAGRV | TVEGR | CHAR | 4 | 0 | Material Group: Packaging Materials |
| MPROK |  | MPROK |  | CHAR | 1 | 0 | Status manual price change |
| VGTYP |  | VBTYP_V |  | CHAR | 1 | 0 | Document category of preceding SD document |
| PROSA |  | PROSA |  | CHAR | 1 | 0 | ID for material determination |
| UEPVW |  | UEPVW |  | CHAR | 1 | 0 | ID for higher-level item usage |
| KALNR |  | CK_KALNR |  | NUMC | 12 | 0 | Cost Estimate Number for Cost Est. w/o Qty Structure |
| KLVAR |  | CK_KLVAR |  | CHAR | 4 | 0 | Costing Variant |
| SPOSN |  | SPOSN |  | CHAR | 4 | 0 | BOM Item Number |
| KOWRR |  | KOWRR |  | CHAR | 1 | 0 | Statistical values |
| STADAT |  | STADAT |  | DATS | 8 | 0 | Statistics date |
| EXART |  | EXART | T605 | CHAR | 2 | 0 | Business Transaction Type for Foreign Trade |
| PREFE |  | PREFE |  | CHAR | 1 | 0 | Preference indicator in export/import |
| KNUMH |  | KNUMH_CH |  | CHAR | 10 | 0 | Number of condition record from batch determination |
| CLINT |  | CLINT | KLAH | NUMC | 10 | 0 | Internal Class Number |
| CHMVS |  | CHMVS |  | NUMC | 3 | 0 | Batches: Exit to quantity proposal |
| STLTY |  | STLTY |  | CHAR | 1 | 0 | BOM category |
| STLKN |  | STLKN |  | NUMC | 8 | 0 | BOM item node number |
| STPOZ |  | CIM_COUNT |  | NUMC | 8 | 0 | Internal counter |
| STMAN |  | CUINK |  | CHAR | 1 | 0 | Inconsistent configuration |
| ZSCHL_K |  | AUFZSCHL |  | CHAR | 6 | 0 | Overhead key |
| KALSM_K |  | AUFKALSM | T683 | CHAR | 6 | 0 | Costing Sheet |
| KALVAR |  | CK_KLVAR | TCK03 | CHAR | 4 | 0 | Costing Variant |
| KOSCH |  | KOSCH | T190S | CHAR | 18 | 0 | Product allocation determination procedure |
| UPMAT |  | UPMAT | MARA | CHAR | 18 | 0 | Pricing reference material of main item |
| UKONM |  | UKONM | T178 | CHAR | 2 | 0 | Material pricing group of main item |
| MFRGR |  | MFRGR | TMFG | CHAR | 8 | 0 | Material freight group |
| PLAVO |  | PLAVO | TVZP | CHAR | 4 | 0 | Planning delivery schedule instruction |
| KANNR |  | KANNR |  | CHAR | 35 | 0 | KANBAN/sequence number |
| CMPRE_FLT |  | CMPRE_FLT |  | FLTP | 16 | 16 | Item credit price |
| ABFOR |  | ABSFORM_CM | T691K | CHAR | 2 | 0 | Form of payment guarantee |
| ABGES |  | ABGES_CM |  | FLTP | 16 | 16 | Guaranteed (factor between 0 and 1) |
| J_1BCFOP |  | J_1BCFOP | J_1BAG | CHAR | 10 | 0 | CFOP Code and Extension |
| J_1BTAXLW1 |  | J_1BTAXLW1 | J_1BATL1 | CHAR | 3 | 0 | Tax law: ICMS |
| J_1BTAXLW2 |  | J_1BTAXLW2 | J_1BATL2 | CHAR | 3 | 0 | Tax law: IPI |
| J_1BTXSDC |  | J_1BTXSDC_ | J_1BTXSDC | CHAR | 2 | 0 | SD tax code |
| WKTNR |  | WKTNR | VBUK | CHAR | 10 | 0 | Value contract no. |
| WKTPS |  | WKTPS | VBUP | NUMC | 6 | 0 | Value contract item |
| SKOPF |  | W_SORTK | WSOH | CHAR | 18 | 0 | Assortment module |
| KZBWS |  | KZBWS |  | CHAR | 1 | 0 | Valuation of Special Stock |
| WGRU1 |  | WGRU_HIE1 |  | CHAR | 18 | 0 | Material group hierarchy 1 |
| WGRU2 |  | WGRU_HIE2 |  | CHAR | 18 | 0 | Material group hierarchy 2 |
| KNUMA_PI |  | KNUMA_PI | KONA | CHAR | 10 | 0 | Promotion |
| KNUMA_AG |  | KNUMA_AG | KONA | CHAR | 10 | 0 | Sales deal |
| KZFME |  | KZFME |  | CHAR | 1 | 0 | ID: Leading unit of measure for completing a transaction |
| LSTANR |  | LSTANR |  | CHAR | 1 | 0 | Free goods delivery control |
| TECHS |  | TECHS |  | CHAR | 12 | 0 | Parameter Variant/Standard Variant |
| MWSBP |  | MWSBP |  | CURR | 13 | 2 | Tax amount in document currency |
| BERID |  | BERID |  | CHAR | 10 | 0 | MRP Area |
| PCTRF |  | PCTRF |  | CHAR | 10 | 0 | Profit Center for Billing |
| LOGSYS_EXT |  | LOGSYS |  | CHAR | 10 | 0 | Logical system |
| J_1BTAXLW3 |  | J_1BTAXLW3 | J_1BATL3 | CHAR | 3 | 0 | ISS Tax Law |
| J_1BTAXLW4 |  | J_1BTAXLW4 | J_1BATL4A | CHAR | 3 | 0 | COFINS Tax Law |
| J_1BTAXLW5 |  | J_1BTAXLW5 | J_1BATL5 | CHAR | 3 | 0 | PIS Tax Law |
| STOCKLOC |  | STOCKLOC |  | CHAR | 20 | 0 | First Inventory-Managing Location |
| SLOCTYPE |  | SLOCTYPE |  | CHAR | 4 | 0 | Type of First Inventory-Managing Location |
| MSR_RET_REASON |  | MSR_RETURNS_REASON | MSR_C_RET_REASON | CHAR | 3 | 0 | Return Reason |
| MSR_REFUND_CODE |  | MSR_RETURNS_REFUND_CODE | MSR_C_RET_REFUND | CHAR | 3 | 0 | Returns Refund Code |
| MSR_APPROV_BLOCK |  | MSR_APPROVAL_BLOCK |  | CHAR | 1 | 0 | Approval Block |
| NRAB_KNUMH |  | KNUMH |  | CHAR | 10 | 0 | Condition record number |
| TRMRISK_RELEVANT |  | SLS_TRM_RISK_RELEVANCY |  | CHAR | 2 | 0 | Risk Relevancy in Sales |
| HANDOVERLOC |  | HANDOVER_LOC |  | CHAR | 10 | 0 | Location for a physical handover of goods |
| HANDOVERDATE |  | HANDOVER_DATE |  | DATS | 8 | 0 | Handover Date at the Handover Location |
| HANDOVERTIME |  | HANDOVER_TIME |  | TIMS | 6 | 0 | Handover time at the handover location |
| Z_PRS_OFFSHORE |  | Z_PRS_OFFSHORE |  | CHAR | 1 | 0 | Professional Services: Delivery Type |
| Z_PRS_BILL_FLAG |  | Z_PRS_BILLABLE_FLAG |  | CHAR | 1 | 0 | Professional Services: Billable/Non-Billable |
| Z_PRS_COUNTRY |  | LAND1 |  | CHAR | 3 | 0 | Country Key |
| Z_PRS_CHARGELEVL |  | Z_PRS_CHARGELEVEL |  | CHAR | 2 | 0 | Professional Services: Charge Level |
| TC_AUT_DET |  | J_1BTC_AUT_DET |  | CHAR | 2 | 0 | Tax Code Automatically Determined |
| MANUAL_TC_REASON |  | J_1BMANUAL_TC_REASON |  | CHAR | 2 | 0 | Manual Tax Code Reason |
| FISCAL_INCENTIVE |  | J_1BFISCAL_INCENTIVE_CODE |  | CHAR | 4 | 0 | Tax Incentive Type |
| TAX_SUBJECT_ST |  | J_1BTC_TAX_SUBJECT_ST |  | CHAR | 1 | 0 |  |
| FISCAL_INCENTIVE_ID |  | J_1BFISCAL_INCENTIVE_ID_SD |  | CHAR | 4 | 0 | Incentive ID |
| SPCSTO |  | J_1BSPCSTO_SD |  | NUMC | 2 | 0 | Nota Fiscal Special Case for CFOP Determination |
| /BEV1/SRFUND |  | /BEV1/SRBEFUND |  | CHAR | 2 | 0 | Analysis/Reason for Rejection |
| CPD_UPDAT |  | /CPD/PFP_TSTMP |  | DEC | 15 | 0 | Time Stamp |
| AUFPL_OLC |  | CO_AUFPL |  | NUMC | 10 | 0 | Routing number of operations in the order |
| APLZL_OLC |  | CIM_COUNT |  | NUMC | 8 | 0 | Internal counter |
| /XLSO/COURSE_ID |  | /XLSO/E_PRODUCT_ID |  | NUMC | 8 | 0 | Product ID |
| /XLSO/COURSE_BDA |  | BEGDA |  | DATS | 8 | 0 | Start Date |
| /XLSO/COURSE_EDA |  | ENDDA |  | DATS | 8 | 0 | End Date |
| FERC_IND |  | FE_IND | FERC_C7 | CHAR | 4 | 0 | Regulatory indicator |
| KOSTL |  | KOSTL |  | CHAR | 10 | 0 | Cost Center |
| FONDS |  | BP_GEBER |  | CHAR | 10 | 0 | Fund |
| FISTL |  | FISTL |  | CHAR | 16 | 0 | Funds Center |
| FKBER |  | FKBER |  | CHAR | 16 | 0 | Functional Area |
| GRANT_NBR |  | GM_GRANT_NBR |  | CHAR | 20 | 0 | Grant |
| BUDGET_PD |  | FM_BUDGET_PERIOD |  | CHAR | 10 | 0 | FM: Budget Period |
| IUID_RELEVANT |  | IUID_RELEVANT_CUST |  | CHAR | 1 | 0 | IUID Relevant for Customer |
| MILL_SE_GPOSN |  | MILL_SE_GPOSN |  | NUMC | 6 | 0 | Global Item |
| OID_EXTBOL |  | OID_EXTBOL |  | CHAR | 16 | 0 | External bill of lading |
| OID_MISCDL |  | OID_MISCDL |  | CHAR | 16 | 0 | Miscellaneous delivery number |
| OIPLANTD |  | OID_PLANTD |  | CHAR | 1 | 0 | Plant determination active or not active |
| OIBYPASS |  | OID_BYPASS |  | CHAR | 1 | 0 | IS-Oil plant determination indicator: x=yes blank=no |
| OIEDOK |  | OIH_EDOK |  | CHAR | 1 | 0 | Excise duty validation indicator |
| CMETH |  | OIB_CMETH |  | CHAR | 1 | 0 | Quantity Conversion Method |
| OITAXFROM |  | OIH_TAXFRO | OIH4 | CHAR | 2 | 0 | Excise duty tax key for 'from' location |
| OIHANTYP |  | OIH_HANTYP | OIH5 | CHAR | 2 | 0 | Excise Duty Handling Type |
| OITAXGRP |  | OIH_TAXGRP | OIH2 | CHAR | 2 | 0 | Excise Duty Group |
| OITAXTO |  | OIH_TAXTO | OIH4 | CHAR | 2 | 0 | Excise duty tax key for 'to' location |
| OICERTF1 |  | OIH_CERTF1 |  | CHAR | 15 | 0 | Excise tax external license number |
| OIOILCON |  | OIH_OILCON |  | DEC | 5 | 2 | Oil content in a material as a percentage |
| OIEDBAL |  | OIH_EDBAL |  | CHAR | 1 | 0 | Excise duty balancing is required (indicator) |
| OIPRICIE |  | OIH_PRICIE |  | CHAR | 1 | 0 | ED pricing: external (indicator) |
| OIINEX |  | OIH_INEX | OIH16 | CHAR | 2 | 0 | Code for internal or external excise duty rate determination |
| OIEDBALM |  | OIH_EDBALM |  | CHAR | 1 | 0 | Excise duty balancing method indicator |
| OIDRC |  | OIC_DRC | OICDC | CHAR | 5 | 0 | Differential Reference Code (DRC) |
| OIC_DRCTRY |  | OIC_DRCTRY |  | CHAR | 3 | 0 | DRC country |
| OIC_DRCREG |  | OIC_DRCREG |  | CHAR | 3 | 0 | DRC region |
| OIMETIND |  | OIC_METIND |  | CHAR | 4 | 0 | Metropolitan indicator |
| OIWAP |  | OIC_WAP |  | CHAR | 3 | 0 | Wide-area pricing zone |
| OISLF |  | OIC_SLF |  | CHAR | 3 | 0 | State license fee zone |
| OIPSDRC |  | OIC_PSDRC |  | CHAR | 5 | 0 | Pricing DRC (grouping customers by DRC for pricing) |
| OIPIPEVAL |  | OID_PIPEV |  | CHAR | 1 | 0 | Validation indicator for pipeline fields (X=ON, blank=OFF) |
| OIC_LIFNR |  | LIFNR | LFA1 | CHAR | 10 | 0 | Account Number of Vendor or Creditor |
| OIC_DCITYC |  | OIC_DCITYC | T005G | CHAR | 4 | 0 | Destination city code |
| OIC_DCOUNC |  | OIC_DCOUNC | T005E | CHAR | 3 | 0 | Destination county code |
| OIC_DREGIO |  | OIC_DREGIO | T005S | CHAR | 3 | 0 | Destination region |
| OIC_DLAND1 |  | OIC_DLAND1 | T005 | CHAR | 3 | 0 | Destination country |
| OIC_OCITYC |  | OIC_OCITYC | T005G | CHAR | 4 | 0 | Origin city code |
| OIC_OCOUNC |  | OIC_OCOUNC | T005E | CHAR | 3 | 0 | Origin county code |
| OIC_OREGIO |  | OIC_OREGIO | T005S | CHAR | 3 | 0 | Origin region |
| OIC_OLAND1 |  | OIC_OLAND1 | T005 | CHAR | 3 | 0 | Origin country |
| OIC_PORGIN |  | OIC_PORGIN |  | CHAR | 15 | 0 | Tax origin |
| OIC_PDESTN |  | OIC_PDESTN |  | CHAR | 15 | 0 | Tax destination |
| OIC_PTRIP |  | OIC_PTRIP |  | CHAR | 16 | 0 | Pipeline trip number (external) |
| OIC_PBATCH |  | OIC_PBATCH |  | CHAR | 16 | 0 |  |
| OIC_MOT |  | OIC_MOT | TVTR | CHAR | 2 | 0 | IS-OIL MAP external details mode of transport |
| OIC_AORGIN |  | OIC_AORGIN |  | CHAR | 15 | 0 | Alternate origin |
| OIC_ADESTN |  | OIC_ADESTN |  | CHAR | 15 | 0 | Alternate destination |
| OIC_TRUCKN |  | OIC_TRUCKN |  | CHAR | 10 | 0 | Truck number |
| OIA_BASELO |  | OIA_BASELO |  | CHAR | 15 | 0 | Base location |
| OIEXGNUM |  | OIA_EXGNUM |  | CHAR | 10 | 0 | Exchange agreement number |
| OIEXGTYP |  | OIA_EXGTYP | TOIA2 | CHAR | 4 | 0 | Exchange type |
| OIFEETOT |  | OIA_FEETOT |  | CURR | 13 | 2 | Fee total |
| OIFEEDT |  | OIA_FEEDT |  | DATS | 8 | 0 | Fee pricing condition date |
| OINETCYC |  | OIA_NETCYC | T008 | CHAR | 1 | 0 | Netting cycle (FI blocking indicator) |
| OICONTNR |  | OIC_CONTNR |  | CHAR | 10 | 0 | Outline agreement: contract |
| OIC_KMPOS |  | OIC_KMPOS |  | NUMC | 6 | 0 | Reference contract line item number |
| OIFEECH |  | OIA_FEECH |  | CHAR | 1 | 0 | Fee edit control |
| OIH_LICTP |  | OIH_LICTP | OIH20 | CHAR | 4 | 0 | License type |
| OIH_LICIN |  | OIH_LICIN |  | CHAR | 10 | 0 | Excise tax internal license number |
| OIH_LCFOL |  | OIH_LCFOL | OIHL | CHAR | 10 | 0 | Follow-on license for quantity license |
| OIH_FOLQTY |  | OIH_FOLQTY |  | QUAN | 13 | 3 | Excise Tax Follow-On License Quantity |
| OISBREL |  | OIA_SBREL |  | NUMC | 3 | 0 | Sub product/ base product relevence indicator |
| OIBASPROD |  | OIA_SBMAT |  | CHAR | 18 | 0 | Base product number |
| OIDMSG_PRD |  | OIDMSG_PRD |  | CHAR | 1 | 0 | Message type for product with contract restrictions |
| OIDMSG_QTY |  | OIDMSG_QTY |  | CHAR | 1 | 0 | Message type for contract restrictions quantity |
| OIDMSG_UOM |  | OIDMSG_UOM |  | CHAR | 1 | 0 | Message type for contract restrictions unit of measure |
| OIDMSG_DAT |  | OIDMSG_DAT |  | CHAR | 1 | 0 | Message type for contract restrictions validity period |
| OIDMSG_TRM |  | OIDMSG_TRM |  | CHAR | 1 | 0 | Message type for contract restrictions payment terms |
| OIDMSG_SHP |  | OIDMSG_SHP |  | CHAR | 1 | 0 | Message type for contract restrictions ship-to party |
| OIGNRULE |  | OIC_GNRULE |  | NUMC | 3 | 0 | Gross/net pricing rule |
| OID_SHIP |  | KUNWE |  | CHAR | 10 | 0 | Ship-to party |
| OIBWTAR_IM |  | BWTAR_D | T149D | CHAR | 10 | 0 | Valuation Type |
| OIHANTYP_IM |  | OIH_HANTYP | OIH5 | CHAR | 2 | 0 | Excise Duty Handling Type |
| OITAXGRP_IM |  | OIH_TAXGRP | OIH2 | CHAR | 2 | 0 | Excise Duty Group |
| OITAXFROM_IM |  | OIH_TAXFRO | OIH4 | CHAR | 2 | 0 | Excise duty tax key for 'from' location |
| OITAXTO_IM |  | OIH_TAXTO | OIH4 | CHAR | 2 | 0 | Excise duty tax key for 'to' location |
| OIEDBAL_IM |  | OIH_EDBAL |  | CHAR | 1 | 0 | Excise duty balancing is required (indicator) |
| OIEDBALM_IM |  | OIH_EDBALM |  | CHAR | 1 | 0 | Excise duty balancing method indicator |
| OIPRICIE_IM |  | OIH_PRICIE |  | CHAR | 1 | 0 | ED pricing: external (indicator) |
| OIBWTAR_EX |  | BWTAR_D | T149D | CHAR | 10 | 0 | Valuation Type |
| OIHANTYP_EX |  | OIH_HANTYP | OIH5 | CHAR | 2 | 0 | Excise Duty Handling Type |
| OITAXGRP_EX |  | OIH_TAXGRP | OIH2 | CHAR | 2 | 0 | Excise Duty Group |
| OITAXFROM_EX |  | OIH_TAXFRO | OIH4 | CHAR | 2 | 0 | Excise duty tax key for 'from' location |
| OITAXTO_EX |  | OIH_TAXTO | OIH4 | CHAR | 2 | 0 | Excise duty tax key for 'to' location |
| OIEDBAL_EX |  | OIH_EDBAL |  | CHAR | 1 | 0 | Excise duty balancing is required (indicator) |
| OIEDBALM_EX |  | OIH_EDBALM |  | CHAR | 1 | 0 | Excise duty balancing method indicator |
| OIPRICIE_EX |  | OIH_PRICIE |  | CHAR | 1 | 0 | ED pricing: external (indicator) |
| OIINEX_EX |  | OIH_INEX | OIH16 | CHAR | 2 | 0 | Code for internal or external excise duty rate determination |
| OICERTF1_EX |  | OIH_CERTF1 |  | CHAR | 15 | 0 | Excise tax external license number |
| OIH_LICTP_EX |  | OIH_LICTP | OIH20 | CHAR | 4 | 0 | License type |
| OIH_LICIN_EX |  | OIH_LICIN |  | CHAR | 10 | 0 | Excise tax internal license number |
| OIH_LCFOL_EX |  | OIH_LCFOL | OIHL | CHAR | 10 | 0 | Follow-on license for quantity license |
| OIH_FOLQTY_EX |  | OIH_FOLQTY |  | QUAN | 13 | 3 | Excise Tax Follow-On License Quantity |
| OIHTAXRCP_EX |  | OIHTAXRCP |  | CHAR | 10 | 0 | Tax Recipient |
| OIHNOTWERKS |  | OIH_SHADOWPL |  | CHAR | 4 | 0 | Cross Excise Duty Plant |
| OIHNOTLGORT |  | OIH_SHADOWLOC |  | CHAR | 4 | 0 | Cross Excise Duty Storage Location |
| OIHCOTDISCH |  | OIHCOTDISCH |  | CHAR | 1 | 0 | Trigger Import Posting at Proof of Delivery Receipt |
| OIU_MP_NO |  |  |  | CHAR | 20 | 0 |  |
| OIU_WL_NO |  |  |  | CHAR | 15 | 0 |  |
| OIU_WC_NO |  |  |  | CHAR | 5 | 0 |  |
| PRS_OBJNR |  | PRS_OBJNR |  | CHAR | 22 | 0 | Engagement mgmt: Object number |
| PRS_SD_SPSNR |  | PRS_SD_SPSNR |  | NUMC | 8 | 0 | Standard WBS Element for Project Inception via SD |
| PRS_WORK_PERIOD |  | PRS_WORK_PERIOD |  | NUMC | 7 | 0 | Work Period (Internal Representation) |
| TAS |  | FMFG_TAS |  | CHAR | 30 | 0 | Treasury Account Symbol |
| BETC |  | FMFG_BETC |  | CHAR | 10 | 0 | Business Event Type Code |
| MOD_ALLOW |  | FMFG_MOD_ALLOW |  | CHAR | 1 | 0 | Modification Allowed |
| CANCEL_ALLOW |  | FMFG_CANCEL_ALLOW |  | CHAR | 1 | 0 | Cancellation Allowed |
| PAY_METHOD |  | DZWELS |  | CHAR | 10 | 0 | List of the Payment Methods to be Considered |
| BPN |  | FMFG_BPN | T880 | CHAR | 6 | 0 | Business Partner Number |
| REP_FREQ |  | FMFG_REP_FREQ |  | CHAR | 3 | 0 | Reporting Frequency |
| PARGB |  | PARGB |  | CHAR | 4 | 0 | Trading partner's business area |
| AUFPL_OAA |  | CO_AUFPL |  | NUMC | 10 | 0 | Routing number of operations in the order |
| APLZL_OAA |  | CIM_COUNT |  | NUMC | 8 | 0 | Internal counter |
| ARSNUM |  | WTYSC_RSNUM |  | NUMC | 10 | 0 | Number of reservation/dependent requirements |
| ARSPOS |  | WTYSC_RSPOS |  | NUMC | 4 | 0 | Item number of reservation/dependent requirements |
| WTYSC_CLMITEM |  | WTYSC_CLMITEM |  | CHAR | 16 | 0 | Claim item number |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| ABFOR | VBAP | MANDT | T691K | MANDT |
| ABFOR | VBAP | ABFOR | T691K | ABSFO |
| ABGRS | VBAP | MANDT | TKKAA | MANDT |
| ABGRS | VBAP | ABGRS | TKKAA | ABGSL |
| ABGRU | VBAP | ABGRU | TVAG | ABGRU |
| ABGRU | VBAP | MANDT | TVAG | MANDT |
| AUFNR | VBAP | MANDT | AUFK | MANDT |
| AUFNR | VBAP | AUFNR | AUFK | AUFNR |
| BEDAE | VBAP | MANDT | T459A | MANDT |
| BEDAE | VBAP | BEDAE | T459A | BEDAE |
| BONUS | VBAP | MANDT | TVBO | MANDT |
| BONUS | VBAP | BONUS | TVBO | BONUS |
| BPN | VBAP | MANDT | T880 | MANDT |
| BPN | VBAP | BPN | T880 | RCOMP |
| BWTAR | VBAP | MANDT | T149D | MANDT |
| BWTAR | VBAP | BWTAR | T149D | BWTAR |
| CHARG | VBAP | WERKS | MCHA | WERKS |
| CHARG | VBAP | CHARG | MCHA | CHARG |
| CHARG | VBAP | MANDT | MCHA | MANDT |
| CHARG | VBAP | MATNR | MCHA | MATNR |
| CLINT | VBAP | MANDT | KLAH | MANDT |
| CLINT | VBAP | CLINT | KLAH | CLINT |
| EXART | VBAP | MANDT | T605 | MANDT |
| EXART | T001W | LAND1 | T605 | LAND1 |
| EXART | VBAP | EXART | T605 | EXART |
| FAKSP | VBAP | FAKSP | TVFS | FAKSP |
| FAKSP | VBAP | MANDT | TVFS | MANDT |
| FERC_IND | VBAP | MANDT | FERC_C7 | MANDT |
| FERC_IND | VBAP | FERC_IND | FERC_C7 | IND |
| GEWEI | VBAP | GEWEI | T006 | MSEHI |
| GEWEI | VBAP | MANDT | T006 | MANDT |
| GSBER | VBAP | MANDT | TGSB | MANDT |
| GSBER | VBAP | GSBER | TGSB | GSBER |
| J_1BCFOP | VBAP | MANDT | J_1BAG | MANDT |
| J_1BCFOP | VBAP | J_1BCFOP | J_1BAG | CFOP |
| J_1BTAXLW1 | VBAP | MANDT | J_1BATL1 | MANDT |
| J_1BTAXLW1 | VBAP | J_1BTAXLW1 | J_1BATL1 | TAXLAW |
| J_1BTAXLW2 | VBAP | MANDT | J_1BATL2 | MANDT |
| J_1BTAXLW2 | VBAP | J_1BTAXLW2 | J_1BATL2 | TAXLAW |
| J_1BTAXLW3 | VBAP | J_1BTAXLW3 | J_1BATL3 | TAXLAW |
| J_1BTAXLW3 | VBAP | MANDT | J_1BATL3 | MANDT |
| J_1BTAXLW4 | VBAP | MANDT | J_1BATL4A | MANDT |
| J_1BTAXLW4 | VBAP | J_1BTAXLW4 | J_1BATL4A | TAXLAW |
| J_1BTAXLW5 | VBAP | MANDT | J_1BATL5 | MANDT |
| J_1BTAXLW5 | VBAP | J_1BTAXLW5 | J_1BATL5 | TAXLAW |
| J_1BTXSDC | VBAP | MANDT | J_1BTXSDC | MANDT |
| J_1BTXSDC | VBAP | J_1BTXSDC | J_1BTXSDC | TAXCODE |
| KALSM_K | 'A' |  | T683 | KVEWE |
| KALSM_K | 'KA' |  | T683 | KAPPL |
| KALSM_K | VBAP | KALSM_K | T683 | KALSM |
| KALSM_K | VBAP | MANDT | T683 | MANDT |
| KALVAR | VBAP | MANDT | TCK03 | MANDT |
| KALVAR | VBAP | KALVAR | TCK03 | KLVAR |
| KMEIN | VBAP | MANDT | T006 | MANDT |
| KMEIN | VBAP | KMEIN | T006 | MSEHI |
| KNTTP | VBAP | MANDT | T163K | MANDT |
| KNTTP | VBAP | KNTTP | T163K | KNTTP |
| KNUMA_AG | VBAP | MANDT | KONA | MANDT |
| KNUMA_AG | VBAP | KNUMA_AG | KONA | KNUMA |
| KNUMA_PI | VBAP | MANDT | KONA | MANDT |
| KNUMA_PI | VBAP | KNUMA_PI | KONA | KNUMA |
| KONDM | VBAP | MANDT | T178 | MANDT |
| KONDM | VBAP | KONDM | T178 | KONDM |
| KOSCH | VBAP | MANDT | T190S | MANDT |
| KOSCH | VBAP | KOSCH | T190S | KOSCH |
| KTGRM | VBAP | MANDT | TVKM | MANDT |
| KTGRM | VBAP | KTGRM | TVKM | KTGRM |
| LGORT | VBAP | MANDT | T001L | MANDT |
| LGORT | VBAP | WERKS | T001L | WERKS |
| LGORT | VBAP | LGORT | T001L | LGORT |
| LPRIO | VBAP | MANDT | TPRIO | MANDT |
| LPRIO | VBAP | LPRIO | TPRIO | LPRIO |
| MAGRV | VBAP | MANDT | TVEGR | MANDT |
| MAGRV | VBAP | MAGRV | TVEGR | MAGRV |
| MANDT | VBAP | MANDT | T000 | MANDT |
| MATKL | VBAP | MATKL | T023 | MATKL |
| MATKL | VBAP | MANDT | T023 | MANDT |
| MATNR | VBAP | MATNR | MARA | MATNR |
| MATNR | VBAP | MANDT | MARA | MANDT |
| MATWA | VBAP | MANDT | MARA | MANDT |
| MATWA | VBAP | MATWA | MARA | MATNR |
| MEINS | VBAP | MANDT | T006 | MANDT |
| MEINS | VBAP | MEINS | T006 | MSEHI |
| MFRGR | VBAP | MFRGR | TMFG | MFRGR |
| MFRGR | VBAP | MANDT | TMFG | MANDT |
| MSR_REFUND_CODE | VBAP | MSR_REFUND_CODE | MSR_C_RET_REFUND | RETURNS_REFUND |
| MSR_REFUND_CODE | VBAP | MANDT | MSR_C_RET_REFUND | MANDT |
| MSR_RET_REASON | VBAP | MANDT | MSR_C_RET_REASON | MANDT |
| MSR_RET_REASON | VBAP | MSR_RET_REASON | MSR_C_RET_REASON | RET_REASON |
| MTVFP | VBAP | MANDT | TMVF | MANDT |
| MTVFP | VBAP | MTVFP | TMVF | MTVFP |
| MVGR1 | VBAP | MANDT | TVM1 | MANDT |
| MVGR1 | VBAP | MVGR1 | TVM1 | MVGR1 |
| MVGR2 | VBAP | MANDT | TVM2 | MANDT |
| MVGR2 | VBAP | MVGR2 | TVM2 | MVGR2 |
| MVGR3 | VBAP | MVGR3 | TVM3 | MVGR3 |
| MVGR3 | VBAP | MANDT | TVM3 | MANDT |
| MVGR4 | VBAP | MANDT | TVM4 | MANDT |
| MVGR4 | VBAP | MVGR4 | TVM4 | MVGR4 |
| MVGR5 | VBAP | MANDT | TVM5 | MANDT |
| MVGR5 | VBAP | MVGR5 | TVM5 | MVGR5 |
| OBJNR | VBAP | MANDT | ONR00 | MANDT |
| OBJNR | VBAP | OBJNR | ONR00 | OBJNR |
| OIBWTAR_EX | SYST | MANDT | T149D | MANDT |
| OIBWTAR_EX | VBAP | OIBWTAR_EX | T149D | BWTAR |
| OIBWTAR_IM | SYST | MANDT | T149D | MANDT |
| OIBWTAR_IM | VBAP | OIBWTAR_IM | T149D | BWTAR |
| OIC_DCITYC | SYST | MANDT | T005G | MANDT |
| OIC_DCITYC | VBAP | OIC_DLAND1 | T005G | LAND1 |
| OIC_DCITYC | VBAP | OIC_DREGIO | T005G | REGIO |
| OIC_DCITYC | VBAP | OIC_DCITYC | T005G | CITYC |
| OIC_DCOUNC | VBAP | OIC_DREGIO | T005E | REGIO |
| OIC_DCOUNC | VBAP | OIC_DCOUNC | T005E | COUNC |
| OIC_DCOUNC | SYST | MANDT | T005E | MANDT |
| OIC_DCOUNC | VBAP | OIC_DLAND1 | T005E | LAND1 |
| OIC_DLAND1 | SYST | MANDT | T005 | MANDT |
| OIC_DLAND1 | VBAP | OIC_DLAND1 | T005 | LAND1 |
| OIC_DREGIO | VBAP | OIC_DREGIO | T005S | BLAND |
| OIC_DREGIO | SYST | MANDT | T005S | MANDT |
| OIC_DREGIO | VBAP | OIC_DLAND1 | T005S | LAND1 |
| OIC_LIFNR | SYST | MANDT | LFA1 | MANDT |
| OIC_LIFNR | VBAP | OIC_LIFNR | LFA1 | LIFNR |
| OIC_MOT | SYST | MANDT | TVTR | MANDT |
| OIC_MOT | VBAP | OIC_MOT | TVTR | VKTRA |
| OIC_OCITYC | SYST | MANDT | T005G | MANDT |
| OIC_OCITYC | VBAP | OIC_OLAND1 | T005G | LAND1 |
| OIC_OCITYC | VBAP | OIC_OREGIO | T005G | REGIO |
| OIC_OCITYC | VBAP | OIC_OCITYC | T005G | CITYC |
| OIC_OCOUNC | VBAP | OIC_OCOUNC | T005E | COUNC |
| OIC_OCOUNC | SYST | MANDT | T005E | MANDT |
| OIC_OCOUNC | VBAP | OIC_OLAND1 | T005E | LAND1 |
| OIC_OCOUNC | VBAP | OIC_OREGIO | T005E | REGIO |
| OIC_OLAND1 | SYST | MANDT | T005 | MANDT |
| OIC_OLAND1 | VBAP | OIC_OLAND1 | T005 | LAND1 |
| OIC_OREGIO | SYST | MANDT | T005S | MANDT |
| OIC_OREGIO | VBAP | OIC_OLAND1 | T005S | LAND1 |
| OIC_OREGIO | VBAP | OIC_OREGIO | T005S | BLAND |
| OIDRC | VBAP | MANDT | OICDC | MANDT |
| OIDRC | VBAP | OIDRC | OICDC | OIDRC |
| OIEXGTYP | SYST | MANDT | TOIA2 | MANDT |
| OIEXGTYP | VBAP | OIEXGTYP | TOIA2 | EXGTYP |
| OIHANTYP | T000 | MANDT | OIH5 | MANDT |
| OIHANTYP | VBAP | OIHANTYP | OIH5 | HANTYP |
| OIHANTYP_EX | VBAP | OIHANTYP_EX | OIH5 | HANTYP |
| OIHANTYP_EX | SYST | MANDT | OIH5 | MANDT |
| OIHANTYP_IM | SYST | MANDT | OIH5 | MANDT |
| OIHANTYP_IM | VBAP | OIHANTYP_IM | OIH5 | HANTYP |
| OIH_LCFOL | VBAP | OIH_LICTP | OIHL | LICTP |
| OIH_LCFOL | MANDT | VBAP | OIHL | MANDT |
| OIH_LCFOL | VBAP | OIH_LCFOL | OIHL | LICIN |
| OIH_LCFOL_EX | SYST | MANDT | OIHL | MANDT |
| OIH_LCFOL_EX | VBAP | OIH_LCFOL_EX | OIHL | LICIN |
| OIH_LCFOL_EX | VBAP | OIH_LICTP_EX | OIHL | LICTP |
| OIH_LICTP | VBAP | MANDT | OIH20 | MANDT |
| OIH_LICTP | VBAP | OIH_LICTP | OIH20 | LICTP |
| OIH_LICTP_EX | VBAP | OIH_LICTP_EX | OIH20 | LICTP |
| OIH_LICTP_EX | SYST | MANDT | OIH20 | MANDT |
| OIINEX | T000 | MANDT | OIH16 | MANDT |
| OIINEX | VBAP | OIINEX | OIH16 | INEX |
| OIINEX_EX | SYST | MANDT | OIH16 | MANDT |
| OIINEX_EX | VBAP | OIINEX_EX | OIH16 | INEX |
| OINETCYC | SYST | MANDT | T008 | MANDT |
| OINETCYC | VBAP | OINETCYC | T008 | ZAHLS |
| OITAXFROM | T000 | MANDT | OIH4 | MANDT |
| OITAXFROM | VBAP | OITAXFROM | OIH4 | TAXKEY |
| OITAXFROM_EX | SYST | MANDT | OIH4 | MANDT |
| OITAXFROM_EX | VBAP | OITAXFROM_EX | OIH4 | TAXKEY |
| OITAXFROM_IM | SYST | MANDT | OIH4 | MANDT |
| OITAXFROM_IM | VBAP | OITAXFROM_IM | OIH4 | TAXKEY |
| OITAXGRP | T000 | MANDT | OIH2 | MANDT |
| OITAXGRP | VBAP | OITAXGRP | OIH2 | TAXGRP |
| OITAXGRP_EX | SYST | MANDT | OIH2 | MANDT |
| OITAXGRP_EX | VBAP | OITAXGRP_EX | OIH2 | TAXGRP |
| OITAXGRP_IM | SYST | MANDT | OIH2 | MANDT |
| OITAXGRP_IM | VBAP | OITAXGRP_IM | OIH2 | TAXGRP |
| OITAXTO | T000 | MANDT | OIH4 | MANDT |
| OITAXTO | VBAP | OITAXTO | OIH4 | TAXKEY |
| OITAXTO_EX | SYST | MANDT | OIH4 | MANDT |
| OITAXTO_EX | VBAP | OITAXTO_EX | OIH4 | TAXKEY |
| OITAXTO_IM | SYST | MANDT | OIH4 | MANDT |
| OITAXTO_IM | VBAP | OITAXTO_IM | OIH4 | TAXKEY |
| PLAVO | VBAP | MANDT | TVZP | MANDT |
| PLAVO | VBAP | PLAVO | TVZP | PLAVO |
| PMATN | VBAP | MANDT | MARA | MANDT |
| PMATN | VBAP | PMATN | MARA | MATNR |
| POSNR | VBAP | MANDT | VBUP | MANDT |
| POSNR | VBAP | VBELN | VBUP | VBELN |
| POSNR | VBAP | POSNR | VBUP | POSNR |
| POSNV | VBAP | MANDT | VBUP | MANDT |
| POSNV | VBAP | VBELV | VBUP | VBELN |
| POSNV | VBAP | POSNV | VBUP | POSNR |
| PRBME | VBAP | MANDT | T006 | MANDT |
| PRBME | VBAP | PRBME | T006 | MSEHI |
| PRODH | VBAP | PRODH | T179 | PRODH |
| PRODH | VBAP | MANDT | T179 | MANDT |
| PROVG | VBAP | PROVG | TVPR | PROVG |
| PROVG | VBAP | MANDT | TVPR | MANDT |
| PSTYV | VBAP | MANDT | TVPT | MANDT |
| PSTYV | VBAP | PSTYV | TVPT | PSTYV |
| PS_PSP_PNR | VBAP | MANDT | PRPS | MANDT |
| PS_PSP_PNR | VBAP | PS_PSP_PNR | PRPS | PSPNR |
| ROUTE | VBAP | MANDT | TVRO | MANDT |
| ROUTE | VBAP | ROUTE | TVRO | ROUTE |
| SERAIL | VBAP | MANDT | T377P | MANDT |
| SERAIL | VBAP | SERAIL | T377P | SERAIL |
| SERNR | VBAP | MANDT | SNUM | MANDT |
| SERNR | VBAP | SERNR | SNUM | SERNR |
| SKOPF | VBAP | MANDT | WSOH | MANDT |
| SKOPF | VBAP | SKOPF | WSOH | SKOPF |
| SOBKZ | VBAP | MANDT | T148 | MANDT |
| SOBKZ | VBAP | SOBKZ | T148 | SOBKZ |
| SPART | VBAP | MANDT | TSPA | MANDT |
| SPART | VBAP | SPART | TSPA | SPART |
| SUGRD | VBAP | SUGRD | TVSU | SUGRD |
| SUGRD | VBAP | MANDT | TVSU | MANDT |
| UKONM | VBAP | MANDT | T178 | MANDT |
| UKONM | VBAP | UKONM | T178 | KONDM |
| UPMAT | VBAP | MANDT | MARA | MANDT |
| UPMAT | VBAP | UPMAT | MARA | MATNR |
| VBELN | VBAP | VBELN | VBUK | VBELN |
| VBELN | VBAP | MANDT | VBUK | MANDT |
| VBELV | VBAP | MANDT | VBUK | MANDT |
| VBELV | VBAP | VBELV | VBUK | VBELN |
| VGBEL | VBAP | MANDT | VBUK | MANDT |
| VGBEL | VBAP | VGBEL | VBUK | VBELN |
| VGPOS | VBAP | MANDT | VBUP | MANDT |
| VGPOS | VBAP | VGBEL | VBUP | VBELN |
| VGPOS | VBAP | VGPOS | VBUP | POSNR |
| VKAUS | VBAP | MANDT | TVLV | MANDT |
| VKAUS | VBAP | VKAUS | TVLV | ABRVW |
| VKGRU | VBAP | MANDT | TVRMAVK | MANDT |
| VKGRU | VBAP | VKGRU | TVRMAVK | VORGA |
| VOLEH | VBAP | MANDT | T006 | MANDT |
| VOLEH | VBAP | VOLEH | T006 | MSEHI |
| VPMAT | VBAP | MANDT | MARA | MANDT |
| VPMAT | VBAP | VPMAT | MARA | MATNR |
| VPWRK | VBAP | MANDT | T001W | MANDT |
| VPWRK | VBAP | VPWRK | T001W | WERKS |
| VRKME | VBAP | MANDT | T006 | MANDT |
| VRKME | VBAP | VRKME | T006 | MSEHI |
| VSTEL | VBAP | MANDT | TVST | MANDT |
| VSTEL | VBAP | VSTEL | TVST | VSTEL |
| WAERK | VBAP | WAERK | TCURC | WAERS |
| WAERK | VBAP | MANDT | TCURC | MANDT |
| WKTNR | VBAP | MANDT | VBUK | MANDT |
| WKTNR | VBAP | WKTNR | VBUK | VBELN |
| WKTPS | VBAP | MANDT | VBUP | MANDT |
| WKTPS | VBAP | VBELN | VBUP | VBELN |
| WKTPS | VBAP | WKTPS | VBUP | POSNR |
| ZIEME | VBAP | MANDT | T006 | MANDT |
| ZIEME | VBAP | ZIEME | T006 | MSEHI |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/vbap.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
