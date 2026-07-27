---
table_name: MSEG
module: MM
short_description: "Document Segment: Material"
source_url: https://leanx.eu/en/sap/table/mseg.html
scraped_date: 2026-07-27
field_count: 296
key_field_count: 4
fk_relationship_count: 185
---

# MSEG — Document Segment: Material

## Overview
MSEG (Document Segment: Material) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link MSEG to other SAP tables.

Table MSEG contains all material document line items. A material document is created whenever a material movement occurs within the organisation. A material document contains a header and one or more line items. Header data is stored in table MKPF . Line items are stored in table MSEG. The link between MKPF and MSEG is made on fields MBLNR and MJAHR

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT |  | CLNT | 3 | 0 | Client |
| MBLNR | Y | MBLNR |  | CHAR | 10 | 0 | Number of Material Document |
| MJAHR | Y | MJAHR |  | NUMC | 4 | 0 | Material Document Year |
| ZEILE | Y | MBLPO |  | NUMC | 4 | 0 | Item in Material Document |
| LINE_ID |  | MB_LINE_ID |  | NUMC | 6 | 0 | Unique identification of document line |
| PARENT_ID |  | MB_PARENT_ID |  | NUMC | 6 | 0 | Identifier of immediately superior line |
| LINE_DEPTH |  | MB_LINE_DEPTH |  | NUMC | 2 | 0 | Hierarchy level of line in document |
| MAA_URZEI |  | MAA_URZEI |  | NUMC | 4 | 0 | Original Line for Account Assignment Item in Material Doc. |
| BWART |  | BWART | T156 | CHAR | 3 | 0 | Movement Type (Inventory Management) |
| XAUTO |  | MB_XAUTO |  | CHAR | 1 | 0 | Item automatically created |
| MATNR |  | MATNR | MARA | CHAR | 18 | 0 | Material Number |
| WERKS |  | WERKS_D | T001W | CHAR | 4 | 0 | Plant |
| LGORT |  | LGORT_D | T001L | CHAR | 4 | 0 | Storage Location |
| CHARG |  | CHARG_D | MCHA | CHAR | 10 | 0 | Batch Number |
| INSMK |  | MB_INSMK |  | CHAR | 1 | 0 | Stock Type |
| ZUSCH |  | DZUSCH |  | CHAR | 1 | 0 | Batch status key |
| ZUSTD |  | DZUSTD |  | CHAR | 1 | 0 | Batch in Restricted-Use Stock |
| SOBKZ |  | SOBKZ | T148 | CHAR | 1 | 0 | Special Stock Indicator |
| LIFNR |  | ELIFN | LFA1 | CHAR | 10 | 0 | Vendor Account Number |
| KUNNR |  | EKUNN | KNA1 | CHAR | 10 | 0 | Account Number of Customer |
| KDAUF |  | KDAUF | VBUK | CHAR | 10 | 0 | Sales Order Number |
| KDPOS |  | KDPOS |  | NUMC | 6 | 0 | Item Number in Sales Order |
| KDEIN |  | KDEIN |  | NUMC | 4 | 0 | Delivery Schedule for Sales Order |
| PLPLA |  | PLPLA |  | CHAR | 10 | 0 | Distribution of Differences |
| SHKZG |  | SHKZG |  | CHAR | 1 | 0 | Debit/Credit Indicator |
| WAERS |  | WAERS | TCURC | CUKY | 5 | 0 | Currency Key |
| DMBTR |  | DMBTR |  | CURR | 13 | 2 | Amount in Local Currency |
| BNBTR |  | BNBTR |  | CURR | 13 | 2 | Delivery costs in local currency |
| BUALT |  | BUALT |  | CURR | 13 | 2 | Amount posted in alternative price control |
| SHKUM |  | SHKUM |  | CHAR | 1 | 0 | Debit/credit indicator in revaluation |
| DMBUM |  | DMBUM |  | CURR | 13 | 2 | Revaluation amount on back-posting to a previous period |
| BWTAR |  | BWTAR_D | T149D | CHAR | 10 | 0 | Valuation Type |
| MENGE |  | MENGE_D |  | QUAN | 13 | 3 | Quantity |
| MEINS |  | MEINS | T006 | UNIT | 3 | 0 | Base Unit of Measure |
| ERFMG |  | ERFMG |  | QUAN | 13 | 3 | Quantity in Unit of Entry |
| ERFME |  | ERFME | T006 | UNIT | 3 | 0 | Unit of Entry |
| BPMNG |  | BPMNG |  | QUAN | 13 | 3 | Quantity in Purchase Order Price Unit |
| BPRME |  | BBPRM | T006 | UNIT | 3 | 0 | Order Price Unit (Purchasing) |
| EBELN |  | BSTNR | EKKO | CHAR | 10 | 0 | Purchase Order Number |
| EBELP |  | EBELP | EKPO | NUMC | 5 | 0 | Item Number of Purchasing Document |
| LFBJA |  | LFBJA |  | NUMC | 4 | 0 | Fiscal Year of a Reference Document |
| LFBNR |  | LFBNR |  | CHAR | 10 | 0 | Document No. of a Reference Document |
| LFPOS |  | LFPOS |  | NUMC | 4 | 0 | Item of a Reference Document |
| SJAHR |  | MJAHR |  | NUMC | 4 | 0 | Material Document Year |
| SMBLN |  | MBLNR |  | CHAR | 10 | 0 | Number of Material Document |
| SMBLP |  | MBLPO |  | NUMC | 4 | 0 | Item in Material Document |
| ELIKZ |  | ELIKZ |  | CHAR | 1 | 0 | "Delivery Completed" Indicator |
| SGTXT |  | SGTXT |  | CHAR | 50 | 0 | Item Text |
| EQUNR |  | EQUNR |  | CHAR | 18 | 0 | Equipment Number |
| WEMPF |  | WEMPF |  | CHAR | 12 | 0 | Goods Recipient/Ship-To Party |
| ABLAD |  | ABLAD |  | CHAR | 25 | 0 | Unloading Point |
| GSBER |  | GSBER | TGSB | CHAR | 4 | 0 | Business Area |
| KOKRS |  | KOKRS | TKA01 | CHAR | 4 | 0 | Controlling Area |
| PARGB |  | PARGB | TGSB | CHAR | 4 | 0 | Trading partner's business area |
| PARBU |  | PARBU | T001 | CHAR | 4 | 0 | Clearing company code |
| KOSTL |  | KOSTL | CSKS | CHAR | 10 | 0 | Cost Center |
| PROJN |  | PROJN |  | CHAR | 16 | 0 | Old: Project number : No longer used --> PS_POSNR |
| AUFNR |  | AUFNR | AUFK | CHAR | 12 | 0 | Order Number |
| ANLN1 |  | ANLN1 | ANLH | CHAR | 12 | 0 | Main Asset Number |
| ANLN2 |  | ANLN2 | ANLA | CHAR | 4 | 0 | Asset Subnumber |
| XSKST |  | XSKST |  | CHAR | 1 | 0 | Indicator: Statistical posting to cost center |
| XSAUF |  | XSAUF |  | CHAR | 1 | 0 | Indicator: Posting to order is statistical |
| XSPRO |  | XSPRO |  | CHAR | 1 | 0 | Indicator: Posting to project is statistical |
| XSERG |  | XSERG |  | CHAR | 1 | 0 | Indicator: Posting to prof.analysis is statistical |
| GJAHR |  | GJAHR |  | NUMC | 4 | 0 | Fiscal Year |
| XRUEM |  | XRUEM |  | CHAR | 1 | 0 | Allow Posting to Previous Period (Backposting) |
| XRUEJ |  | XRUEJ |  | CHAR | 1 | 0 | Indicator: post to previous year |
| BUKRS |  | BUKRS | T001 | CHAR | 4 | 0 | Company Code |
| BELNR |  | BELNR_D |  | CHAR | 10 | 0 | Accounting Document Number |
| BUZEI |  | BUZEI |  | NUMC | 3 | 0 | Number of Line Item Within Accounting Document |
| BELUM |  | BELNR_D |  | CHAR | 10 | 0 | Accounting Document Number |
| BUZUM |  | BUZEI |  | NUMC | 3 | 0 | Number of Line Item Within Accounting Document |
| RSNUM |  | RSNUM |  | NUMC | 10 | 0 | Number of Reservation/Dependent Requirement |
| RSPOS |  | RSPOS |  | NUMC | 4 | 0 | Item Number of Reservation/Dependent Requirement |
| KZEAR |  | KZEAR |  | CHAR | 1 | 0 | Final Issue for This Reservation |
| PBAMG |  | MENGE_D |  | QUAN | 13 | 3 | Quantity |
| KZSTR |  | KZSTR |  | CHAR | 1 | 0 | Transaction/event is relevant to statistics |
| UMMAT |  | UMMAT | MARA | CHAR | 18 | 0 | Receiving/Issuing Material |
| UMWRK |  | UMWRK | T001W | CHAR | 4 | 0 | Receiving/Issuing Plant |
| UMLGO |  | UMLGO | T001L | CHAR | 4 | 0 | Receiving/Issuing Storage Location |
| UMCHA |  | UMCHA | MCHA | CHAR | 10 | 0 | Receiving/Issuing Batch |
| UMZST |  | UMZST |  | CHAR | 1 | 0 | Status of Transfer Batch |
| UMZUS |  | UMZUS |  | CHAR | 1 | 0 | Status key of transfer batch |
| UMBAR |  | UMBAR | T149D | CHAR | 10 | 0 | Valuation Type of Transfer Batch |
| UMSOK |  | UMSOK | T148 | CHAR | 1 | 0 | Special Stock Indicator for Physical Stock Transfer |
| KZBEW |  | KZBEW |  | CHAR | 1 | 0 | Movement Indicator |
| KZVBR |  | KZVBR |  | CHAR | 1 | 0 | Consumption Posting |
| KZZUG |  | KZZUG |  | CHAR | 1 | 0 | Receipt Indicator |
| WEUNB |  | WEUNB |  | CHAR | 1 | 0 | Goods Receipt, Non-Valuated |
| PALAN |  | PALAN |  | DEC | 11 | 0 | WMS Number of pallets |
| LGNUM |  | LGNUM | T300 | CHAR | 3 | 0 | Warehouse Number / Warehouse Complex |
| LGTYP |  | LGTYP | T301 | CHAR | 3 | 0 | Storage Type |
| LGPLA |  | LGPLA | LAGP | CHAR | 10 | 0 | Storage Bin |
| BESTQ |  | BESTQ |  | CHAR | 1 | 0 | Stock Category in the Warehouse Management System |
| BWLVS |  | BWLVS | T333 | NUMC | 3 | 0 | Movement Type for Warehouse Management |
| TBNUM |  | TBNUM | LTBK | NUMC | 10 | 0 | Transfer Requirement Number |
| TBPOS |  | TBPOS |  | NUMC | 4 | 0 | Transfer Requirement Item |
| XBLVS |  | XBLVS |  | CHAR | 1 | 0 | Indicator: posting in warehouse management system |
| VSCHN |  | T333_VSCHN |  | CHAR | 1 | 0 | Ind: interim storage posting for source stor.type and bin |
| NSCHN |  | T333_NSCHN |  | CHAR | 1 | 0 | Ind.: interim storage posting for dest.stor.type and bin |
| DYPLA |  | DYPLA |  | CHAR | 1 | 0 | Indicator: dynamic storage bin |
| UBNUM |  | UBNUM |  | NUMC | 10 | 0 | Posting Change Number |
| TBPRI |  | TBPRI |  | CHAR | 1 | 0 | Transfer Priority |
| TANUM |  | TANUM |  | NUMC | 10 | 0 | Transfer Order Number |
| WEANZ |  | WEANZ |  | NUMC | 3 | 0 | Number of GR/GI Slips to Be Printed |
| GRUND |  | MB_GRBEW | T157D | NUMC | 4 | 0 | Reason for Movement |
| EVERS |  | EVERS | T027A | CHAR | 2 | 0 | Shipping Instructions |
| EVERE |  | EVERE | T027C | CHAR | 2 | 0 | Compliance with Shipping Instructions |
| IMKEY |  | IMKEY |  | CHAR | 8 | 0 | Internal Key for Real Estate Object |
| KSTRG |  | KSTRG |  | CHAR | 12 | 0 | Cost Object |
| PAOBJNR |  | RKEOBJNR |  | NUMC | 10 | 0 | Profitability Segment Number (CO-PA) |
| PRCTR |  | PRCTR |  | CHAR | 10 | 0 | Profit Center |
| PS_PSP_PNR |  | PS_PSP_PNR |  | NUMC | 8 | 0 | Work Breakdown Structure Element (WBS Element) |
| NPLNR |  | NPLNR | AUFK | CHAR | 12 | 0 | Network Number for Account Assignment |
| AUFPL |  | CO_AUFPL |  | NUMC | 10 | 0 | Routing number of operations in the order |
| APLZL |  | CIM_COUNT |  | NUMC | 8 | 0 | Internal counter |
| AUFPS |  | CO_POSNR |  | NUMC | 4 | 0 | Order Item Number |
| VPTNR |  | JV_PART | KNA1 | CHAR | 10 | 0 | Partner account number |
| FIPOS |  | FIPOS | FMFPO | CHAR | 14 | 0 | Commitment Item |
| SAKTO |  | SAKNR | SKA1 | CHAR | 10 | 0 | G/L Account Number |
| BSTMG |  | MB_BSTMG |  | QUAN | 13 | 3 | Goods receipt quantity in order unit |
| BSTME |  | BSTME |  | UNIT | 3 | 0 | Purchase Order Unit of Measure |
| XWSBR |  | XWSBR |  | CHAR | 1 | 0 | Reversal of GR allowed for GR-based IV despite invoice |
| EMLIF |  | EMLIF |  | CHAR | 10 | 0 | Vendor to be supplied/who is to receive delivery |
| EXBWR |  | EXBWR |  | CURR | 13 | 2 | Externally Entered Posting Amount in Local Currency |
| VKWRT |  | VKWRT |  | CURR | 13 | 2 | Value at Sales Prices Including Value-Added Tax |
| AKTNR |  | WAKTION |  | CHAR | 10 | 0 | Promotion |
| ZEKKN |  | DZEKKN |  | NUMC | 2 | 0 | Sequential Number of Account Assignment |
| VFDAT |  | VFDAT |  | DATS | 8 | 0 | Shelf Life Expiration or Best-Before Date |
| CUOBJ_CH |  | CUOBJ_CH |  | NUMC | 18 | 0 | Internal object number of the batch classification |
| EXVKW |  | EXVKW |  | CURR | 13 | 2 | Externally Entered Sales Value in Local Currency |
| PPRCTR |  | PPRCTR |  | CHAR | 10 | 0 | Partner Profit Center |
| RSART |  | RSART |  | CHAR | 1 | 0 | Record type |
| GEBER |  | BP_GEBER |  | CHAR | 10 | 0 | Fund |
| FISTL |  | FISTL |  | CHAR | 16 | 0 | Funds Center |
| MATBF |  | MATBF |  | CHAR | 18 | 0 | Material in Respect of Which Stock is Managed |
| UMMAB |  | UMMAT |  | CHAR | 18 | 0 | Receiving/Issuing Material |
| BUSTM |  | BUSTM |  | CHAR | 4 | 0 | Posting string for quantities |
| BUSTW |  | BUSTW |  | CHAR | 4 | 0 | Posting string for values |
| MENGU |  | MENGU |  | CHAR | 1 | 0 | Quantity Updating in Material Master Record |
| WERTU |  | WERTU |  | CHAR | 1 | 0 | Value Update in Material Master Record |
| LBKUM |  | LBKUM_MSEG |  | QUAN | 13 | 3 | Total valuated stock before the posting |
| SALK3 |  | SALK3_MSEG |  | CURR | 13 | 2 | Value of total valuated stock before the posting |
| VPRSV |  | VPRSV |  | CHAR | 1 | 0 | Price control indicator |
| FKBER |  | FKBER |  | CHAR | 16 | 0 | Functional Area |
| DABRBZ |  | DABRBEZ |  | DATS | 8 | 0 | Reference Date for Settlement |
| VKWRA |  | VKWRA |  | CURR | 13 | 2 | Value at sales prices excluding value-added tax |
| DABRZ |  | DABRBEZ |  | DATS | 8 | 0 | Reference Date for Settlement |
| XBEAU |  | XBEAU |  | CHAR | 1 | 0 | Purchase order created at time of goods receipt |
| LSMNG |  | LSMNG |  | QUAN | 13 | 3 | Quantity in Unit of Measure from Delivery Note |
| LSMEH |  | LSMEH | T006 | UNIT | 3 | 0 | Unit of Measure From Delivery Note |
| KZBWS |  | KZBWS |  | CHAR | 1 | 0 | Valuation of Special Stock |
| QINSPST |  | QINSPST |  | CHAR | 1 | 0 | Status of Goods Receipt Inspection |
| URZEI |  | URZEI |  | NUMC | 4 | 0 | Original line in material document |
| J_1BEXBASE |  | J_1BEXBASE |  | CURR | 13 | 2 | Alternate base amount in document currency |
| MWSKZ |  | MWSKZ | T007A | CHAR | 2 | 0 | Tax on sales/purchases code |
| TXJCD |  | TXJCD | TTXJ | CHAR | 15 | 0 | Tax Jurisdiction |
| EMATN |  | EMATN |  | CHAR | 18 | 0 | Material Number Corresponding to Manufacturer Part Number |
| J_1AGIRUPD |  | J_1AGIRUPD |  | CHAR | 1 | 0 | Goods issue revaluation performed |
| VKMWS |  | MWSKZ |  | CHAR | 2 | 0 | Tax on sales/purchases code |
| HSDAT |  | HSDAT |  | DATS | 8 | 0 | Date of Manufacture |
| BERKZ |  | BERKZ |  | CHAR | 1 | 0 | Material Staging Indicator for Production Supply |
| MAT_KDAUF |  | MAT_KDAUF |  | CHAR | 10 | 0 | Sales Order Number of Valuated Sales Order Stock |
| MAT_KDPOS |  | MAT_KDPOS |  | NUMC | 6 | 0 | Sales Order Item of Valuated Sales Order Stock |
| MAT_PSPNR |  | MAT_PSPNR |  | NUMC | 8 | 0 | Valuated Sales Order Stock WBS Element |
| XWOFF |  | XWOFF |  | CHAR | 1 | 0 | Calculation of val. open |
| BEMOT |  | BEMOT | TBMOT | CHAR | 2 | 0 | Accounting Indicator |
| PRZNR |  | CO_PRZNR |  | CHAR | 12 | 0 | Business Process |
| LLIEF |  | LLIEF |  | CHAR | 10 | 0 | Supplying Vendor |
| LSTAR |  | LSTAR |  | CHAR | 6 | 0 | Activity Type |
| XOBEW |  | XOBEW |  | CHAR | 1 | 0 | Vendor Stock Valuation Indicator |
| GRANT_NBR |  | GM_GRANT_NBR |  | CHAR | 20 | 0 | Grant |
| ZUSTD_T156M |  | BAMOK_MSEG |  | CHAR | 1 | 0 | Stock Type Modification (Read from Table T156M) |
| SPE_GTS_STOCK_TY |  | /SPE/GTS_STOCK_TYPE |  | CHAR | 1 | 0 | GTS Stock Type |
| KBLNR |  | KBLNR_FI |  | CHAR | 10 | 0 | Document Number for Earmarked Funds |
| KBLPOS |  | KBLPOS |  | NUMC | 3 | 0 | Earmarked Funds: Document Item |
| XMACC |  | XMACC |  | CHAR | 1 | 0 | Multiple Account Assignment |
| VGART_MKPF |  | VGART |  | CHAR | 2 | 0 | Transaction/Event Type |
| BUDAT_MKPF |  | BUDAT |  | DATS | 8 | 0 | Posting Date in the Document |
| CPUDT_MKPF |  | CPUDT |  | DATS | 8 | 0 | Day On Which Accounting Document Was Entered |
| CPUTM_MKPF |  | CPUTM |  | TIMS | 6 | 0 | Time of Entry |
| USNAM_MKPF |  | USNAM |  | CHAR | 12 | 0 | User name |
| XBLNR_MKPF |  | XBLNR |  | CHAR | 16 | 0 | Reference Document Number |
| TCODE2_MKPF |  | TCODE |  | CHAR | 20 | 0 | Transaction Code |
| VBELN_IM |  | VBELN_VL |  | CHAR | 10 | 0 | Delivery |
| VBELP_IM |  | POSNR_VL |  | NUMC | 6 | 0 | Delivery Item |
| /BEV2/ED_KZ_VER |  | /BEV2/EDKZ_VER |  | CHAR | 1 | 0 | Processing Status of Material Document for Excise Duties |
| /BEV2/ED_USER |  | USNAM |  | CHAR | 12 | 0 | User name |
| /BEV2/ED_AEDAT |  | AEDAT |  | DATS | 8 | 0 | Changed On |
| /BEV2/ED_AETIM |  | SYUZEIT |  | TIMS | 6 | 0 | System Time |
| /CWM/MENGE |  | /CWM/MENGE |  | QUAN | 13 | 3 | Quantity in Parallel Unit of Measure |
| /CWM/MEINS |  | /CWM/MEINS |  | UNIT | 3 | 0 | Parallel Unit of Measure |
| /CWM/ERFMG |  | /CWM/ERFMG |  | QUAN | 13 | 3 | Quantity in Parallel Unit of Entry |
| /CWM/ERFME |  | /CWM/ERFME |  | UNIT | 3 | 0 | PUoM Entry Unit of Measure |
| /CWM/BUSTW |  | BUSTW |  | CHAR | 4 | 0 | Posting string for values |
| /CWM/SMBLU |  | URZEI |  | NUMC | 4 | 0 | Original line in material document |
| /CWM/FI |  | INT1 |  | INT1 | 3 | 0 | Dummy for B20 int1 (Local Everywhere) |
| /CWM/TY2TQ |  | /CWM/TY2TQ |  | CHAR | 1 | 0 | Type of Parallel Unit of Measure |
| /CWM/UMTY2TQ |  | /CWM/TY2TQ |  | CHAR | 1 | 0 | Type of Parallel Unit of Measure |
| DISUB_OWNER |  | OWNER_D |  | CHAR | 10 | 0 | Owner of stock |
| OINAVNW |  | NAVNW |  | CURR | 13 | 2 | Non-deductible input tax |
| OICONDCOD |  | JV_CONDCOD |  | CHAR | 2 | 0 | Joint Venture Indicator (Condition Key) |
| CONDI |  | JV_CONDCOD |  | CHAR | 2 | 0 | Joint Venture Indicator (Condition Key) |
| OIKNUMV |  | KNUMV |  | CHAR | 10 | 0 | Number of the document condition |
| OIEXGPTR |  | OIA_EXGPTR |  | CHAR | 10 | 0 | Exchange partner (vendor number) |
| OIMATPST |  | OIA_MATPST |  | CHAR | 1 | 0 | Posting rules for material |
| OIMATIE |  | OIA_MATIE |  | CHAR | 1 | 0 | Material internal / external posting indicator |
| OIEXGTYP |  | OIA_EXGTYP |  | CHAR | 4 | 0 | Exchange type |
| OIFEETOT |  | OIA_FEETOT |  | CURR | 13 | 2 | Fee total |
| OIFEEPST |  | OIA_FEEPST |  | CHAR | 1 | 0 | Posting rules for fees |
| OIFEEDT |  | OIA_FEEDT |  | DATS | 8 | 0 | Fee pricing condition date |
| OIMATREF |  | OIA_MATREF |  | CHAR | 20 | 0 | Material group reference for exchange balance reporting |
| OIEXGNUM |  | OIA_EXGNUM |  | CHAR | 10 | 0 | Exchange agreement number |
| OINETCYC |  | OIA_NETCYC | T008 | CHAR | 1 | 0 | Netting cycle (FI blocking indicator) |
| OIJ1BNFFIM |  | OIH_J1B_NFFI |  | CHAR | 1 | 0 | Control Flag for Nota Fiscal creation (Gain/Loss) |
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
| OIBASVAL |  | OIA_BASVAL |  | CURR | 13 | 2 | Base product value |
| OIGLERF |  | ERFMG |  | QUAN | 13 | 3 | Quantity in Unit of Entry |
| OIGLSKU |  | MENGE_D |  | QUAN | 13 | 3 | Quantity |
| OIGLBPR |  | BPMNG |  | QUAN | 13 | 3 | Quantity in Purchase Order Price Unit |
| OIGLBST |  | MB_BSTMG |  | QUAN | 13 | 3 | Goods receipt quantity in order unit |
| OIGLCALC |  | SHKZG |  | CHAR | 1 | 0 | Debit/Credit Indicator |
| OIBBSWQTY |  | OIB_ADQNT |  | FLTP | 16 | 16 | Additional Oil and Gas Quantity |
| OIASTBW |  | XSTBW |  | CHAR | 1 | 0 | Reversal movement type |
| OIVBELN |  | VBELN_VL |  | CHAR | 10 | 0 | Delivery |
| OIPOSNR |  | POSNR_VL |  | NUMC | 6 | 0 | Delivery Item |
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
| OICERTF1 |  | OIH_CERTF1 |  | CHAR | 15 | 0 | Excise tax external license number |
| OIDATFM1 |  | OIH_DATFM1 |  | DATS | 8 | 0 | Excise Duty License Valid from Date |
| OIDATTO1 |  | OIH_DATTO1 |  | DATS | 8 | 0 | Valid to date for excise duty tax certificate |
| OIH_LICTP |  | OIH_LICTP | OIH20 | CHAR | 4 | 0 | License type |
| OIH_LICIN |  | OIH_LICIN | OIHL | CHAR | 10 | 0 | Excise tax internal license number |
| OIH_LCFOL |  | OIH_LCFOL | OIHL | CHAR | 10 | 0 | Follow-on license for quantity license |
| OIH_FOLQTY |  | OIH_FOLQTY |  | QUAN | 13 | 3 | Excise Tax Follow-On License Quantity |
| OID_EXTBOL |  | OID_EXTBOL |  | CHAR | 16 | 0 | External bill of lading |
| OID_MISCDL |  | OID_MISCDL |  | CHAR | 16 | 0 | Miscellaneous delivery number |
| OIBOMHEAD |  | OIA_BOMHM |  | CHAR | 18 | 0 | BoM header material number |
| OIB_TIMESTAMP |  | OIB_TMSTM |  | NUMC | 14 | 0 | Tank dip time stamp |
| OIB_GUID_OPEN |  | GUID_32 |  | CHAR | 32 | 0 | GUID in 'CHAR' Format in Uppercase |
| OIB_GUID_CLOSE |  | GUID_32 |  | CHAR | 32 | 0 | GUID in 'CHAR' Format in Uppercase |
| OIB_SOCNR |  | OII_SOCNR |  | CHAR | 20 | 0 | SOC: Storage object characteristic segment number |
| OITAXFROM |  | OIH_TAXFRO | OIH4 | CHAR | 2 | 0 | Excise duty tax key for 'from' location |
| OITAXTO |  | OIH_TAXTO | OIH4 | CHAR | 2 | 0 | Excise duty tax key for 'to' location |
| OIHANTYP |  | OIH_HANTYP | OIH5 | CHAR | 2 | 0 | Excise Duty Handling Type |
| OITAXGRP |  | OIH_TAXGRP | OIH2 | CHAR | 2 | 0 | Excise Duty Group |
| OIPRICIE |  | OIH_PRICIE |  | CHAR | 1 | 0 | ED pricing: external (indicator) |
| OIINVREC |  | OIH_INVREC |  | CHAR | 1 | 0 | Indicator whether ED pricing is external (not used?) |
| OIOILCON |  | OIH_OILCON |  | DEC | 5 | 2 | Oil content in a material as a percentage |
| OIOILCON2 |  | OIH_OILCN2 |  | DEC | 5 | 2 | Oil content of a material as a percentage (2) |
| OIFUTDT |  | OIH_FUTDT |  | DATS | 8 | 0 | Future tax date |
| OIFUTDT2 |  | OIH_FUTDT2 |  | DATS | 8 | 0 | Future tax date 2 |
| OIUOMQT |  | OIH_UOMQT |  | UNIT | 3 | 0 | Base quantity for excise duty rate (e.g.per 1 or 100 UoM) |
| OITAXQT |  | OIH_TAXQT |  | QUAN | 13 | 3 | Excise duty tax quantity in STBME |
| OIFUTQT |  | OIH_FUTQT |  | QUAN | 13 | 3 | Future tax quantity |
| OIFUTQT2 |  | OIH_FUTQT2 |  | QUAN | 13 | 3 | Future tax quantity 2 |
| OITAXGRP2 |  | OIH_TAXGRP |  | CHAR | 2 | 0 | Excise Duty Group |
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
| OIO_VSTEL |  | VSTEL |  | CHAR | 4 | 0 | Shipping Point/Receiving Point |
| OIO_SPROC |  | OIO_SPROC |  | CHAR | 4 | 0 | Supply Process |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| ANLN1 | MSEG | ANLN1 | ANLH | ANLN1 |
| ANLN1 | MSEG | MANDT | ANLH | MANDT |
| ANLN1 | MSEG | PARBU | ANLH | BUKRS |
| ANLN2 | MSEG | MANDT | ANLA | MANDT |
| ANLN2 | MSEG | PARBU | ANLA | BUKRS |
| ANLN2 | MSEG | ANLN1 | ANLA | ANLN1 |
| ANLN2 | MSEG | ANLN2 | ANLA | ANLN2 |
| AUFNR | MSEG | MANDT | AUFK | MANDT |
| AUFNR | MSEG | AUFNR | AUFK | AUFNR |
| BEMOT | MSEG | MANDT | TBMOT | MANDT |
| BEMOT | MSEG | BEMOT | TBMOT | BEMOT |
| BPRME | MSEG | MANDT | T006 | MANDT |
| BPRME | MSEG | BPRME | T006 | MSEHI |
| BUKRS | MSEG | MANDT | T001 | MANDT |
| BUKRS | MSEG | BUKRS | T001 | BUKRS |
| BWART | MSEG | BWART | T156 | BWART |
| BWART | MSEG | MANDT | T156 | MANDT |
| BWLVS | MSEG | LGNUM | T333 | LGNUM |
| BWLVS | MSEG | BWLVS | T333 | BWLVS |
| BWLVS | MSEG | MANDT | T333 | MANDT |
| BWTAR | MSEG | BWTAR | T149D | BWTAR |
| BWTAR | MSEG | MANDT | T149D | MANDT |
| CHARG | MSEG | MANDT | MCHA | MANDT |
| CHARG | MSEG | MATNR | MCHA | MATNR |
| CHARG | MSEG | WERKS | MCHA | WERKS |
| CHARG | MSEG | CHARG | MCHA | CHARG |
| EBELN | MSEG | EBELN | EKKO | EBELN |
| EBELN | MSEG | MANDT | EKKO | MANDT |
| EBELP | MSEG | MANDT | EKPO | MANDT |
| EBELP | MSEG | EBELN | EKPO | EBELN |
| EBELP | MSEG | EBELP | EKPO | EBELP |
| ERFME | MSEG | MANDT | T006 | MANDT |
| ERFME | MSEG | ERFME | T006 | MSEHI |
| EVERE | MSEG | MANDT | T027C | MANDT |
| EVERE | MSEG | EVERS | T027C | EVERS |
| EVERE | MSEG | EVERE | T027C | EVERE |
| EVERS | MSEG | MANDT | T027A | MANDT |
| EVERS | MSEG | EVERS | T027A | EVERS |
| FIPOS | MSEG | FIPOS | FMFPO | FIPOS |
| FIPOS | MKPF | BUDAT | FMFPO | DATBIS |
| FIPOS | MSEG | MANDT | FMFPO | MANDT |
| FIPOS | T001 | FIKRS | FMFPO | FIKRS |
| GRUND | MSEG | MANDT | T157D | MANDT |
| GRUND | MSEG | BWART | T157D | BWART |
| GRUND | MSEG | GRUND | T157D | GRUND |
| GSBER | MSEG | MANDT | TGSB | MANDT |
| GSBER | MSEG | GSBER | TGSB | GSBER |
| KDAUF | MSEG | MANDT | VBUK | MANDT |
| KDAUF | MSEG | KDAUF | VBUK | VBELN |
| KOKRS | MSEG | KOKRS | TKA01 | KOKRS |
| KOKRS | MSEG | MANDT | TKA01 | MANDT |
| KOSTL | MSEG | MANDT | CSKS | MANDT |
| KOSTL | MSEG | KOKRS | CSKS | KOKRS |
| KOSTL | MSEG | KOSTL | CSKS | KOSTL |
| KOSTL | MKPF | BUDAT | CSKS | DATBI |
| KUNNR | MSEG | MANDT | KNA1 | MANDT |
| KUNNR | MSEG | KUNNR | KNA1 | KUNNR |
| LGNUM | MSEG | LGNUM | T300 | LGNUM |
| LGNUM | MSEG | MANDT | T300 | MANDT |
| LGORT | MSEG | MANDT | T001L | MANDT |
| LGORT | MSEG | WERKS | T001L | WERKS |
| LGORT | MSEG | LGORT | T001L | LGORT |
| LGPLA | MSEG | MANDT | LAGP | MANDT |
| LGPLA | MSEG | LGNUM | LAGP | LGNUM |
| LGPLA | MSEG | LGTYP | LAGP | LGTYP |
| LGPLA | MSEG | LGPLA | LAGP | LGPLA |
| LGTYP | MSEG | MANDT | T301 | MANDT |
| LGTYP | MSEG | LGNUM | T301 | LGNUM |
| LGTYP | MSEG | LGTYP | T301 | LGTYP |
| LIFNR | MSEG | MANDT | LFA1 | MANDT |
| LIFNR | MSEG | LIFNR | LFA1 | LIFNR |
| LSMEH | MSEG | MANDT | T006 | MANDT |
| LSMEH | MSEG | LSMEH | T006 | MSEHI |
| MATNR | MSEG | MANDT | MARA | MANDT |
| MATNR | MSEG | MATNR | MARA | MATNR |
| MEINS | MSEG | MEINS | T006 | MSEHI |
| MEINS | MSEG | MANDT | T006 | MANDT |
| MWSKZ | MSEG | MANDT | T007A | MANDT |
| MWSKZ | DM07M | KALSM | T007A | KALSM |
| MWSKZ | MSEG | MWSKZ | T007A | MWSKZ |
| NPLNR | MSEG | MANDT | AUFK | MANDT |
| NPLNR | MSEG | NPLNR | AUFK | AUFNR |
| OIC_DCITYC | MSEG | OIC_DCITYC | T005G | CITYC |
| OIC_DCITYC | SYST | MANDT | T005G | MANDT |
| OIC_DCITYC | MSEG | OIC_DLAND1 | T005G | LAND1 |
| OIC_DCITYC | MSEG | OIC_DREGIO | T005G | REGIO |
| OIC_DCOUNC | SYST | MANDT | T005E | MANDT |
| OIC_DCOUNC | MSEG | OIC_DLAND1 | T005E | LAND1 |
| OIC_DCOUNC | MSEG | OIC_DREGIO | T005E | REGIO |
| OIC_DCOUNC | MSEG | OIC_DCOUNC | T005E | COUNC |
| OIC_DLAND1 | SYST | MANDT | T005 | MANDT |
| OIC_DLAND1 | MSEG | OIC_DLAND1 | T005 | LAND1 |
| OIC_DREGIO | SYST | MANDT | T005S | MANDT |
| OIC_DREGIO | MSEG | OIC_DLAND1 | T005S | LAND1 |
| OIC_DREGIO | MSEG | OIC_DREGIO | T005S | BLAND |
| OIC_LIFNR | SYST | MANDT | LFA1 | MANDT |
| OIC_LIFNR | MSEG | OIC_LIFNR | LFA1 | LIFNR |
| OIC_MOT | MSEG | OIC_MOT | TVTR | VKTRA |
| OIC_MOT | SYST | MANDT | TVTR | MANDT |
| OIC_OCITYC | SYST | MANDT | T005G | MANDT |
| OIC_OCITYC | MSEG | OIC_OLAND1 | T005G | LAND1 |
| OIC_OCITYC | MSEG | OIC_OREGIO | T005G | REGIO |
| OIC_OCITYC | MSEG | OIC_OCITYC | T005G | CITYC |
| OIC_OCOUNC | MSEG | OIC_OREGIO | T005E | REGIO |
| OIC_OCOUNC | MSEG | OIC_OCOUNC | T005E | COUNC |
| OIC_OCOUNC | SYST | MANDT | T005E | MANDT |
| OIC_OCOUNC | MSEG | OIC_OLAND1 | T005E | LAND1 |
| OIC_OLAND1 | SYST | MANDT | T005 | MANDT |
| OIC_OLAND1 | MSEG | OIC_OLAND1 | T005 | LAND1 |
| OIC_OREGIO | SYST | MANDT | T005S | MANDT |
| OIC_OREGIO | MSEG | OIC_OLAND1 | T005S | LAND1 |
| OIC_OREGIO | MSEG | OIC_OREGIO | T005S | BLAND |
| OIHANTYP | MSEG | MANDT | OIH5 | MANDT |
| OIHANTYP | MSEG | OIHANTYP | OIH5 | HANTYP |
| OIH_LCFOL | MSEG | OIH_LCFOL | OIHL | LICIN |
| OIH_LCFOL | MSEG | OIH_LICTP | OIHL | LICTP |
| OIH_LCFOL | MSEG | MANDT | OIHL | MANDT |
| OIH_LCFOL_GI | SYST | MANDT | OIHL | MANDT |
| OIH_LCFOL_GI | MSEG | OIH_LCFOL_GI | OIHL | LICIN |
| OIH_LCFOL_GI | MSEG | OIH_LICTP_GI | OIHL | LICTP |
| OIH_LICIN | MSEG | OIH_LICIN | OIHL | LICIN |
| OIH_LICIN | * |  | OIHL | LICTP |
| OIH_LICIN | MSEG | MANDT | OIHL | MANDT |
| OIH_LICIN_GI | SYST | MANDT | OIHL | MANDT |
| OIH_LICIN_GI | MSEG | OIH_LICIN_GI | OIHL | LICIN |
| OIH_LICIN_GI | * |  | OIHL | LICTP |
| OIH_LICTP | MSEG | OIH_LICTP | OIH20 | LICTP |
| OIH_LICTP | MSEG | MANDT | OIH20 | MANDT |
| OIH_LICTP_GI | SYST | MANDT | OIH20 | MANDT |
| OIH_LICTP_GI | MSEG | OIH_LICTP_GI | OIH20 | LICTP |
| OINETCYC | MSEG | MANDT | T008 | MANDT |
| OINETCYC | MSEG | OINETCYC | T008 | ZAHLS |
| OITAXFROM | MSEG | MANDT | OIH4 | MANDT |
| OITAXFROM | MSEG | OITAXFROM | OIH4 | TAXKEY |
| OITAXGRP | MSEG | MANDT | OIH2 | MANDT |
| OITAXGRP | MSEG | OITAXGRP | OIH2 | TAXGRP |
| OITAXTO | MSEG | MANDT | OIH4 | MANDT |
| OITAXTO | MSEG | OITAXTO | OIH4 | TAXKEY |
| OIUMBAR | SY | MANDT | T149D | MANDT |
| OIUMBAR | MSEG | OIUMBAR | T149D | BWTAR |
| PARBU | MSEG | MANDT | T001 | MANDT |
| PARBU | MSEG | PARBU | T001 | BUKRS |
| PARGB | MSEG | MANDT | TGSB | MANDT |
| PARGB | MSEG | PARGB | TGSB | GSBER |
| SAKTO | MSEG | MANDT | SKA1 | MANDT |
| SAKTO | T001 | KTOPL | SKA1 | KTOPL |
| SAKTO | MSEG | SAKTO | SKA1 | SAKNR |
| SOBKZ | MSEG | MANDT | T148 | MANDT |
| SOBKZ | MSEG | SOBKZ | T148 | SOBKZ |
| TBNUM | MSEG | TBNUM | LTBK | TBNUM |
| TBNUM | MSEG | MANDT | LTBK | MANDT |
| TBNUM | MSEG | LGNUM | LTBK | LGNUM |
| TXJCD | MSEG | MANDT | TTXJ | MANDT |
| TXJCD | DM07M | KALSM | TTXJ | KALSM |
| TXJCD | MSEG | TXJCD | TTXJ | TXJCD |
| UMBAR | MSEG | MANDT | T149D | MANDT |
| UMBAR | MSEG | UMBAR | T149D | BWTAR |
| UMCHA | MSEG | UMMAT | MCHA | MATNR |
| UMCHA | MSEG | UMWRK | MCHA | WERKS |
| UMCHA | MSEG | UMCHA | MCHA | CHARG |
| UMCHA | MSEG | MANDT | MCHA | MANDT |
| UMLGO | MSEG | UMWRK | T001L | WERKS |
| UMLGO | MSEG | UMLGO | T001L | LGORT |
| UMLGO | MSEG | MANDT | T001L | MANDT |
| UMMAT | MSEG | MANDT | MARA | MANDT |
| UMMAT | MSEG | UMMAT | MARA | MATNR |
| UMSOK | MSEG | MANDT | T148 | MANDT |
| UMSOK | MSEG | UMSOK | T148 | SOBKZ |
| UMWRK | MSEG | MANDT | T001W | MANDT |
| UMWRK | MSEG | UMWRK | T001W | WERKS |
| VPTNR | MSEG | VPTNR | KNA1 | KUNNR |
| VPTNR | MSEG | MANDT | KNA1 | MANDT |
| WAERS | MSEG | MANDT | TCURC | MANDT |
| WAERS | MSEG | WAERS | TCURC | WAERS |
| WERKS | MSEG | WERKS | T001W | WERKS |
| WERKS | MSEG | MANDT | T001W | MANDT |
| ZZREGION | MSEG | ZZREGION | ZREG | ZZREGION |
| ZZREGION | SYST | MANDT | ZREG | MANDT |
| ZZSPREG | SYST | MANDT | ZZSPREG | MANDT |
| ZZSPREG | MSEG | ZZSPREG | ZZSPREG | ZZSPREG |
| ZZSTATE | SYST | MANDT | T005S | MANDT |
| ZZSTATE | * |  | T005S | LAND1 |
| ZZSTATE | MSEG | ZZSTATE | T005S | BLAND |
| ZZUSERFLD1 | SYST | MANDT | ZFU1 | MANDT |
| ZZUSERFLD1 | MSEG | ZZUSERFLD1 | ZFU1 | ZZUSERFLD1 |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/mseg.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
