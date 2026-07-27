---
table_name: AFPO
module: PP
short_description: "Order item"
source_url: https://leanx.eu/en/sap/table/afpo.html
scraped_date: 2026-07-27
field_count: 95
key_field_count: 3
fk_relationship_count: 59
---

# AFPO — Order item

## Overview
AFPO (Order item) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link AFPO to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| AUFNR | Y | AUFNR | AUFK | CHAR | 12 | 0 | Order Number |
| POSNR | Y | CO_POSNR |  | NUMC | 4 | 0 | Order Item Number |
| PSOBS |  | SOBES |  | CHAR | 1 | 0 | Special procurement type |
| QUNUM |  | QUNUM |  | CHAR | 10 | 0 | Number of Quota Arrangement |
| QUPOS |  | QUPOS |  | NUMC | 3 | 0 | Quota Arrangement Item |
| PROJN |  | PS_PSP_ELE | PRPS | NUMC | 8 | 0 | Work breakdown structure element (WBS element) |
| PLNUM |  | PLNUM |  | CHAR | 10 | 0 | Planned order number |
| STRMP |  | CO_STRMP |  | DATS | 8 | 0 | Start date of the planned order |
| ETRMP |  | CO_ETRMP |  | DATS | 8 | 0 | Opening date of the planned order |
| KDAUF |  | CO_KDAUF | VBUK | CHAR | 10 | 0 | Sales order number |
| KDPOS |  | CO_KDPOS | VBUP | NUMC | 6 | 0 | Sales order item |
| KDEIN |  | KDEIN |  | NUMC | 4 | 0 | Delivery Schedule for Sales Order |
| BESKZ |  | BESKZ |  | CHAR | 1 | 0 | Procurement Type |
| PSAMG |  | CO_PSAMG |  | QUAN | 13 | 3 | Scrap quantity in item |
| PSMNG |  | CO_PSMNG |  | QUAN | 13 | 3 | Order item quantity |
| WEMNG |  | CO_WEMNG |  | QUAN | 13 | 3 | Quantity of goods received for the order item |
| IAMNG |  | CO_IAMNG |  | QUAN | 13 | 3 | Expected surplus/deficit for goods receipt |
| AMEIN |  | CO_AUFME | T006 | UNIT | 3 | 0 | Unit of measure for in-house production |
| MEINS |  | LAGME | T006 | UNIT | 3 | 0 | Base Unit of Measure |
| MATNR |  | CO_MATNR | MARA | CHAR | 18 | 0 | Material Number for Order |
| PAMNG |  | AVMNG |  | QUAN | 13 | 3 | Fixed quantity of scrap from production |
| PGMNG |  | GSMNG |  | QUAN | 13 | 3 | Total planned order quantity |
| KNTTP |  | KNTTP | T163K | CHAR | 1 | 0 | Account Assignment Category |
| TPAUF |  | TPAUF |  | CHAR | 1 | 0 | Indicator: Partial conversion |
| LTRMI |  | CO_LTRMI |  | DATS | 8 | 0 | Actual delivery/finish date |
| LTRMP |  | CO_LTRMP |  | DATS | 8 | 0 | Delivery date from planned order |
| KALNR |  | CK_KALNR | CKHS | NUMC | 12 | 0 | Cost Estimate Number for Cost Est. w/o Qty Structure |
| UEBTO |  | UEBTO |  | DEC | 3 | 1 | Overdelivery Tolerance Limit |
| UEBTK |  | UEBTK |  | CHAR | 1 | 0 | Indicator: Unlimited Overdelivery Allowed |
| UNTTO |  | UNTTO |  | DEC | 3 | 1 | Underdelivery Tolerance Limit |
| INSMK |  | INSMK |  | CHAR | 1 | 0 | Stock Type |
| WEPOS |  | WEPOS |  | CHAR | 1 | 0 | Goods Receipt Indicator |
| BWTAR |  | BWTAR_D | T149D | CHAR | 10 | 0 | Valuation Type |
| BWTTY |  | BWTTY_D | T149C | CHAR | 1 | 0 | Valuation Category |
| PWERK |  | CO_PWERK | T001W | CHAR | 4 | 0 | Planning plant for the order |
| LGORT |  | LGORT_D | T001L | CHAR | 4 | 0 | Storage Location |
| UMREZ |  | UMREZ |  | DEC | 5 | 0 | Numerator for Conversion to Base Units of Measure |
| UMREN |  | UMREN |  | DEC | 5 | 0 | Denominator for conversion to base units of measure |
| WEBAZ |  | PLWEZ |  | DEC | 3 | 0 | Goods receipt processing time in days |
| ELIKZ |  | ELIKZ |  | CHAR | 1 | 0 | "Delivery Completed" Indicator |
| SAFNR |  | SA_AUFNR |  | CHAR | 12 | 0 | Run schedule header number |
| VERID |  | VERID |  | CHAR | 4 | 0 | Production Version |
| SERNR |  | SERNR | SNUM | CHAR | 8 | 0 | BOM explosion number |
| TECHS |  | TECHS |  | CHAR | 12 | 0 | Parameter Variant/Standard Variant |
| DWERK |  | WERKS_D | T001W | CHAR | 4 | 0 | Plant |
| DAUTY |  | AUFTYP |  | NUMC | 2 | 0 | Order category |
| DAUAT |  | AUFART | T003O | CHAR | 4 | 0 | Order Type |
| DGLTP |  | CO_GLTRP |  | DATS | 8 | 0 | Basic finish date |
| DGLTS |  | CO_GLTRS |  | DATS | 8 | 0 | Scheduled finish |
| DFREI |  | CO_FREI |  | CHAR | 1 | 0 | Indicator: Order released/partially released (for MRP) |
| DNREL |  | CO_DNREL |  | CHAR | 1 | 0 | Indicator: Order item not relevant for MRP |
| VERTO |  | SA_VERTL | T437V | CHAR | 4 | 0 | MRP Distribution Key |
| SOBKZ |  | SOBKZ | T148 | CHAR | 1 | 0 | Special Stock Indicator |
| KZVBR |  | KZVBR |  | CHAR | 1 | 0 | Consumption Posting |
| WEWRT |  | WEWRT |  | CURR | 13 | 2 | Value of goods received in local currency |
| WEUNB |  | WEUNB |  | CHAR | 1 | 0 | Goods Receipt, Non-Valuated |
| ABLAD |  | ABLAD |  | CHAR | 25 | 0 | Unloading Point |
| WEMPF |  | WEMPF |  | CHAR | 12 | 0 | Goods Recipient/Ship-To Party |
| CHARG |  | CHARG_D | MCHA | CHAR | 10 | 0 | Batch Number |
| GSBER |  | GSBER | TGSB | CHAR | 4 | 0 | Business Area |
| WEAED |  | CO_WEAE |  | CHAR | 1 | 0 | Indicator: Goods receipt indicator can be changed |
| CUOBJ |  | CUOBJ |  | NUMC | 18 | 0 | Configuration (internal object number) |
| KBNKZ |  | KBNKZ |  | CHAR | 1 | 0 | Kanban Indicator |
| ARSNR |  | ARSNR |  | NUMC | 10 | 0 | Settlement reservation number |
| ARSPS |  | ARSPS |  | NUMC | 4 | 0 | Item number of the settlement reservation |
| KRSNR |  | RSNUM |  | NUMC | 10 | 0 | Number of Reservation/Dependent Requirement |
| KRSPS |  | RSPOS |  | NUMC | 4 | 0 | Item Number of Reservation/Dependent Requirement |
| KCKEY |  | CCKEY |  | CHAR | 23 | 0 | Cost collector key |
| RTP01 |  | RTP01 |  | CHAR | 1 | 0 | Cost collector for repetitive manufacturing |
| RTP02 |  | RTP02 |  | CHAR | 1 | 0 | Cost collector for KANBAN |
| RTP03 |  | RTP03 |  | CHAR | 1 | 0 | Cost collector for valuated sales order stock |
| RTP04 |  | RTP04 |  | CHAR | 1 | 0 | Cost collector for external PPC |
| KSVON |  | KSVON |  | DATS | 8 | 0 | Cost collector valid from |
| KSBIS |  | KSBIS |  | DATS | 8 | 0 | Cost collector valid to |
| OBJNP |  | J_OBJNR | ONR00 | CHAR | 22 | 0 | Object number |
| NDISR |  | CO_NDISR |  | CHAR | 1 | 0 | Ind.: Material in order item is not relevant for MRP |
| VFMNG |  | CO_VFMNG |  | QUAN | 13 | 3 | Committed quantity for order acc. to ATP check components |
| GSBTR |  | CO_GSBTR |  | DATS | 8 | 0 | Overall commitment date |
| KZAVC |  | KZAVC |  | CHAR | 1 | 0 | Indicator for type of availability check |
| KZBWS |  | KZBWS |  | CHAR | 1 | 0 | Valuation of Special Stock |
| XLOEK |  | AUFLOEKZ |  | CHAR | 1 | 0 | Deletion flag |
| SERNP |  | SERAIL | T377P | CHAR | 4 | 0 | Serial Number Profile |
| ANZSN |  | ANZSN |  | INT4 | 10 | 0 | Number of serial numbers |
| OBJTYPE |  | OCM_OBJ_TYPE |  | CHAR | 1 | 0 | Change indicator |
| CH_PROC |  | OCM_CH_PROC |  | CHAR | 1 | 0 | Process that has lead to the change of an object |
| FXPRU |  | CK_FIXPRKU |  | CHAR | 1 | 0 | Fixed-Price Co-Product |
| CUOBJ_ROOT |  | CUOBJ |  | NUMC | 18 | 0 | Configuration (internal object number) |
| BERID |  | BERID |  | CHAR | 10 | 0 | MRP Area |
| TECHS_COPY |  | TECHS |  | CHAR | 12 | 0 | Parameter Variant/Standard Variant |
| KUNNR2 |  | KUNNR |  | CHAR | 10 | 0 | Customer Number |
| MILL_OC_AUFNR_U |  | MILL_OC_AUFNR_U |  | CHAR | 12 | 0 | Number of original order |
| MILL_OC_RUMNG |  | MILL_OC_RUMNG |  | QUAN | 13 | 3 | Confirmed Quantity for Item |
| MILL_OC_SORT |  | MILL_OC_SORT |  | NUMC | 8 | 0 | Item Sequence |
| OIHANTYPI |  | OIH_HANTYP | OIH5 | CHAR | 2 | 0 | Excise Duty Handling Type |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| AMEIN | AFPO | MANDT | T006 | MANDT |
| AMEIN | AFPO | AMEIN | T006 | MSEHI |
| AUFNR | AFPO | MANDT | AUFK | MANDT |
| AUFNR | AFPO | AUFNR | AUFK | AUFNR |
| BWTAR | AFPO | MANDT | T149D | MANDT |
| BWTAR | AFPO | BWTAR | T149D | BWTAR |
| BWTTY | AFPO | MANDT | T149C | MANDT |
| BWTTY | AFPO | BWTTY | T149C | BWTTY |
| CHARG | AFPO | CHARG | MCHA | CHARG |
| CHARG | AFPO | MANDT | MCHA | MANDT |
| CHARG | AFPO | MATNR | MCHA | MATNR |
| CHARG | AFPO | DWERK | MCHA | WERKS |
| DAUAT | AFPO | MANDT | T003O | CLIENT |
| DAUAT | AFPO | DAUAT | T003O | AUART |
| DWERK | AFPO | MANDT | T001W | MANDT |
| DWERK | AFPO | DWERK | T001W | WERKS |
| GSBER | AFPO | MANDT | TGSB | MANDT |
| GSBER | AFPO | GSBER | TGSB | GSBER |
| KALNR | CKHS | KALKA | CKHS | KALKA |
| KALNR | CKHS | KADKY | CKHS | KADKY |
| KALNR | AFPO | MANDT | CKHS | MANDT |
| KALNR | CKHS | TVERS | CKHS | TVERS |
| KALNR | CKHS | LEDNR | CKHS | LEDNR |
| KALNR | CKHS | BWVAR | CKHS | BWVAR |
| KALNR | CKHS | BZOBJ | CKHS | BZOBJ |
| KALNR | CKHS | KKZMA | CKHS | KKZMA |
| KALNR | AFPO | KALNR | CKHS | KALNR |
| KDAUF | AFPO | MANDT | VBUK | MANDT |
| KDAUF | AFPO | KDAUF | VBUK | VBELN |
| KDPOS | AFPO | MANDT | VBUP | MANDT |
| KDPOS | AFPO | KDAUF | VBUP | VBELN |
| KDPOS | AFPO | KDPOS | VBUP | POSNR |
| KNTTP | AFPO | MANDT | T163K | MANDT |
| KNTTP | AFPO | KNTTP | T163K | KNTTP |
| LGORT | AFPO | PWERK | T001L | WERKS |
| LGORT | AFPO | LGORT | T001L | LGORT |
| LGORT | AFPO | MANDT | T001L | MANDT |
| MANDT | AFPO | MANDT | T000 | MANDT |
| MATNR | AFPO | MANDT | MARA | MANDT |
| MATNR | AFPO | MATNR | MARA | MATNR |
| MEINS | AFPO | MEINS | T006 | MSEHI |
| MEINS | AFPO | MANDT | T006 | MANDT |
| OBJNP | AFPO | MANDT | ONR00 | MANDT |
| OBJNP | AFPO | OBJNP | ONR00 | OBJNR |
| OIHANTYPI | AFPO | MANDT | OIH5 | MANDT |
| OIHANTYPI | AFPO | OIHANTYPI | OIH5 | HANTYP |
| PROJN | AFPO | PROJN | PRPS | PSPNR |
| PROJN | AFPO | MANDT | PRPS | MANDT |
| PWERK | AFPO | PWERK | T001W | WERKS |
| PWERK | AFPO | MANDT | T001W | MANDT |
| SERNP | AFPO | SERNP | T377P | SERAIL |
| SERNP | AFPO | MANDT | T377P | MANDT |
| SERNR | SYST | MANDT | SNUM | MANDT |
| SERNR | AFPO | SERNR | SNUM | SERNR |
| SOBKZ | AFPO | MANDT | T148 | MANDT |
| SOBKZ | AFPO | SOBKZ | T148 | SOBKZ |
| VERTO | AFPO | MANDT | T437V | MANDT |
| VERTO | AFPO | DWERK | T437V | WERKS |
| VERTO | AFPO | VERTO | T437V | VERTL |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/afpo.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
