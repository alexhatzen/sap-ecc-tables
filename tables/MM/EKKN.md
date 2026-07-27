---
table_name: EKKN
module: MM
short_description: "Account Assignment in Purchasing Document"
source_url: https://leanx.eu/en/sap/table/ekkn.html
scraped_date: 2026-07-27
field_count: 68
key_field_count: 4
fk_relationship_count: 64
---

# EKKN — Account Assignment in Purchasing Document

## Overview
EKKN (Account Assignment in Purchasing Document) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link EKKN to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| EBELN | Y | EBELN | EKKO | CHAR | 10 | 0 | Purchasing Document Number |
| EBELP | Y | EBELP | EKPO | NUMC | 5 | 0 | Item Number of Purchasing Document |
| ZEKKN | Y | DZEKKN |  | NUMC | 2 | 0 | Sequential Number of Account Assignment |
| LOEKZ |  | KLOEK |  | CHAR | 1 | 0 | Deletion Indicator: Purchasing Document Account Assignment |
| AEDAT |  | ERDAT |  | DATS | 8 | 0 | Date on Which Record Was Created |
| KFLAG |  | EFLAG |  | CHAR | 1 | 0 | Change flag: Purchasing (currently not used) |
| MENGE |  | MENGE_D |  | QUAN | 13 | 3 | Quantity |
| VPROZ |  | VPROZ |  | DEC | 3 | 1 | Distribution Percentage in Case of Multiple Account Assgt |
| NETWR |  | BWERT |  | CURR | 13 | 2 | Net Order Value in PO Currency |
| SAKTO |  | SAKNR | SKA1 | CHAR | 10 | 0 | G/L Account Number |
| GSBER |  | GSBER | TGSB | CHAR | 4 | 0 | Business Area |
| KOSTL |  | KOSTL | CSKS | CHAR | 10 | 0 | Cost Center |
| PROJN |  | PROJN |  | CHAR | 16 | 0 | Old: Project number : No longer used --> PS_POSNR |
| VBELN |  | VBELN_CO | VBUK | CHAR | 10 | 0 | Sales and Distribution Document Number |
| VBELP |  | POSNR_CO | VBUP | NUMC | 6 | 0 | Sales Document Item |
| VETEN |  | ETENR | VBEP | NUMC | 4 | 0 | Delivery Schedule Line Number |
| KZBRB |  | KZBRB |  | CHAR | 1 | 0 | Gross requirements indicator |
| ANLN1 |  | ANLN1 | ANLH | CHAR | 12 | 0 | Main Asset Number |
| ANLN2 |  | ANLN2 | ANLA | CHAR | 4 | 0 | Asset Subnumber |
| AUFNR |  | AUFNR | AUFK | CHAR | 12 | 0 | Order Number |
| WEMPF |  | WEMPF |  | CHAR | 12 | 0 | Goods Recipient/Ship-To Party |
| ABLAD |  | ABLAD |  | CHAR | 25 | 0 | Unloading Point |
| KOKRS |  | KOKRS | TKA01 | CHAR | 4 | 0 | Controlling Area |
| XBKST |  | XBKST |  | CHAR | 1 | 0 | Posting to cost center? |
| XBAUF |  | XBAUF |  | CHAR | 1 | 0 | Post To Order |
| XBPRO |  | XBPRO |  | CHAR | 1 | 0 | Post to project |
| EREKZ |  | EREKZ |  | CHAR | 1 | 0 | Final Invoice Indicator |
| KSTRG |  | KSTRG |  | CHAR | 12 | 0 | Cost Object |
| PAOBJNR |  | RKEOBJNR |  | NUMC | 10 | 0 | Profitability Segment Number (CO-PA) |
| PRCTR |  | PRCTR |  | CHAR | 10 | 0 | Profit Center |
| PS_PSP_PNR |  | PS_PSP_PNR | PRPS | NUMC | 8 | 0 | Work Breakdown Structure Element (WBS Element) |
| NPLNR |  | NPLNR | AUFK | CHAR | 12 | 0 | Network Number for Account Assignment |
| AUFPL |  | CO_AUFPL |  | NUMC | 10 | 0 | Routing number of operations in the order |
| IMKEY |  | IMKEY |  | CHAR | 8 | 0 | Internal Key for Real Estate Object |
| APLZL |  | CIM_COUNT |  | NUMC | 8 | 0 | Internal counter |
| VPTNR |  | JV_PART | KNA1 | CHAR | 10 | 0 | Partner account number |
| FIPOS |  | FIPOS | FMFPO | CHAR | 14 | 0 | Commitment Item |
| RECID |  | JV_RECIND |  | CHAR | 2 | 0 | Recovery Indicator |
| FISTL |  | FISTL |  | CHAR | 16 | 0 | Funds Center |
| GEBER |  | BP_GEBER |  | CHAR | 10 | 0 | Fund |
| FKBER |  | FKBER |  | CHAR | 16 | 0 | Functional Area |
| DABRZ |  | DABRBEZ |  | DATS | 8 | 0 | Reference Date for Settlement |
| AUFPL_ORD |  | CO_AUFPL |  | NUMC | 10 | 0 | Routing number of operations in the order |
| APLZL_ORD |  | CO_APLZL |  | NUMC | 8 | 0 | General counter for order |
| MWSKZ |  | MWSKZ |  | CHAR | 2 | 0 | Tax on sales/purchases code |
| TXJCD |  | TXJCD |  | CHAR | 15 | 0 | Tax Jurisdiction |
| NAVNW |  | NAVNW |  | CURR | 13 | 2 | Non-deductible input tax |
| KBLNR |  | KBLNR |  | CHAR | 10 | 0 | Document Number for Earmarked Funds |
| KBLPOS |  | KBLPOS |  | NUMC | 3 | 0 | Earmarked Funds: Document Item |
| LSTAR |  | LSTAR | CSLA | CHAR | 6 | 0 | Activity Type |
| PRZNR |  | CO_PRZNR | CBPR | CHAR | 12 | 0 | Business Process |
| GRANT_NBR |  | GM_GRANT_NBR |  | CHAR | 20 | 0 | Grant |
| BUDGET_PD |  | FM_BUDGET_PERIOD |  | CHAR | 10 | 0 | FM: Budget Period |
| FM_SPLIT_BATCH |  | FMSP_SPLIT_BATCH |  | NUMC | 3 | 0 | Batch to group results from an PSM assignment distribution |
| FM_SPLIT_BEGRU |  | FMSP_SPLIT_AUTG |  | CHAR | 4 | 0 | Authorization group for PSM account assignment distribution |
| AA_FINAL_IND |  | AA_FINAL_IND |  | CHAR | 1 | 0 | Final Account Assignment Indicator |
| AA_FINAL_REASON |  | AA_FINAL_REASON | T163RC | CHAR | 2 | 0 | Final Account Assignment Reason Code |
| AA_FINAL_QTY |  | AA_FINAL_QTY |  | QUAN | 13 | 3 | Final Account Assignment Quantity |
| AA_FINAL_QTY_F |  | AA_FINAL_QTY_F |  | FLTP | 16 | 16 | Final Account Assignment Quantity (Floating Point Number) |
| MENGE_F |  | MENGE_F |  | FLTP | 16 | 16 | Quantity (Floating Point Number - Internal Field) |
| EGRUP |  | JV_EGROUP |  | CHAR | 3 | 0 | Equity group |
| VNAME |  | JV_NAME |  | CHAR | 6 | 0 | Joint Venture |
| TCOBJNR |  | J_OBJNR |  | CHAR | 22 | 0 | Object number |
| DATEOFSERVICE |  | VVBEACTDATE |  | DATS | 8 | 0 | Date of Service |
| NOTAXCORR |  | VVREITNOTAXCORR |  | CHAR | 1 | 0 | Do Not Consider Item in Input Tax Correction |
| DIFFOPTRATE |  | POPTSATZ |  | DEC | 9 | 6 | Real estate option rate |
| HASDIFFOPTRATE |  | VVREITUSEDIFFOPTRATE |  | CHAR | 1 | 0 | Use Different Option Rate |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| AA_FINAL_REASON | SYST | MANDT | T163RC | MANDT |
| AA_FINAL_REASON | EKKN | AA_FINAL_REASON | T163RC | AA_FINAL_REASON |
| ANLN1 | EKKN | ANLN1 | ANLH | ANLN1 |
| ANLN1 | EKKN | MANDT | ANLH | MANDT |
| ANLN1 | T001 | BUKRS | ANLH | BUKRS |
| ANLN2 | EKKN | MANDT | ANLA | MANDT |
| ANLN2 | T001 | BUKRS | ANLA | BUKRS |
| ANLN2 | EKKN | ANLN1 | ANLA | ANLN1 |
| ANLN2 | EKKN | ANLN2 | ANLA | ANLN2 |
| AUFNR | EKKN | MANDT | AUFK | MANDT |
| AUFNR | EKKN | AUFNR | AUFK | AUFNR |
| EBELN | EKKN | MANDT | EKKO | MANDT |
| EBELN | EKKN | EBELN | EKKO | EBELN |
| EBELP | EKKN | EBELP | EKPO | EBELP |
| EBELP | EKKN | MANDT | EKPO | MANDT |
| EBELP | EKKN | EBELN | EKPO | EBELN |
| FIPOS | EKKN | MANDT | FMFPO | MANDT |
| FIPOS | T001 | FIKRS | FMFPO | FIKRS |
| FIPOS | EKKN | FIPOS | FMFPO | FIPOS |
| FIPOS | EKKN | AEDAT | FMFPO | DATBIS |
| GSBER | EKKN | MANDT | TGSB | MANDT |
| GSBER | EKKN | GSBER | TGSB | GSBER |
| KOKRS | EKKN | KOKRS | TKA01 | KOKRS |
| KOKRS | EKKN | MANDT | TKA01 | MANDT |
| KOSTL | EKKN | KOKRS | CSKS | KOKRS |
| KOSTL | EKKN | KOSTL | CSKS | KOSTL |
| KOSTL | EKKN | AEDAT | CSKS | DATBI |
| KOSTL | EKKN | MANDT | CSKS | MANDT |
| LSTAR | * |  | CSLA | DATBI |
| LSTAR | EKKN | MANDT | CSLA | MANDT |
| LSTAR | EKKN | KOKRS | CSLA | KOKRS |
| LSTAR | EKKN | LSTAR | CSLA | LSTAR |
| MANDT | EKKN | MANDT | T000 | MANDT |
| NPLNR | EKKN | MANDT | AUFK | MANDT |
| NPLNR | EKKN | NPLNR | AUFK | AUFNR |
| PRZNR | EKKN | MANDT | CBPR | MANDT |
| PRZNR | EKKN | KOKRS | CBPR | KOKRS |
| PRZNR | EKKN | PRZNR | CBPR | PRZNR |
| PRZNR | * |  | CBPR | DATBI |
| PS_PSP_PNR | EKKN | MANDT | PRPS | MANDT |
| PS_PSP_PNR | EKKN | PS_PSP_PNR | PRPS | PSPNR |
| SAKTO | EKKN | SAKTO | SKA1 | SAKNR |
| SAKTO | EKKN | MANDT | SKA1 | MANDT |
| SAKTO | T001 | KTOPL | SKA1 | KTOPL |
| VBELN | EKKN | VBELN | VBUK | VBELN |
| VBELN | EKKN | MANDT | VBUK | MANDT |
| VBELP | EKKN | MANDT | VBUP | MANDT |
| VBELP | EKKN | VBELN | VBUP | VBELN |
| VBELP | EKKN | VBELP | VBUP | POSNR |
| VETEN | EKKN | MANDT | VBEP | MANDT |
| VETEN | EKKN | VBELN | VBEP | VBELN |
| VETEN | EKKN | VBELP | VBEP | POSNR |
| VETEN | EKKN | VETEN | VBEP | ETENR |
| VPTNR | EKKN | MANDT | KNA1 | MANDT |
| VPTNR | EKKN | VPTNR | KNA1 | KUNNR |
| ZZREGION | SYST | MANDT | ZREG | MANDT |
| ZZREGION | EKKN | ZZREGION | ZREG | ZZREGION |
| ZZSPREG | SYST | MANDT | ZZSPREG | MANDT |
| ZZSPREG | EKKN | ZZSPREG | ZZSPREG | ZZSPREG |
| ZZSTATE | SYST | MANDT | T005S | MANDT |
| ZZSTATE | * |  | T005S | LAND1 |
| ZZSTATE | EKKN | ZZSTATE | T005S | BLAND |
| ZZUSERFLD1 | EKKN | ZZUSERFLD1 | ZFU1 | ZZUSERFLD1 |
| ZZUSERFLD1 | SYST | MANDT | ZFU1 | MANDT |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/ekkn.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
