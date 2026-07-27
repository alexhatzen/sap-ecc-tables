---
table_name: LIPS
module: SD
short_description: "SD document: Delivery: Item data"
source_url: https://leanx.eu/en/sap/table/lips.html
scraped_date: 2026-07-27
field_count: 377
key_field_count: 3
fk_relationship_count: 246
---

# LIPS — SD document: Delivery: Item data

## Overview
LIPS (SD document: Delivery: Item data) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link LIPS to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| VBELN | Y | VBELN_VL | VBUK | CHAR | 10 | 0 | Delivery |
| POSNR | Y | POSNR_VL | VBUP | NUMC | 6 | 0 | Delivery Item |
| PSTYV |  | PSTYV_VL | TVPT | CHAR | 4 | 0 | Delivery item category |
| ERNAM |  | ERNAM |  | CHAR | 12 | 0 | Name of Person who Created the Object |
| ERZET |  | ERZET |  | TIMS | 6 | 0 | Entry time |
| ERDAT |  | ERDAT |  | DATS | 8 | 0 | Date on Which Record Was Created |
| MATNR |  | MATNR | MARA | CHAR | 18 | 0 | Material Number |
| MATWA |  | MATWA | MARA | CHAR | 18 | 0 | Material entered |
| MATKL |  | MATKL | T023 | CHAR | 9 | 0 | Material Group |
| WERKS |  | WERKS_D | T001W | CHAR | 4 | 0 | Plant |
| LGORT |  | LGORT_D | T001L | CHAR | 4 | 0 | Storage Location |
| CHARG |  | CHARG_D | MCHA | CHAR | 10 | 0 | Batch Number |
| LICHN |  | LICHN |  | CHAR | 15 | 0 | Vendor Batch Number |
| KDMAT |  | KDMAT |  | CHAR | 35 | 0 | Material belonging to the customer |
| PRODH |  | PRODH_D | T179 | CHAR | 18 | 0 | Product hierarchy |
| LFIMG |  | LFIMG |  | QUAN | 13 | 3 | Actual quantity delivered (in sales units) |
| MEINS |  | MEINS | T006 | UNIT | 3 | 0 | Base Unit of Measure |
| VRKME |  | VRKME | T006 | UNIT | 3 | 0 | Sales unit |
| UMVKZ |  | UMVKZ |  | DEC | 5 | 0 | Numerator (factor) for conversion of sales quantity into SKU |
| UMVKN |  | UMVKN |  | DEC | 5 | 0 | Denominator (Divisor) for Conversion of Sales Qty into SKU |
| NTGEW |  | NTGEW_15 |  | QUAN | 15 | 3 | Net weight |
| BRGEW |  | BRGEW_15 |  | QUAN | 15 | 3 | Gross weight |
| GEWEI |  | GEWEI | T006 | UNIT | 3 | 0 | Weight Unit |
| VOLUM |  | VOLUM_15 |  | QUAN | 15 | 3 | Volume |
| VOLEH |  | VOLEH | T006 | UNIT | 3 | 0 | Volume unit |
| KZTLF |  | KZTLF |  | CHAR | 1 | 0 | Partial delivery at item level |
| UEBTK |  | UEBTK |  | CHAR | 1 | 0 | Indicator: Unlimited Overdelivery Allowed |
| UEBTO |  | UEBTO |  | DEC | 3 | 1 | Overdelivery Tolerance Limit |
| UNTTO |  | UNTTO |  | DEC | 3 | 1 | Underdelivery Tolerance Limit |
| CHSPL |  | CHSPL |  | CHAR | 1 | 0 | Batch split allowed |
| FAKSP |  | FAKSP | TVFS | CHAR | 2 | 0 | Block |
| MBDAT |  | MBDAT |  | DATS | 8 | 0 | Material Staging/Availability Date |
| LGMNG |  | LGMNG |  | QUAN | 13 | 3 | Actual quantity delivered in stockkeeping units |
| ARKTX |  | ARKTX |  | CHAR | 40 | 0 | Short text for sales order item |
| LGPBE |  | LGPBE |  | CHAR | 10 | 0 | Storage Bin |
| VBELV |  | VBELV | VBUK | CHAR | 10 | 0 | Originating document |
| POSNV |  | POSNV | VBUP | NUMC | 6 | 0 | Originating item |
| VBTYV |  | VBTYP |  | CHAR | 1 | 0 | SD document category |
| VGSYS |  | VGLOGSYS | TBDLS | CHAR | 10 | 0 | Logical System in the Preceding Document |
| VGBEL |  | VGBEL | VBUK | CHAR | 10 | 0 | Document number of the reference document |
| VGPOS |  | VGPOS | VBUP | NUMC | 6 | 0 | Item number of the reference item |
| UPFLU |  | UPFLL |  | CHAR | 1 | 0 | Update indicator for delivery document flow |
| UEPOS |  | UEPOS | VBUP | NUMC | 6 | 0 | Higher-level item in bill of material structures |
| FKREL |  | FKREL |  | CHAR | 1 | 0 | Relevant for Billing |
| LADGR |  | LADGR | TLGR | CHAR | 4 | 0 | Loading Group |
| TRAGR |  | TRAGR | TTGR | CHAR | 4 | 0 | Transportation Group |
| KOMKZ |  | KOMKZ |  | CHAR | 1 | 0 | Indicator for picking control |
| LGNUM |  | LGNUM | T300 | CHAR | 3 | 0 | Warehouse Number / Warehouse Complex |
| LISPL |  | LNSPL_LIPS |  | CHAR | 1 | 0 | Split to warehouse number required |
| LGTYP |  | LGTYP | T301 | CHAR | 3 | 0 | Storage Type |
| LGPLA |  | LGPLA | LAGP | CHAR | 10 | 0 | Storage Bin |
| BWTEX |  | BWTEX |  | CHAR | 1 | 0 | Indicator: Separate valuation |
| BWART |  | BWART | T156 | CHAR | 3 | 0 | Movement Type (Inventory Management) |
| BWLVS |  | BWLVS | T333 | NUMC | 3 | 0 | Movement Type for Warehouse Management |
| KZDLG |  | LVS_KZDLG |  | CHAR | 1 | 0 | Indicator: dynamic storage bin in warehouse management |
| BDART |  | BDART |  | CHAR | 2 | 0 | Requirement type |
| PLART |  | PLART |  | CHAR | 1 | 0 | Planning type |
| MTART |  | MTART | T134 | CHAR | 4 | 0 | Material Type |
| XCHPF |  | XCHPF |  | CHAR | 1 | 0 | Batch management requirement indicator |
| XCHAR |  | XCHAR |  | CHAR | 1 | 0 | Batch management indicator (internal) |
| VGREF |  | VGREF |  | CHAR | 1 | 0 | Preceding document has resulted from reference |
| POSAR |  | POSAR |  | CHAR | 1 | 0 | Item type |
| BWTAR |  | BWTAR_D | T149D | CHAR | 10 | 0 | Valuation Type |
| SUMBD |  | SUMBD |  | CHAR | 1 | 0 | Summing up of requirements |
| MTVFP |  | MTVFP | TMVF | CHAR | 2 | 0 | Checking Group for Availability Check |
| EANNR |  | EANNR |  | CHAR | 13 | 0 | European Article Number (EAN) - obsolete!!!!! |
| GSBER |  | GSBER | TGSB | CHAR | 4 | 0 | Business Area |
| VKBUR |  | VKBUR | TVBUR | CHAR | 4 | 0 | Sales Office |
| VKGRP |  | VKGRP | TVKGR | CHAR | 3 | 0 | Sales Group |
| VTWEG |  | VTWEG | TVTW | CHAR | 2 | 0 | Distribution Channel |
| SPART |  | SPART | TSPA | CHAR | 2 | 0 | Division |
| GRKOR |  | GRKOR |  | NUMC | 3 | 0 | Delivery group (items are delivered together) |
| FMENG |  | FMENG |  | CHAR | 1 | 0 | Quantity is Fixed |
| ANTLF |  | ANTLF |  | DEC | 1 | 0 | Maximum Number of Partial Deliveries Allowed Per Item |
| VBEAF |  | VBEAF |  | DEC | 5 | 2 | Fixed shipping processing time in days (= setup time) |
| VBEAV |  | VBEAV |  | DEC | 5 | 2 | Variable shipping processing time in days |
| STAFO |  | STAFO |  | CHAR | 6 | 0 | Update group for statistics update |
| WAVWR |  | WAVWR |  | CURR | 13 | 2 | Cost in document currency |
| KZWI1 |  | KZWI1 |  | CURR | 13 | 2 | Subtotal 1 from pricing procedure for condition |
| KZWI2 |  | KZWI2 |  | CURR | 13 | 2 | Subtotal 2 from pricing procedure for condition |
| KZWI3 |  | KZWI3 |  | CURR | 13 | 2 | Subtotal 3 from pricing procedure for condition |
| KZWI4 |  | KZWI4 |  | CURR | 13 | 2 | Subtotal 4 from pricing procedure for condition |
| KZWI5 |  | KZWI5 |  | CURR | 13 | 2 | Subtotal 5 from pricing procedure for condition |
| KZWI6 |  | KZWI6 |  | CURR | 13 | 2 | Subtotal 6 from pricing procedure for condition |
| SOBKZ |  | SOBKZ | T148 | CHAR | 1 | 0 | Special Stock Indicator |
| AEDAT |  | AEDAT |  | DATS | 8 | 0 | Changed On |
| EAN11 |  | EAN11 |  | CHAR | 18 | 0 | International Article Number (EAN/UPC) |
| KVGR1 |  | KVGR1 | TVV1 | CHAR | 3 | 0 | Customer group 1 |
| KVGR2 |  | KVGR2 | TVV2 | CHAR | 3 | 0 | Customer group 2 |
| KVGR3 |  | KVGR3 | TVV3 | CHAR | 3 | 0 | Customer group 3 |
| KVGR4 |  | KVGR4 | TVV4 | CHAR | 3 | 0 | Customer group 4 |
| KVGR5 |  | KVGR5 | TVV5 | CHAR | 3 | 0 | Customer group 5 |
| MVGR1 |  | MVGR1 | TVM1 | CHAR | 3 | 0 | Material group 1 |
| MVGR2 |  | MVGR2 | TVM2 | CHAR | 3 | 0 | Material group 2 |
| MVGR3 |  | MVGR3 | TVM3 | CHAR | 3 | 0 | Material group 3 |
| MVGR4 |  | MVGR4 | TVM4 | CHAR | 3 | 0 | Material group 4 |
| MVGR5 |  | MVGR5 | TVM5 | CHAR | 3 | 0 | Material group 5 |
| VPZUO |  | VPZUO |  | CHAR | 1 | 0 | Allocation Indicator |
| VGTYP |  | VBTYP |  | CHAR | 1 | 0 | SD document category |
| RFVGTYP |  | RFVGTYP |  | CHAR | 1 | 0 | Type of preceding document in central system |
| KOSTL |  | KOSTL | CSKS | CHAR | 10 | 0 | Cost Center |
| KOKRS |  | KOKRS | TKA01 | CHAR | 4 | 0 | Controlling Area |
| PAOBJNR |  | RKEOBJNR |  | NUMC | 10 | 0 | Profitability Segment Number (CO-PA) |
| PRCTR |  | PRCTR |  | CHAR | 10 | 0 | Profit Center |
| PS_PSP_PNR |  | PS_PSP_PNR |  | NUMC | 8 | 0 | Work Breakdown Structure Element (WBS Element) |
| AUFNR |  | AUFNR | AUFK | CHAR | 12 | 0 | Order Number |
| POSNR_PP |  | CO_POSNR |  | NUMC | 4 | 0 | Order Item Number |
| KDAUF |  | KDAUF |  | CHAR | 10 | 0 | Sales Order Number |
| KDPOS |  | KDPOS |  | NUMC | 6 | 0 | Item Number in Sales Order |
| VPMAT |  | VPMAT | MARA | CHAR | 18 | 0 | Planning material |
| VPWRK |  | VPWRK | T001W | CHAR | 4 | 0 | Planning plant |
| PRBME |  | PRBME | T006 | UNIT | 3 | 0 | Base unit of measure for product group |
| UMREF |  | UMREFF |  | FLTP | 16 | 16 | Conversion factor: quantities |
| KNTTP |  | KNTTP | T163K | CHAR | 1 | 0 | Account Assignment Category |
| KZVBR |  | KZVBR |  | CHAR | 1 | 0 | Consumption Posting |
| FIPOS |  | FIPOS |  | CHAR | 14 | 0 | Commitment Item |
| FISTL |  | FISTL |  | CHAR | 16 | 0 | Funds Center |
| GEBER |  | BP_GEBER |  | CHAR | 10 | 0 | Fund |
| PCKPF |  | PCKPF |  | CHAR | 1 | 0 | Packing control |
| BEDAR_LF |  | BEDAR | T459K | CHAR | 3 | 0 | Requirements class |
| CMPNT |  | CMPNT |  | CHAR | 1 | 0 | ID: Item with active credit function / relevant for credit |
| KCMENG |  | KCMENG |  | QUAN | 15 | 3 | Cumulative batch quantity of all split items (in StckUnit) |
| KCBRGEW |  | KCBRGEW |  | QUAN | 15 | 3 | Cumulative gross weight of all batch split items |
| KCNTGEW |  | KCNTGEW |  | QUAN | 15 | 3 | Cumulative net weight of all batch split items |
| KCVOLUM |  | KCVOLUM |  | QUAN | 15 | 3 | Cumulative volume of all batch split items |
| UECHA |  | UECHA | LIPS | NUMC | 6 | 0 | Higher-Level Item of Batch Split Item |
| CUOBJ |  | CUOBJ_VA |  | NUMC | 18 | 0 | Configuration |
| CUOBJ_CH |  | CUOBJ_CH |  | NUMC | 18 | 0 | Internal object number of the batch classification |
| ANZSN |  | ANZSN |  | INT4 | 10 | 0 | Number of serial numbers |
| SERAIL |  | SERAIL | T377P | CHAR | 4 | 0 | Serial Number Profile |
| KCGEWEI |  | GEWEI | T006 | UNIT | 3 | 0 | Weight Unit |
| KCVOLEH |  | VOLEH | T006 | UNIT | 3 | 0 | Volume unit |
| SERNR |  | SERNR | SNUM | CHAR | 8 | 0 | BOM explosion number |
| ABRLI |  | ABRLI | VBLB | NUMC | 4 | 0 | Internal delivery schedule number |
| ABART |  | ABART |  | CHAR | 1 | 0 | Release type |
| ABRVW |  | ABRVW | TVLV | CHAR | 3 | 0 | Usage Indicator |
| QPLOS |  | QPLOS | QALS | NUMC | 12 | 0 | Inspection Lot Number |
| QTLOS |  | QTLOS |  | NUMC | 6 | 0 | Partial lot number |
| NACHL |  | NACHL |  | CHAR | 1 | 0 | Customer has not posted goods receipt |
| MAGRV |  | MAGRV | TVEGR | CHAR | 4 | 0 | Material Group: Packaging Materials |
| OBJKO |  | OBJKO |  | CHAR | 22 | 0 | Object number at header level |
| OBJPO |  | OBJPO |  | CHAR | 22 | 0 | Object number at item level |
| AESKD |  | AESKD |  | CHAR | 17 | 0 | Customer Engineering Change Status |
| SHKZG |  | SHKZG_VA |  | CHAR | 1 | 0 | Returns Item |
| PROSA |  | PROSA |  | CHAR | 1 | 0 | ID for material determination |
| UEPVW |  | UEPVW |  | CHAR | 1 | 0 | ID for higher-level item usage |
| EMPST |  | EMPST |  | CHAR | 25 | 0 | Receiving point |
| ABTNR |  | ABTNR | TSAB | CHAR | 4 | 0 | Department number |
| KOQUI |  | KOQUI |  | CHAR | 1 | 0 | Picking is subject to confirmation |
| STADAT |  | STADAT |  | DATS | 8 | 0 | Statistics date |
| AKTNR |  | WAKTION | WAKH | CHAR | 10 | 0 | Promotion |
| KNUMH_CH |  | KNUMH_CH |  | CHAR | 10 | 0 | Number of condition record from batch determination |
| PREFE |  | PREFE |  | CHAR | 1 | 0 | Preference indicator in export/import |
| EXART |  | EXART |  | CHAR | 2 | 0 | Business Transaction Type for Foreign Trade |
| CLINT |  | CLINT | KLAH | NUMC | 10 | 0 | Internal Class Number |
| CHMVS |  | CHMVS |  | NUMC | 3 | 0 | Batches: Exit to quantity proposal |
| ABELN |  | ABELN | AUKO | CHAR | 10 | 0 | Allocation Table Number |
| ABELP |  | ABELP | AUPO | NUMC | 5 | 0 | Item number of allocation table |
| LFIMG_FLO |  | LFIMG_FLO |  | FLTP | 16 | 16 | Internal field/ Do not use / LFIMG in float / MUM |
| LGMNG_FLO |  | LGMNG_FLO |  | FLTP | 16 | 16 | Internal field/ Do not use / LGMNG in float / MUM |
| KCMENG_FLO |  | KCMENG_FLO |  | FLTP | 16 | 16 | Internal field/ Do not use / KCMENG in float / MUM |
| KZUMW |  | KZUMW |  | CHAR | 1 | 0 | Environmentally Relevant |
| KMPMG |  | KMPMG |  | QUAN | 13 | 3 | Component quantity |
| AUREL |  | AUREL |  | CHAR | 1 | 0 | Relevant to Allocation Table |
| KPEIN |  | KPEIN |  | DEC | 5 | 0 | Condition pricing unit |
| KMEIN |  | KMEIN | T006 | UNIT | 3 | 0 | Condition unit |
| NETPR |  | NETPR |  | CURR | 11 | 2 | Net price |
| NETWR |  | NETWR |  | CURR | 15 | 2 | Net Value in Document Currency |
| KOWRR |  | KOWRR |  | CHAR | 1 | 0 | Statistical values |
| KZBEW |  | KZBEW |  | CHAR | 1 | 0 | Movement Indicator |
| MFRGR |  | MFRGR | TMFG | CHAR | 8 | 0 | Material freight group |
| CHHPV |  | CHHPV |  | CHAR | 1 | 0 | Pack accumulated batches / movement type item |
| ABFOR |  | ABSFORM_CM | T691K | CHAR | 2 | 0 | Form of payment guarantee |
| ABGES |  | ABGES_CM |  | FLTP | 16 | 16 | Guaranteed (factor between 0 and 1) |
| MBUHR |  | MBUHR |  | TIMS | 6 | 0 | Material Staging Time (Local, Relating to a Plant) |
| WKTNR |  | WKTNR | VBUK | CHAR | 10 | 0 | Value contract no. |
| WKTPS |  | WKTPS | VBUP | NUMC | 6 | 0 | Value contract item |
| J_1BCFOP |  | J_1BCFOP | J_1BAG | CHAR | 10 | 0 | CFOP Code and Extension |
| J_1BTAXLW1 |  | J_1BTAXLW1 | J_1BATL1 | CHAR | 3 | 0 | Tax law: ICMS |
| J_1BTAXLW2 |  | J_1BTAXLW2 | J_1BATL2 | CHAR | 3 | 0 | Tax law: IPI |
| J_1BTXSDC |  | J_1BTXSDC_ | J_1BTXSDC | CHAR | 2 | 0 | SD tax code |
| SITUA |  | SITUA |  | CHAR | 2 | 0 | Indicator for situation |
| RSNUM |  | RSNUM |  | NUMC | 10 | 0 | Number of Reservation/Dependent Requirement |
| RSPOS |  | RSPOS |  | NUMC | 4 | 0 | Item Number of Reservation/Dependent Requirement |
| RSART |  | RSART |  | CHAR | 1 | 0 | Record type |
| KANNR |  | KANNR |  | CHAR | 35 | 0 | KANBAN/sequence number |
| KZFME |  | KZFME |  | CHAR | 1 | 0 | ID: Leading unit of measure for completing a transaction |
| PROFL |  | ADGE_PROFL | TDG41 | CHAR | 3 | 0 | Dangerous Goods Indicator Profile |
| KCMENGVME |  | KCMENG_VME |  | QUAN | 15 | 3 | Cumulative batch quantity of all split items in sales units |
| KCMENGVMEF |  | KCMENGVMEF |  | FLTP | 16 | 16 | Cumulated batch split quantity in VRKME and float |
| KZBWS |  | KZBWS |  | CHAR | 1 | 0 | Valuation of Special Stock |
| PSPNR |  | PS_INTNR |  | NUMC | 8 | 0 | Project definition (internal) |
| EPRIO |  | EPRIO |  | CHAR | 4 | 0 | Withdrawal sequence group for stocks |
| RULES |  | BF_RULES | T434R | CHAR | 4 | 0 | Stock determination rule |
| KZBEF |  | LVS_KZBEF |  | CHAR | 1 | 0 | Indicator Inventory Management active |
| MPROF |  | MPROF |  | CHAR | 4 | 0 | Manufacturer Part Profile |
| EMATN |  | EMATN | MARA | CHAR | 18 | 0 | Material Number Corresponding to Manufacturer Part Number |
| LGBZO |  | LGBZO | T30C | CHAR | 10 | 0 | Staging Area for Warehouse Complex |
| HANDLE |  | TSEGGUID_LIPS |  | CHAR | 22 | 0 | Worldwide unique key for LIPS-VBELN & LIPS_POSNR |
| VERURPOS |  | VERURPOS |  | NUMC | 6 | 0 | Distribution delivery: Original item |
| LIFEXPOS |  | LIFEXPOS |  | NUMC | 6 | 0 | External item number |
| NOATP |  | NO_ATP_CHECK |  | CHAR | 1 | 0 | Indicator: deactivate availability check |
| NOPCK |  | NO_PICKING |  | CHAR | 1 | 0 | Indicator: not relevant for picking |
| RBLVS |  | RBLVS |  | NUMC | 3 | 0 | Reference movement type for WM from material movements |
| BERID |  | BERID | MDLV | CHAR | 10 | 0 | MRP Area |
| BESTQ |  | BESTQ |  | CHAR | 1 | 0 | Stock Category in the Warehouse Management System |
| UMBSQ |  | BESTQ |  | CHAR | 1 | 0 | Stock Category in the Warehouse Management System |
| UMMAT |  | UMMAT |  | CHAR | 18 | 0 | Receiving/Issuing Material |
| UMWRK |  | UMWRK |  | CHAR | 4 | 0 | Receiving/Issuing Plant |
| UMLGO |  | UMLGO |  | CHAR | 4 | 0 | Receiving/Issuing Storage Location |
| UMCHA |  | UMCHA |  | CHAR | 10 | 0 | Receiving/Issuing Batch |
| UMBAR |  | UMBAR |  | CHAR | 10 | 0 | Valuation Type of Transfer Batch |
| UMSOK |  | UMSOK |  | CHAR | 1 | 0 | Special Stock Indicator for Physical Stock Transfer |
| SONUM |  | LVS_SONUM |  | CHAR | 16 | 0 | Special Stock Number |
| USONU |  | LVS_SONUM |  | CHAR | 16 | 0 | Special Stock Number |
| AKKUR |  | AKKUR |  | DEC | 9 | 5 | Exchange rate for letter-of-credit procg in foreign trade |
| AKMNG |  | AKMNG |  | CHAR | 1 | 0 | Current Qty Field for Arithmetic Operations in Doc.Process. |
| VKGRU |  | VKGRU |  | CHAR | 3 | 0 | Repair Processing: Classification of Items |
| SHKZG_UM |  | SHKZG_UM |  | CHAR | 1 | 0 | Indicator: UNMAT in main posting |
| INSMK |  | MB_INSMK |  | CHAR | 1 | 0 | Stock Type |
| KZECH |  | KZECH |  | CHAR | 1 | 0 | Determination of batch entry in the production/process order |
| FLGWM |  | FLGWM |  | CHAR | 1 | 0 | Indicator: Copy dest. storage data from preceding document |
| BERKZ |  | BERKZ |  | CHAR | 1 | 0 | Material Staging Indicator for Production Supply |
| HUPOS |  | HUPOS |  | CHAR | 1 | 0 | Indicator: Delivery item is a HU item |
| NOWAB |  | NOWAB |  | CHAR | 1 | 0 | Indicator: Item Not Relevant for Goods Movements |
| KONTO |  | SAKNR |  | CHAR | 10 | 0 | G/L Account Number |
| KZEAR |  | KZEAR |  | CHAR | 1 | 0 | Final Issue for This Reservation |
| HSDAT |  | HSDAT |  | DATS | 8 | 0 | Date of Manufacture |
| VFDAT |  | VFDAT |  | DATS | 8 | 0 | Shelf Life Expiration or Best-Before Date |
| LFGJA |  | LFGJA |  | NUMC | 4 | 0 | Fiscal Year of Current Period |
| LFBNR |  | LFBNR |  | CHAR | 10 | 0 | Document No. of a Reference Document |
| LFPOS |  | LFPOS |  | NUMC | 4 | 0 | Item of a Reference Document |
| GRUND |  | MB_GRUND |  | NUMC | 4 | 0 | Reason for goods movment |
| FOBWA |  | FOBWA |  | CHAR | 3 | 0 | Subsequent movement type |
| DLVTP |  | DLVTP |  | CHAR | 2 | 0 | Delivery Category |
| EXBWR |  | EXBWR |  | CURR | 13 | 2 | Externally Entered Posting Amount in Local Currency |
| BPMNG |  | BPMNG |  | QUAN | 13 | 3 | Quantity in Purchase Order Price Unit |
| EXVKW |  | EXVKW |  | CURR | 13 | 2 | Externally Entered Sales Value in Local Currency |
| CMPRE_FLT |  | CMPRE_FLT |  | FLTP | 16 | 16 | Item credit price |
| KZPOD |  | KZPOD |  | CHAR | 1 | 0 | POD indicator (relevance, verification, confirmation) |
| LFDEZ |  | LFDEZ |  | CHAR | 1 | 0 | Not relevant for distribution for WMS |
| UMREV |  | LE_UMREV |  | FLTP | 16 | 16 | Conversion Factor of Delivery Quantity VRKME for MEINS |
| PODREL |  | PODREL |  | CHAR | 1 | 0 | POD Control (Proof of Delivery) |
| KZUML |  | KZUML |  | CHAR | 1 | 0 | Stock transfer/transfer posting |
| FKBER |  | FKBER |  | CHAR | 16 | 0 | Functional Area |
| GRANT_NBR |  | GM_GRANT_NBR |  | CHAR | 20 | 0 | Grant |
| KZWSO |  | KZWSO |  | CHAR | 1 | 0 | Units of measure usage |
| GMCONTROL |  | GMCONTROL |  | CHAR | 1 | 0 | Goods Movement Control |
| POSTING_CHANGE |  | POSTING_CHANGE |  | CHAR | 1 | 0 | Goods Movement Control: HU |
| UM_PS_PSP_PNR |  | UM_PS_PSP_PNR |  | NUMC | 8 | 0 | Receiving/Issuing (WBS Element) |
| PRE_VL_ETENS |  | ETENS |  | NUMC | 4 | 0 | Sequential Number of Vendor Confirmation |
| SPE_GEN_ELIKZ |  | ELIKZ |  | CHAR | 1 | 0 | "Delivery Completed" Indicator |
| SPE_SCRAP_IND |  | /SPE/DELIVERY_SCRAP_IND |  | CHAR | 1 | 0 | Scrap Indicator for EWM Processing |
| SPE_AUTH_NUMBER |  | /SPE/RET_RMA |  | CHAR | 20 | 0 | Return Material Authorization Number |
| SPE_INSPOUT_GUID |  | /SPE/INSP_OUT_GUID_16 |  | RAW | 16 | 0 | Inspections: Inspection outcome GUID set by EWM |
| SPE_FOLLOW_UP |  | /SPE/RET_FOLLOW_UP |  | CHAR | 4 | 0 | Default Follow-Up Activity Code |
| SPE_EXP_DATE_EXT |  | /SPE/RET_EXPIRY_DATE_EXT |  | DEC | 15 | 0 | End date of validity period of returns delivery |
| SPE_EXP_DATE_INT |  | /SPE/RET_EXPIRY_DATE_INT |  | DEC | 15 | 0 | End date of internal validity period of returns delivery |
| SPE_AUTH_COMPLET |  | /SPE/RET_RMA_COMPLETED |  | CHAR | 1 | 0 | RMA completion indicator |
| ORMNG |  | ORMNG_VL |  | QUAN | 13 | 3 | Original Quantity of Delivery Item |
| SPE_ATP_TMSTMP |  | /SPE/DE_ATP_TIMESTAMP |  | DEC | 15 | 0 | ATP Time Stamp |
| SPE_ORIG_SYS |  | /SPE/INB_ORIGIN_SYS |  | CHAR | 1 | 0 | Original System Type |
| SPE_LIEFFZ |  | /SPE/LIEFFZ |  | QUAN | 15 | 3 | Cumulative Qty for SchedAgr - Vendor's Point of View |
| SPE_IMWRK |  | /SPE/IMWRK_ITEM |  | CHAR | 1 | 0 | Inbound Delivery item has Status 'In Plant' |
| SPE_LIFEXPOS2 |  | /SPE/DE_EXT_IDENT |  | CHAR | 35 | 0 | External item identifier |
| SPE_EXCEPT_CODE |  | /SPE/INB_EXCEPT_CODE_WM |  | CHAR | 4 | 0 | Exception Code Warehouse for Quantity Difference |
| SPE_KEEP_QTY |  | /SPE/KEEP_QUANTITY |  | QUAN | 13 | 3 | Retention Quantity for Scrap. Process in EWM |
| SPE_ALTERNATE |  | /SPE/DE_ALTERNATE_PART_NR |  | CHAR | 40 | 0 | Alternate Product Number |
| SPE_MAT_SUBST |  | /SPE/MAT_SUBST |  | CHAR | 1 | 0 | Reason for material substitution |
| SPE_STRUC |  | /SPE/STRUC |  | NUMC | 3 | 0 | Structure of Items That Are Delivered Together |
| SPE_APO_QNTYFAC |  | APOQUANFACTOR |  | DEC | 5 | 0 | Numerator of Quotient for Unit of Measure Conversion |
| SPE_APO_QNTYDIV |  | APOQUANDIVISOR |  | DEC | 5 | 0 | Denominator of Quotient for Unit of Measure Conversion |
| SPE_HERKL |  | HERKL |  | CHAR | 3 | 0 | Country of origin of the material |
| SPE_BXP_DATE_EXT |  | /SPE/RET_EXPIRY_DATE_EXT_B |  | DEC | 15 | 0 | Begin date of validity period of returns delivery |
| SPE_VERSION |  | /SPE/DE_DLV_VERSION |  | NUMC | 4 | 0 | Delivery Version at Confirmation |
| SPE_COMPL_MVT |  | /SPE/COMPL_MVT |  | CHAR | 1 | 0 | Completion of Goods Movements after Difference Postings |
| J_1BTAXLW4 |  | J_1BTAXLW4 | J_1BATL4A | CHAR | 3 | 0 | COFINS Tax Law |
| J_1BTAXLW5 |  | J_1BTAXLW5 | J_1BATL5 | CHAR | 3 | 0 | PIS Tax Law |
| J_1BTAXLW3 |  | J_1BTAXLW3 | J_1BATL3 | CHAR | 3 | 0 | ISS Tax Law |
| BUDGET_PD |  | FM_BUDGET_PERIOD |  | CHAR | 10 | 0 | FM: Budget Period |
| KBNKZ |  | KBNKZ |  | CHAR | 1 | 0 | Kanban Indicator |
| SITKZ |  | SITKZ |  | CHAR | 1 | 0 | Specification for Issuing Valuated Stock in Transit |
| /CWM/LFIMG |  | /CWM/LFIMG |  | QUAN | 13 | 3 | Actual Delivered Quantity in Parallel Unit of Measure |
| /CWM/LFIME |  | /CWM/LFIME |  | UNIT | 3 | 0 | CWM Delivery Unit of Measure |
| /CWM/PIKMG |  | /CWM/PIKMG |  | QUAN | 13 | 3 | Quantity Picked/Placed in Storage in Parallel UoM |
| /CWM/PIKME |  | /CWM/PIKME |  | UNIT | 3 | 0 | Picked/Stored Parallel Unit of Measure |
| /CWM/XENTER |  | /CWM/XENTER |  | CHAR | 1 | 0 | Indicator Stating Whether Quantity Clearly Entered in PUoM |
| /CWM/XTAENTER |  | /CWM/XTAENTER |  | CHAR | 1 | 0 | Indicator Stating Whether Qty to Be Entered in PUoM in TO |
| /CWM/KCMENG |  | /CWM/KCMENG |  | QUAN | 15 | 3 | Cumulatd CWM Batch Quantity of all Split Items (in StckUnit) |
| /CWM/EBUMG |  | /CWM/EBUMG |  | QUAN | 15 | 3 | Quantity to Be Posted in PUoM |
| OID_EXTBOL |  | OID_EXTBOL |  | CHAR | 16 | 0 | External bill of lading |
| OID_MISCDL |  | OID_MISCDL |  | CHAR | 16 | 0 | Miscellaneous delivery number |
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
| CMETH |  | OIB_CMETH |  | CHAR | 1 | 0 | Quantity Conversion Method |
| OITAXFROM |  | OIH_TAXFRO | OIH4 | CHAR | 2 | 0 | Excise duty tax key for 'from' location |
| OIHANTYP |  | OIH_HANTYP | OIH5 | CHAR | 2 | 0 | Excise Duty Handling Type |
| OITAXGRP |  | OIH_TAXGRP | OIH2 | CHAR | 2 | 0 | Excise Duty Group |
| OITAXTO |  | OIH_TAXTO | OIH4 | CHAR | 2 | 0 | Excise duty tax key for 'to' location |
| OICERTF1 |  | OIH_CERTF1 |  | CHAR | 15 | 0 | Excise tax external license number |
| OIOILCON |  | OIH_OILCON |  | DEC | 5 | 2 | Oil content in a material as a percentage |
| OIDATFM1 |  | OIH_DATFM1 |  | DATS | 8 | 0 | Excise Duty License Valid from Date |
| OIDATTO1 |  | OIH_DATTO1 |  | DATS | 8 | 0 | Valid to date for excise duty tax certificate |
| OIEDBAL |  | OIH_EDBAL |  | CHAR | 1 | 0 | Excise duty balancing is required (indicator) |
| OIPRICIE |  | OIH_PRICIE |  | CHAR | 1 | 0 | ED pricing: external (indicator) |
| OIINEX |  | OIH_INEX | OIH16 | CHAR | 2 | 0 | Code for internal or external excise duty rate determination |
| OIEDBALM |  | OIH_EDBALM |  | CHAR | 1 | 0 | Excise duty balancing method indicator |
| OITAXLOD |  | OIH_TAXLOD |  | CURR | 13 | 2 | Excise duty tax value for goods loading |
| OITAXISS |  | OIH_TAXISS |  | CURR | 13 | 2 | Excise duty value for goods issue |
| OITAXINV |  | OIH_TAXINV |  | CURR | 13 | 2 | Excise duty tax value for an invoice |
| OICONTNR |  | OIC_CONTNR |  | CHAR | 10 | 0 | Outline agreement: contract |
| OIC_KMPOS |  | OIC_KMPOS |  | NUMC | 6 | 0 | Reference contract line item number |
| OIC_TIME |  | OIC_LFTIM |  | TIMS | 6 | 0 | Time for time pricing |
| OIC_DATE |  | OIC_LFDAT |  | DATS | 8 | 0 | Date for time pricing |
| OIEXGNUM |  | OIA_EXGNUM |  | CHAR | 10 | 0 | Exchange agreement number |
| OIEXGTYP |  | OIA_EXGTYP | TOIA2 | CHAR | 4 | 0 | Exchange type |
| OIFEETOT |  | OIA_FEETOT |  | CURR | 13 | 2 | Fee total |
| OIFEEDT |  | OIA_FEEDT |  | DATS | 8 | 0 | Fee pricing condition date |
| OINETCYC |  | OIA_NETCYC | T008 | CHAR | 1 | 0 | Netting cycle (FI blocking indicator) |
| OIMATREF |  | OIA_MATREF |  | CHAR | 20 | 0 | Material group reference for exchange balance reporting |
| OIFINAL |  | OID_FINAL |  | CHAR | 1 | 0 | Final Delivery Indicator |
| OIC_WATIM |  | OIC_WATIM |  | TIMS | 6 | 0 | Actual goods issue time (for time pricing) |
| OIC_WADAT |  | OIC_WADAT |  | DATS | 8 | 0 | Goods issue date (for time pricing) |
| OIH_LICTP |  | OIH_LICTP |  | CHAR | 4 | 0 | License type |
| OIH_LICIN |  | OIH_LICIN |  | CHAR | 10 | 0 | Excise tax internal license number |
| OIH_LCFOL |  | OIH_LCFOL |  | CHAR | 10 | 0 | Follow-on license for quantity license |
| OIH_FOLQTY |  | OIH_FOLQTY |  | QUAN | 13 | 3 | Excise Tax Follow-On License Quantity |
| OITRKNR |  | OIH_TRKNR |  | CHAR | 10 | 0 | Tracking number |
| OITRKJR |  | OIH_TRKJR |  | NUMC | 4 | 0 | Tracking number year |
| OIEXTNR |  | OIH_EXTNR |  | CHAR | 18 | 0 | External tracking number |
| OIITMNR |  | OIH_ITMNR |  | NUMC | 5 | 0 | Tracking number item line |
| OIFTIND |  | OIH_FTIND |  | CHAR | 1 | 0 | Final transfer indicator |
| OIPRIOP |  | OIH_PRIOP |  | CHAR | 1 | 0 | Price options for gain calculation |
| OITRIND |  | OIH_TRIND |  | CHAR | 1 | 0 | Transfer sign for plant-to-plant transfers |
| OIGHNDL |  | OIH_GHNDL |  | CHAR | 1 | 0 | Gain handling |
| OIUMBAR |  | OIH_UMBAR | T149D | CHAR | 10 | 0 | Valuation type of issuing location for two-step transfer |
| OISBREL |  | OIA_SBREL |  | NUMC | 3 | 0 | Sub product/ base product relevence indicator |
| OIBASPROD |  | OIA_SBMAT |  | CHAR | 18 | 0 | Base product number |
| OIGNRULE |  | OIC_GNRULE |  | NUMC | 3 | 0 | Gross/net pricing rule |
| OITITLE |  | OIC_TITLE |  | CHAR | 1 | 0 | Location of title transfer for Incoterms purposes |
| OIA_IPMVAT |  | OIA_IPMVAT |  | CHAR | 1 | 0 | VAT on internally-posted material |
| OIA_FFTYP |  | OIA_FFTYP |  | CHAR | 1 | 0 | Fulfillment indicator for exchange assignments |
| OII_CONWK |  | OII_CONWK |  | CHAR | 4 | 0 | OIL-BDRP: Consignment stock receiving plant in delivery |
| OII_CONLG |  | OII_CONLG |  | CHAR | 4 | 0 | OIL-BDRP: Consignment stock receiving s/loc in delivery |
| OIEDBAL_GI |  | OIH_EDBAL_GI |  | CHAR | 1 | 0 | Excise Duty Balancing is Required for Mat. (STO) |
| OIEDBALM_GI |  | OIH_EDBALM_GI |  | CHAR | 1 | 0 | Excise Duty Balancing Method Indicator for Mat. (STO) |
| OICERTF1_GI |  | OIH_CERTF1_GI |  | CHAR | 15 | 0 | Excise Tax External License Number Used During GI (STO) |
| OIDATFM1_GI |  | OIH_DATFM1_GI |  | DATS | 8 | 0 | Excise Duty License Valid from Date for Mat. (STO) |
| OIDATTO1_GI |  | OIH_DATTO1_GI |  | DATS | 8 | 0 | Valid To Date for Excise Duty Tax Certificate for Mat. (STO) |
| OIH_LICTP_GI |  | OIH_LICTP_GI | OIH20 | CHAR | 4 | 0 | License Type to Material (STO) |
| OIH_LICIN_GI |  | OIH_LICIN_GI | OIHL | CHAR | 10 | 0 | Excise Tax Internal License Number to Mat. (STO) |
| OIH_LCFOL_GI |  | OIH_LCFOL_GI | OIHL | CHAR | 10 | 0 | Follow-On License for Quantity License to Mat. (STO) |
| OIH_FOLQTY_GI |  | OIH_FOLQTY_GI |  | QUAN | 13 | 3 | Excise Tax Follow-On License Quantity to Mat. (STO) |
| OIHANTYP_GI |  | OIH_HANTYP_GI |  | CHAR | 2 | 0 | Excise Duty Handling Type - Denotes Use of Material |
| OITAXGRP_GI |  | OIH_TAXGRP |  | CHAR | 2 | 0 | Excise Duty Group |
| OITAXISS_CC |  | OIH_TAXISS |  | CURR | 13 | 2 | Excise duty value for goods issue |
| OITAXINV_CC |  | OIH_TAXINV |  | CURR | 13 | 2 | Excise duty tax value for an invoice |
| OIO_SPROC |  | OIO_SPROC |  | CHAR | 4 | 0 | Supply Process |
| CONS_ORDER |  | WRF_CONS_ORDER |  | CHAR | 1 | 0 | Purchase Order for Consignment |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| ABELN | LIPS | MANDT | AUKO | MANDT |
| ABELN | LIPS | ABELN | AUKO | ABELN |
| ABELP | LIPS | ABELP | AUPO | ABELP |
| ABELP | LIPS | MANDT | AUPO | MANDT |
| ABELP | LIPS | ABELN | AUPO | ABELN |
| ABFOR | LIPS | MANDT | T691K | MANDT |
| ABFOR | LIPS | ABFOR | T691K | ABSFO |
| ABRLI | LIPS | ABRLI | VBLB | ABRLI |
| ABRLI | LIPS | ABART | VBLB | ABART |
| ABRLI | LIPS | MANDT | VBLB | MANDT |
| ABRLI | LIPS | VGBEL | VBLB | VBELN |
| ABRLI | LIPS | VGPOS | VBLB | POSNR |
| ABRVW | LIPS | MANDT | TVLV | MANDT |
| ABRVW | LIPS | ABRVW | TVLV | ABRVW |
| ABTNR | LIPS | MANDT | TSAB | MANDT |
| ABTNR | LIPS | ABTNR | TSAB | ABTNR |
| AKTNR | LIPS | MANDT | WAKH | MANDT |
| AKTNR | LIPS | AKTNR | WAKH | AKTNR |
| AUFNR | LIPS | MANDT | AUFK | MANDT |
| AUFNR | LIPS | AUFNR | AUFK | AUFNR |
| BEDAR_LF | LIPS | MANDT | T459K | MANDT |
| BEDAR_LF | LIPS | BEDAR_LF | T459K | BEDAR |
| BERID | LIPS | MANDT | MDLV | MANDT |
| BERID | LIPS | BERID | MDLV | BERID |
| BWART | LIPS | MANDT | T156 | MANDT |
| BWART | LIPS | BWART | T156 | BWART |
| BWLVS | LIPS | BWLVS | T333 | BWLVS |
| BWLVS | LIPS | MANDT | T333 | MANDT |
| BWLVS | LIPS | LGNUM | T333 | LGNUM |
| BWTAR | LIPS | MANDT | T149D | MANDT |
| BWTAR | LIPS | BWTAR | T149D | BWTAR |
| CHARG | LIPS | MANDT | MCHA | MANDT |
| CHARG | LIPS | MATNR | MCHA | MATNR |
| CHARG | LIPS | WERKS | MCHA | WERKS |
| CHARG | LIPS | CHARG | MCHA | CHARG |
| CLINT | LIPS | MANDT | KLAH | MANDT |
| CLINT | LIPS | CLINT | KLAH | CLINT |
| EMATN | LIPS | MANDT | MARA | MANDT |
| EMATN | LIPS | EMATN | MARA | MATNR |
| FAKSP | LIPS | MANDT | TVFS | MANDT |
| FAKSP | LIPS | FAKSP | TVFS | FAKSP |
| GEWEI | LIPS | GEWEI | T006 | MSEHI |
| GEWEI | LIPS | MANDT | T006 | MANDT |
| GSBER | LIPS | MANDT | TGSB | MANDT |
| GSBER | LIPS | GSBER | TGSB | GSBER |
| J_1BCFOP | LIPS | MANDT | J_1BAG | MANDT |
| J_1BCFOP | LIPS | J_1BCFOP | J_1BAG | CFOP |
| J_1BTAXLW1 | LIPS | MANDT | J_1BATL1 | MANDT |
| J_1BTAXLW1 | LIPS | J_1BTAXLW1 | J_1BATL1 | TAXLAW |
| J_1BTAXLW2 | LIPS | J_1BTAXLW2 | J_1BATL2 | TAXLAW |
| J_1BTAXLW2 | LIPS | MANDT | J_1BATL2 | MANDT |
| J_1BTAXLW3 | LIPS | MANDT | J_1BATL3 | MANDT |
| J_1BTAXLW3 | LIPS | J_1BTAXLW3 | J_1BATL3 | TAXLAW |
| J_1BTAXLW4 | LIPS | MANDT | J_1BATL4A | MANDT |
| J_1BTAXLW4 | LIPS | J_1BTAXLW4 | J_1BATL4A | TAXLAW |
| J_1BTAXLW5 | LIPS | J_1BTAXLW5 | J_1BATL5 | TAXLAW |
| J_1BTAXLW5 | LIPS | MANDT | J_1BATL5 | MANDT |
| J_1BTXSDC | LIPS | MANDT | J_1BTXSDC | MANDT |
| J_1BTXSDC | LIPS | J_1BTXSDC | J_1BTXSDC | TAXCODE |
| KCGEWEI | LIPS | MANDT | T006 | MANDT |
| KCGEWEI | LIPS | KCGEWEI | T006 | MSEHI |
| KCVOLEH | LIPS | MANDT | T006 | MANDT |
| KCVOLEH | LIPS | KCVOLEH | T006 | MSEHI |
| KMEIN | LIPS | MANDT | T006 | MANDT |
| KMEIN | LIPS | KMEIN | T006 | MSEHI |
| KNTTP | LIPS | MANDT | T163K | MANDT |
| KNTTP | LIPS | KNTTP | T163K | KNTTP |
| KOKRS | LIPS | MANDT | TKA01 | MANDT |
| KOKRS | LIPS | KOKRS | TKA01 | KOKRS |
| KOSTL | LIPS | MANDT | CSKS | MANDT |
| KOSTL | LIPS | KOKRS | CSKS | KOKRS |
| KOSTL | LIPS | KOSTL | CSKS | KOSTL |
| KOSTL | LIPS | AEDAT | CSKS | DATBI |
| KVGR1 | LIPS | MANDT | TVV1 | MANDT |
| KVGR1 | LIPS | KVGR1 | TVV1 | KVGR1 |
| KVGR2 | LIPS | MANDT | TVV2 | MANDT |
| KVGR2 | LIPS | KVGR2 | TVV2 | KVGR2 |
| KVGR3 | LIPS | MANDT | TVV3 | MANDT |
| KVGR3 | LIPS | KVGR3 | TVV3 | KVGR3 |
| KVGR4 | LIPS | MANDT | TVV4 | MANDT |
| KVGR4 | LIPS | KVGR4 | TVV4 | KVGR4 |
| KVGR5 | LIPS | MANDT | TVV5 | MANDT |
| KVGR5 | LIPS | KVGR5 | TVV5 | KVGR5 |
| LADGR | LIPS | MANDT | TLGR | MANDT |
| LADGR | LIPS | LADGR | TLGR | LADGR |
| LGBZO | LIPS | MANDT | T30C | MANDT |
| LGBZO | LIPS | LGNUM | T30C | LGNUM |
| LGBZO | LIPS | LGBZO | T30C | LGBZO |
| LGNUM | LIPS | MANDT | T300 | MANDT |
| LGNUM | LIPS | LGNUM | T300 | LGNUM |
| LGORT | LIPS | LGORT | T001L | LGORT |
| LGORT | LIPS | MANDT | T001L | MANDT |
| LGORT | LIPS | WERKS | T001L | WERKS |
| LGPLA | LIPS | MANDT | LAGP | MANDT |
| LGPLA | LIPS | LGNUM | LAGP | LGNUM |
| LGPLA | LIPS | LGTYP | LAGP | LGTYP |
| LGPLA | LIPS | LGPLA | LAGP | LGPLA |
| LGTYP | LIPS | LGTYP | T301 | LGTYP |
| LGTYP | LIPS | MANDT | T301 | MANDT |
| LGTYP | LIPS | LGNUM | T301 | LGNUM |
| MAGRV | LIPS | MANDT | TVEGR | MANDT |
| MAGRV | LIPS | MAGRV | TVEGR | MAGRV |
| MANDT | LIPS | MANDT | T000 | MANDT |
| MATKL | LIPS | MANDT | T023 | MANDT |
| MATKL | LIPS | MATKL | T023 | MATKL |
| MATNR | LIPS | MANDT | MARA | MANDT |
| MATNR | LIPS | MATNR | MARA | MATNR |
| MATWA | LIPS | MANDT | MARA | MANDT |
| MATWA | LIPS | MATWA | MARA | MATNR |
| MEINS | LIPS | MANDT | T006 | MANDT |
| MEINS | LIPS | MEINS | T006 | MSEHI |
| MFRGR | LIPS | MANDT | TMFG | MANDT |
| MFRGR | LIPS | MFRGR | TMFG | MFRGR |
| MTART | LIPS | MANDT | T134 | MANDT |
| MTART | LIPS | MTART | T134 | MTART |
| MTVFP | LIPS | MTVFP | TMVF | MTVFP |
| MTVFP | LIPS | MANDT | TMVF | MANDT |
| MVGR1 | LIPS | MANDT | TVM1 | MANDT |
| MVGR1 | LIPS | MVGR1 | TVM1 | MVGR1 |
| MVGR2 | LIPS | MANDT | TVM2 | MANDT |
| MVGR2 | LIPS | MVGR2 | TVM2 | MVGR2 |
| MVGR3 | LIPS | MANDT | TVM3 | MANDT |
| MVGR3 | LIPS | MVGR3 | TVM3 | MVGR3 |
| MVGR4 | LIPS | MANDT | TVM4 | MANDT |
| MVGR4 | LIPS | MVGR4 | TVM4 | MVGR4 |
| MVGR5 | LIPS | MANDT | TVM5 | MANDT |
| MVGR5 | LIPS | MVGR5 | TVM5 | MVGR5 |
| OIC_DCITYC | SYST | MANDT | T005G | MANDT |
| OIC_DCITYC | LIPS | OIC_DLAND1 | T005G | LAND1 |
| OIC_DCITYC | LIPS | OIC_DREGIO | T005G | REGIO |
| OIC_DCITYC | LIPS | OIC_DCITYC | T005G | CITYC |
| OIC_DCOUNC | LIPS | OIC_DREGIO | T005E | REGIO |
| OIC_DCOUNC | LIPS | OIC_DCOUNC | T005E | COUNC |
| OIC_DCOUNC | SYST | MANDT | T005E | MANDT |
| OIC_DCOUNC | LIPS | OIC_DLAND1 | T005E | LAND1 |
| OIC_DLAND1 | SYST | MANDT | T005 | MANDT |
| OIC_DLAND1 | LIPS | OIC_DLAND1 | T005 | LAND1 |
| OIC_DREGIO | LIPS | OIC_DREGIO | T005S | BLAND |
| OIC_DREGIO | SYST | MANDT | T005S | MANDT |
| OIC_DREGIO | LIPS | OIC_DLAND1 | T005S | LAND1 |
| OIC_LIFNR | LIPS | OIC_LIFNR | LFA1 | LIFNR |
| OIC_LIFNR | SYST | MANDT | LFA1 | MANDT |
| OIC_MOT | LIPS | OIC_MOT | TVTR | VKTRA |
| OIC_MOT | SYST | MANDT | TVTR | MANDT |
| OIC_OCITYC | SYST | MANDT | T005G | MANDT |
| OIC_OCITYC | LIPS | OIC_OLAND1 | T005G | LAND1 |
| OIC_OCITYC | LIPS | OIC_OREGIO | T005G | REGIO |
| OIC_OCITYC | LIPS | OIC_OCITYC | T005G | CITYC |
| OIC_OCOUNC | LIPS | OIC_OCOUNC | T005E | COUNC |
| OIC_OCOUNC | SYST | MANDT | T005E | MANDT |
| OIC_OCOUNC | LIPS | OIC_OLAND1 | T005E | LAND1 |
| OIC_OCOUNC | LIPS | OIC_OREGIO | T005E | REGIO |
| OIC_OLAND1 | SYST | MANDT | T005 | MANDT |
| OIC_OLAND1 | LIPS | OIC_OLAND1 | T005 | LAND1 |
| OIC_OREGIO | SYST | MANDT | T005S | MANDT |
| OIC_OREGIO | LIPS | OIC_OLAND1 | T005S | LAND1 |
| OIC_OREGIO | LIPS | OIC_OREGIO | T005S | BLAND |
| OIEXGTYP | SYST | MANDT | TOIA2 | MANDT |
| OIEXGTYP | LIPS | OIEXGTYP | TOIA2 | EXGTYP |
| OIHANTYP | T000 | MANDT | OIH5 | MANDT |
| OIHANTYP | LIPS | OIHANTYP | OIH5 | HANTYP |
| OIH_LCFOL_GI | LIPS | OIH_LICTP_GI | OIHL | LICTP |
| OIH_LCFOL_GI | SYST | MANDT | OIHL | MANDT |
| OIH_LCFOL_GI | LIPS | OIH_LCFOL_GI | OIHL | LICIN |
| OIH_LICIN_GI | SYST | MANDT | OIHL | MANDT |
| OIH_LICIN_GI | LIPS | OIH_LICIN_GI | OIHL | LICIN |
| OIH_LICIN_GI | * |  | OIHL | LICTP |
| OIH_LICTP_GI | SYST | MANDT | OIH20 | MANDT |
| OIH_LICTP_GI | LIPS | OIH_LICTP_GI | OIH20 | LICTP |
| OIINEX | T000 | MANDT | OIH16 | MANDT |
| OIINEX | LIPS | OIINEX | OIH16 | INEX |
| OINETCYC | LIPS | OINETCYC | T008 | ZAHLS |
| OINETCYC | SYST | MANDT | T008 | MANDT |
| OITAXFROM | T000 | MANDT | OIH4 | MANDT |
| OITAXFROM | LIPS | OITAXFROM | OIH4 | TAXKEY |
| OITAXGRP | T000 | MANDT | OIH2 | MANDT |
| OITAXGRP | LIPS | OITAXGRP | OIH2 | TAXGRP |
| OITAXTO | LIPS | OITAXTO | OIH4 | TAXKEY |
| OITAXTO | T000 | MANDT | OIH4 | MANDT |
| OIUMBAR | SY | MANDT | T149D | MANDT |
| OIUMBAR | LIPS | OIUMBAR | T149D | BWTAR |
| POSNR | LIPS | VBELN | VBUP | VBELN |
| POSNR | LIPS | POSNR | VBUP | POSNR |
| POSNR | LIPS | MANDT | VBUP | MANDT |
| POSNV | LIPS | MANDT | VBUP | MANDT |
| POSNV | LIPS | VBELV | VBUP | VBELN |
| POSNV | LIPS | POSNV | VBUP | POSNR |
| PRBME | LIPS | MANDT | T006 | MANDT |
| PRBME | LIPS | PRBME | T006 | MSEHI |
| PRODH | LIPS | PRODH | T179 | PRODH |
| PRODH | LIPS | MANDT | T179 | MANDT |
| PROFL | LIPS | MANDT | TDG41 | MANDT |
| PROFL | LIPS | PROFL | TDG41 | PROFL |
| PSTYV | LIPS | MANDT | TVPT | MANDT |
| PSTYV | LIPS | PSTYV | TVPT | PSTYV |
| QPLOS | LIPS | MANDT | QALS | MANDANT |
| QPLOS | LIPS | QPLOS | QALS | PRUEFLOS |
| RULES | LIPS | MANDT | T434R | MANDT |
| RULES | LIPS | RULES | T434R | RULES |
| SERAIL | LIPS | MANDT | T377P | MANDT |
| SERAIL | LIPS | SERAIL | T377P | SERAIL |
| SERNR | LIPS | MANDT | SNUM | MANDT |
| SERNR | LIPS | SERNR | SNUM | SERNR |
| SOBKZ | LIPS | MANDT | T148 | MANDT |
| SOBKZ | LIPS | SOBKZ | T148 | SOBKZ |
| SPART | LIPS | MANDT | TSPA | MANDT |
| SPART | LIPS | SPART | TSPA | SPART |
| TRAGR | LIPS | MANDT | TTGR | MANDT |
| TRAGR | LIPS | TRAGR | TTGR | TRAGR |
| UECHA | LIPS | MANDT | LIPS | MANDT |
| UECHA | LIPS | VBELN | LIPS | VBELN |
| UECHA | LIPS | UECHA | LIPS | POSNR |
| UEPOS | LIPS | MANDT | VBUP | MANDT |
| UEPOS | LIPS | VBELN | VBUP | VBELN |
| UEPOS | LIPS | UEPOS | VBUP | POSNR |
| VBELN | LIPS | MANDT | VBUK | MANDT |
| VBELN | LIPS | VBELN | VBUK | VBELN |
| VBELV | LIPS | VBELV | VBUK | VBELN |
| VBELV | LIPS | MANDT | VBUK | MANDT |
| VGBEL | LIPS | MANDT | VBUK | MANDT |
| VGBEL | LIPS | VGBEL | VBUK | VBELN |
| VGPOS | LIPS | VGPOS | VBUP | POSNR |
| VGPOS | LIPS | MANDT | VBUP | MANDT |
| VGPOS | LIPS | VGBEL | VBUP | VBELN |
| VGSYS | LIPS | VGSYS | TBDLS | LOGSYS |
| VKBUR | LIPS | MANDT | TVBUR | MANDT |
| VKBUR | LIPS | VKBUR | TVBUR | VKBUR |
| VKGRP | LIPS | VKGRP | TVKGR | VKGRP |
| VKGRP | LIPS | MANDT | TVKGR | MANDT |
| VOLEH | LIPS | MANDT | T006 | MANDT |
| VOLEH | LIPS | VOLEH | T006 | MSEHI |
| VPMAT | LIPS | VPMAT | MARA | MATNR |
| VPMAT | LIPS | MANDT | MARA | MANDT |
| VPWRK | LIPS | MANDT | T001W | MANDT |
| VPWRK | LIPS | VPWRK | T001W | WERKS |
| VRKME | LIPS | MANDT | T006 | MANDT |
| VRKME | LIPS | VRKME | T006 | MSEHI |
| VTWEG | LIPS | MANDT | TVTW | MANDT |
| VTWEG | LIPS | VTWEG | TVTW | VTWEG |
| WERKS | LIPS | MANDT | T001W | MANDT |
| WERKS | LIPS | WERKS | T001W | WERKS |
| WKTNR | LIPS | MANDT | VBUK | MANDT |
| WKTNR | LIPS | WKTNR | VBUK | VBELN |
| WKTPS | LIPS | MANDT | VBUP | MANDT |
| WKTPS | LIPS | WKTNR | VBUP | VBELN |
| WKTPS | LIPS | WKTPS | VBUP | POSNR |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/lips.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
