---
table_name: RESB
module: MM
short_description: "Reservation/dependent requirements"
source_url: https://leanx.eu/en/sap/table/resb.html
scraped_date: 2026-07-27
field_count: 196
key_field_count: 4
fk_relationship_count: 111
---

# RESB — Reservation/dependent requirements

## Overview
RESB (Reservation/dependent requirements) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link RESB to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| RSNUM | Y | RSNUM |  | NUMC | 10 | 0 | Number of Reservation/Dependent Requirement |
| RSPOS | Y | RSPOS |  | NUMC | 4 | 0 | Item Number of Reservation/Dependent Requirement |
| RSART | Y | RSART |  | CHAR | 1 | 0 | Record type |
| BDART |  | BDART |  | CHAR | 2 | 0 | Requirement type |
| RSSTA |  | RSSTA |  | CHAR | 1 | 0 | Status of reservation |
| XLOEK |  | XLOEK |  | CHAR | 1 | 0 | Item is Deleted |
| XWAOK |  | XWAOK |  | CHAR | 1 | 0 | Goods Movement for Reservation Allowed |
| KZEAR |  | KZEAR |  | CHAR | 1 | 0 | Final Issue for This Reservation |
| XFEHL |  | XFEHL |  | CHAR | 1 | 0 | Missing Part |
| MATNR |  | MATNR | MARA | CHAR | 18 | 0 | Material Number |
| WERKS |  | WERKS_D | T001W | CHAR | 4 | 0 | Plant |
| LGORT |  | LGORT_D | T001L | CHAR | 4 | 0 | Storage Location |
| PRVBE |  | PRVBE |  | CHAR | 10 | 0 | Production Supply Area |
| CHARG |  | CHARG_D | MCHA | CHAR | 10 | 0 | Batch Number |
| PLPLA |  | PLPLA |  | CHAR | 10 | 0 | Distribution of Differences |
| SOBKZ |  | SOBKZ | T148 | CHAR | 1 | 0 | Special Stock Indicator |
| BDTER |  | BDTER |  | DATS | 8 | 0 | Requirement Date for the Component |
| BDMNG |  | BDMNG |  | QUAN | 13 | 3 | Requirement Quantity |
| MEINS |  | MEINS | T006 | UNIT | 3 | 0 | Base Unit of Measure |
| SHKZG |  | SHKZG |  | CHAR | 1 | 0 | Debit/Credit Indicator |
| FMENG |  | FMENG |  | CHAR | 1 | 0 | Quantity is Fixed |
| ENMNG |  | ENMNG |  | QUAN | 13 | 3 | Quantity Withdrawn |
| ENWRT |  | ENWRT |  | CURR | 13 | 2 | Value Withdrawn |
| WAERS |  | WAERS | TCURC | CUKY | 5 | 0 | Currency Key |
| ERFMG |  | ERFMG |  | QUAN | 13 | 3 | Quantity in Unit of Entry |
| ERFME |  | ERFME | T006 | UNIT | 3 | 0 | Unit of Entry |
| PLNUM |  | PLNUM | PLAF | CHAR | 10 | 0 | Planned order number |
| BANFN |  | BANFN |  | CHAR | 10 | 0 | Purchase Requisition Number |
| BNFPO |  | BNFPO | EBAN | NUMC | 5 | 0 | Item Number of Purchase Requisition |
| AUFNR |  | AUFNR | AUFK | CHAR | 12 | 0 | Order Number |
| BAUGR |  | BAUGR | MARA | CHAR | 18 | 0 | Material number of higher-level assembly |
| SERNR |  | SERNR | SNUM | CHAR | 8 | 0 | BOM explosion number |
| KDAUF |  | KDAUF | VBUK | CHAR | 10 | 0 | Sales Order Number |
| KDPOS |  | KDPOS |  | NUMC | 6 | 0 | Item Number in Sales Order |
| KDEIN |  | KDEIN |  | NUMC | 4 | 0 | Delivery Schedule for Sales Order |
| PROJN |  | PROJN |  | CHAR | 16 | 0 | Old: Project number : No longer used --> PS_POSNR |
| BWART |  | BWART | T156 | CHAR | 3 | 0 | Movement Type (Inventory Management) |
| SAKNR |  | SAKNR |  | CHAR | 10 | 0 | G/L Account Number |
| GSBER |  | GSBER | TGSB | CHAR | 4 | 0 | Business Area |
| UMWRK |  | UMWRK | T001W | CHAR | 4 | 0 | Receiving/Issuing Plant |
| UMLGO |  | UMLGO | T001L | CHAR | 4 | 0 | Receiving/Issuing Storage Location |
| NAFKZ |  | NAFKZ |  | CHAR | 1 | 0 | Indicator: follow-up material active/not active |
| NOMAT |  | NOMAT | MARA | CHAR | 18 | 0 | Follow-Up/Original Material |
| NOMNG |  | NOMNG |  | QUAN | 13 | 3 | Required quantity |
| POSTP |  | POSTP | T418 | CHAR | 1 | 0 | Item Category (Bill of Material) |
| POSNR |  | APOSN |  | CHAR | 4 | 0 | BOM item number |
| ROMS1 |  | ROMS1 |  | QUAN | 13 | 3 | Size 1 |
| ROMS2 |  | ROMS2 |  | QUAN | 13 | 3 | Size 2 |
| ROMS3 |  | ROMS3 |  | QUAN | 13 | 3 | Size 3 |
| ROMEI |  | ROMEI | T006 | UNIT | 3 | 0 | Unit of measure for sizes 1 to 3 |
| ROMEN |  | ROMEN |  | QUAN | 13 | 3 | Quantity of variable-size item |
| SGTXT |  | SGTXT |  | CHAR | 50 | 0 | Item Text |
| LMENG |  | LMENG |  | QUAN | 13 | 3 | Required quantity for mat.management in stockkeeping units |
| ROHPS |  | ROHPS |  | CHAR | 1 | 0 | Variable-sized item indicator |
| RFORM |  | RFORM | T418F | CHAR | 2 | 0 | Formula key |
| ROANZ |  | ROANZ |  | QUAN | 13 | 3 | Number of variable-size items |
| FLMNG |  | FLMNG |  | QUAN | 13 | 3 | Shortfall quantity of the component in the order |
| STLTY |  | STLTY |  | CHAR | 1 | 0 | BOM category |
| STLNR |  | STNUM |  | CHAR | 8 | 0 | Bill of material |
| STLKN |  | STLKN |  | NUMC | 8 | 0 | BOM item node number |
| STPOZ |  | CIM_COUNT |  | NUMC | 8 | 0 | Internal counter |
| LTXSP |  | LTXSP | T002 | LANG | 1 | 0 | Language: The long text was stored in this language |
| POTX1 |  | POTX1 |  | CHAR | 40 | 0 | BOM Item Text (Line 1) |
| POTX2 |  | POTX2 |  | CHAR | 40 | 0 | BOM item text (line 2) |
| SANKA |  | CK_SELKZ | TCK08 | CHAR | 1 | 0 | Indicator for Relevancy to Costing |
| ALPOS |  | ALTPS |  | CHAR | 1 | 0 | Alternative item indicator |
| EWAHR |  | EWAHR |  | DEC | 3 | 0 | Usage probability in % (alternative item) |
| AUSCH |  | KAUSF |  | DEC | 5 | 2 | Component scrap in percent |
| AVOAU |  | AVOAU |  | DEC | 5 | 2 | Operation scrap |
| NETAU |  | NETAU |  | CHAR | 1 | 0 | Indicator: Net scrap |
| NLFZT |  | NLFZT |  | DEC | 3 | 0 | Lead-time offset |
| AENNR |  | AENNR | AENR | CHAR | 12 | 0 | Change Number |
| UMREZ |  | UMREZ |  | DEC | 5 | 0 | Numerator for Conversion to Base Units of Measure |
| UMREN |  | UMREN |  | DEC | 5 | 0 | Denominator for conversion to base units of measure |
| SORTF |  | SORTP |  | CHAR | 10 | 0 | Sort String |
| SBTER |  | SBTER |  | DATS | 8 | 0 | Latest requirements date |
| VERTI |  | SA_VERTL | T437V | CHAR | 4 | 0 | MRP Distribution Key |
| SCHGT |  | SCHGT |  | CHAR | 1 | 0 | Indicator: Bulk Material |
| UPSKZ |  | UPSKZ |  | CHAR | 1 | 0 | Indicator: sub-items exist |
| DBSKZ |  | DBSKZ |  | CHAR | 1 | 0 | Direct procurement indicator |
| TXTPS |  | TXTPS |  | CHAR | 1 | 0 | Item text indicator |
| DUMPS |  | DUMPS |  | CHAR | 1 | 0 | Phantom item indicator |
| BEIKZ |  | BEIKZ | T417 | CHAR | 1 | 0 | Material Provision Indicator |
| ERSKZ |  | ERSKZ | T413 | CHAR | 1 | 0 | Indicator: spare part |
| AUFST |  | AUFST |  | NUMC | 2 | 0 | Order level |
| AUFWG |  | AUFWG |  | NUMC | 2 | 0 | Order path |
| BAUST |  | BAUST |  | NUMC | 2 | 0 | Assembly order level |
| BAUWG |  | BAUWG |  | NUMC | 2 | 0 | Assembly order path |
| AUFPS |  | AUFPS |  | CHAR | 2 | 0 | Order item number |
| EBELN |  | EBELN | EKKO | CHAR | 10 | 0 | Purchasing Document Number |
| EBELP |  | EBELP | EKPO | NUMC | 5 | 0 | Item Number of Purchasing Document |
| EBELE |  | EETEN | EKET | NUMC | 4 | 0 | Delivery Schedule Line Counter |
| KNTTP |  | KNTTP | T163K | CHAR | 1 | 0 | Account Assignment Category |
| KZVBR |  | KZVBR |  | CHAR | 1 | 0 | Consumption Posting |
| PSPEL |  | PS_POSNR |  | NUMC | 8 | 0 | WBS Element |
| AUFPL |  | CO_AUFPL |  | NUMC | 10 | 0 | Routing number of operations in the order |
| PLNFL |  | PLNFOLGE |  | CHAR | 6 | 0 | Sequence |
| VORNR |  | VORNR |  | CHAR | 4 | 0 | Operation/Activity Number |
| APLZL |  | CIM_COUNT |  | NUMC | 8 | 0 | Internal counter |
| OBJNR |  | J_OBJNR | ONR00 | CHAR | 22 | 0 | Object number |
| FLGAT |  | FOLGENART | TCA07 | CHAR | 1 | 0 | Sequence category |
| GPREIS |  | PPCOMP |  | CURR | 15 | 2 | Price in component currency |
| FPREIS |  | OPREIFX |  | CURR | 15 | 2 | Fixed Price in Foreign Currency |
| PEINH |  | PEINH |  | DEC | 5 | 0 | Price Unit |
| RGEKZ |  | RGEKZ |  | CHAR | 1 | 0 | Indicator: Backflush |
| EKGRP |  | EKGRP | T024 | CHAR | 3 | 0 | Purchasing Group |
| ROKME |  | ROKME | T006 | UNIT | 3 | 0 | Unit of measure for variable-size component |
| ZUMEI |  | DZUMEI | T006 | UNIT | 3 | 0 | Unit for cutting measures |
| ZUMS1 |  | DZUMS1 |  | QUAN | 13 | 3 | Cutting measure 1 |
| ZUMS2 |  | DZUMS2 |  | QUAN | 13 | 3 | Cutting measure 2 |
| ZUMS3 |  | DZUMS3 |  | QUAN | 13 | 3 | Cutting measure 3 |
| ZUDIV |  | DZUDIV |  | NUMC | 5 | 0 | Integral divisor for cutting measures |
| VMENG |  | VMENG |  | QUAN | 15 | 3 | Confirmed quantity for availability check in SKU |
| PRREG |  | PRREG | T441R | CHAR | 2 | 0 | Checking Rule for Availability Check |
| LIFZT |  | LIFZT |  | DEC | 3 | 0 | Delivery time in days |
| CUOBJ |  | CUOBJ |  | NUMC | 18 | 0 | Configuration (internal object number) |
| KFPOS |  | KFPOS |  | CHAR | 1 | 0 | Indicator: "configurable item" |
| REVLV |  | REVLV |  | CHAR | 2 | 0 | Revision Level |
| BERKZ |  | BERKZ |  | CHAR | 1 | 0 | Material Staging Indicator for Production Supply |
| LGNUM |  | LGNUM | T300 | CHAR | 3 | 0 | Warehouse Number / Warehouse Complex |
| LGTYP |  | LGTYP | T301 | CHAR | 3 | 0 | Storage Type |
| LGPLA |  | LGPLA | LAGP | CHAR | 10 | 0 | Storage Bin |
| TBMNG |  | TBMNG |  | QUAN | 13 | 3 | Transfer requirement quantity already requested |
| NPTXTKY |  | TXTKY |  | CHAR | 12 | 0 | Internal text number (12-character) |
| KBNKZ |  | KBNKZ |  | CHAR | 1 | 0 | Kanban Indicator |
| KZKUP |  | KZKUP |  | CHAR | 1 | 0 | Indicator: co-product |
| AFPOS |  | CO_POSNR |  | NUMC | 4 | 0 | Order Item Number |
| NO_DISP |  | NO_DISP_PLUS |  | CHAR | 1 | 0 | Effective for Materials Planning |
| BDZTP |  | BDZTP |  | TIMS | 6 | 0 | Time that reservation quantity required |
| ESMNG |  | ESMNG |  | FLTP | 16 | 16 | Usage quantity per order unit of measure |
| ALPGR |  | CS_ALPGR |  | CHAR | 2 | 0 | Alternative item: group |
| ALPRF |  | CS_ALPRF |  | NUMC | 2 | 0 | Alternative item: ranking order |
| ALPST |  | CS_ALPST |  | CHAR | 1 | 0 | Alternative item: strategy |
| KZAUS |  | AUSLF |  | CHAR | 1 | 0 | Discontinuation type |
| NFEAG |  | CS_NFEAG |  | CHAR | 2 | 0 | Discontinuation group |
| NFPKZ |  | CS_KZNFP |  | CHAR | 1 | 0 | Indicator: Follow-Up Item |
| NFGRP |  | CS_NFGRP |  | CHAR | 2 | 0 | Follow-up group |
| NFUML |  | NFUML |  | DEC | 5 | 4 | NOT USED: Quantity transfer factor for follow-up material |
| ADRNR |  | CADNR |  | CHAR | 10 | 0 | Addresses: Address Number |
| CHOBJ |  | CUOBJ_CH |  | NUMC | 18 | 0 | Internal object number of the batch classification |
| SPLKZ |  | CHSPLIT |  | CHAR | 1 | 0 | Batch key |
| SPLRV |  | RSPOS |  | NUMC | 4 | 0 | Item Number of Reservation/Dependent Requirement |
| KNUMH |  | KNUMH_CH |  | CHAR | 10 | 0 | Number of condition record from batch determination |
| WEMPF |  | WEMPF |  | CHAR | 12 | 0 | Goods Recipient/Ship-To Party |
| ABLAD |  | ABLAD |  | CHAR | 25 | 0 | Unloading Point |
| HKMAT |  | HKMAT |  | CHAR | 1 | 0 | Material-related origin |
| HRKFT |  | HRKFT |  | CHAR | 4 | 0 | Origin Group as Subdivision of Cost Element |
| VORAB |  | VORABKZ |  | CHAR | 1 | 0 | Ind: Preliminary order |
| MATKL |  | MATKL | T023 | CHAR | 9 | 0 | Material Group |
| FRUNV |  | FRUNV |  | CHAR | 1 | 0 | Indicator: External procurement data incomplete |
| CLAKZ |  | CLAKZ |  | CHAR | 1 | 0 | Indicator: classification exists |
| INPOS |  | INPOS |  | CHAR | 1 | 0 | Indicator: intra material |
| WEBAZ |  | WEBAZ |  | DEC | 3 | 0 | Goods Receipt Processing Time in Days |
| LIFNR |  | LIFNR | LFA1 | CHAR | 10 | 0 | Account Number of Vendor or Creditor |
| FLGEX |  | FLGEX |  | CHAR | 1 | 0 | Indicator: External procurement |
| FUNCT |  | CY_FUNCT | TC29V | CHAR | 3 | 0 | Distribution function |
| GPREIS_2 |  | PPGXXX |  | CURR | 15 | 2 | Total Price in Local Currency |
| FPREIS_2 |  | PPFXXX |  | CURR | 15 | 2 | Fixed Price in Local Currency |
| PEINH_2 |  | PEINH |  | DEC | 5 | 0 | Price Unit |
| INFNR |  | INFNR | EINA | CHAR | 10 | 0 | Number of Purchasing Info Record |
| KZECH |  | KZECH |  | CHAR | 1 | 0 | Determination of batch entry in the production/process order |
| KZMPF |  | KZMPF |  | CHAR | 1 | 0 | Manual Maintenance of Requirement Date |
| STLAL |  | STALT |  | CHAR | 2 | 0 | Alternative BOM |
| PBDNR |  | PBDNR |  | CHAR | 10 | 0 | Requirements Plan Number |
| STVKN |  | STVKN |  | NUMC | 8 | 0 | Inherited node number of BOM item |
| KTOMA |  | KTOMA |  | CHAR | 1 | 0 | Acct entered manually |
| VRPLA |  | VRPLA |  | CHAR | 1 | 0 | Indicator: planning without final assembly |
| KZBWS |  | KZBWS |  | CHAR | 1 | 0 | Valuation of Special Stock |
| NLFZV |  | CS_NLFZV |  | DEC | 3 | 0 | Lead-time offset for operation |
| NLFMV |  | CS_NLFMV | T006 | UNIT | 3 | 0 | Unit for lead-time offset for operation |
| TECHS |  | TECHS |  | CHAR | 12 | 0 | Parameter Variant/Standard Variant |
| OBJTYPE |  | OCM_OBJ_TYPE |  | CHAR | 1 | 0 | Change indicator |
| CH_PROC |  | OCM_CH_PROC |  | CHAR | 1 | 0 | Process that has lead to the change of an object |
| FXPRU |  | CK_FIXPRKU |  | CHAR | 1 | 0 | Fixed-Price Co-Product |
| UMSOK |  | UMSOK |  | CHAR | 1 | 0 | Special Stock Indicator for Physical Stock Transfer |
| VORAB_SM |  | VORAB_SM |  | CHAR | 1 | 0 | Advance Shipment Indicator |
| FIPOS |  | FIPOS |  | CHAR | 14 | 0 | Commitment Item |
| FIPEX |  | FM_FIPEX |  | CHAR | 24 | 0 | Commitment Item |
| FISTL |  | FISTL |  | CHAR | 16 | 0 | Funds Center |
| GEBER |  | BP_GEBER |  | CHAR | 10 | 0 | Fund |
| GRANT_NBR |  | GM_GRANT_NBR |  | CHAR | 20 | 0 | Grant |
| FKBER |  | FKBER |  | CHAR | 16 | 0 | Functional Area |
| PRIO_URG |  | PRIO_URG | PURG | NUMC | 2 | 0 | Requirement Urgency |
| PRIO_REQ |  | PRIO_REQ | PREQ | NUMC | 3 | 0 | Requirement Priority |
| KBLNR |  | KBLNR |  | CHAR | 10 | 0 | Document Number for Earmarked Funds |
| KBLPOS |  | KBLPOS |  | NUMC | 3 | 0 | Earmarked Funds: Document Item |
| BUDGET_PD |  | FM_BUDGET_PERIOD |  | CHAR | 10 | 0 | FM: Budget Period |
| SC_OBJECT_ID |  | /SRMERP/OBJECT_ID |  | CHAR | 10 | 0 | Object ID - Document Number |
| SC_ITM_NO |  | /SRMERP/SC_ITM_NO |  | INT4 | 10 | 0 | Internal Shopping Cart Item Number |
| ADVCODE |  | /ISDFPS/ADVCODE | /ISDFPS/ADVCODE1 | CHAR | 2 | 0 | Advice Code |
| OIO_SPROC |  | OIO_SPROC | OIO_CM_SPROC | CHAR | 4 | 0 | Supply Process |
| OIO_HOLD |  | OIO_HOLD |  | CHAR | 1 | 0 | Indicator: Hold Delivery Onshore |
| WTY_IND |  | WTYSC_WTY_INDICATOR |  | CHAR | 1 | 0 | Warranty indicator |
| R_PART_INDICATOR |  | WTYSC_RETURN_PART_INDICATOR |  | CHAR | 1 | 0 | Return Part Indicator |
| WTYSC_CLMITEM |  | WTYSC_CLMITEM |  | CHAR | 16 | 0 | Claim item number |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| ADVCODE | RESB | MANDT | /ISDFPS/ADVCODE1 | MANDT |
| ADVCODE | RESB | ADVCODE | /ISDFPS/ADVCODE1 | ADVCODE |
| AENNR | RESB | MANDT | AENR | MANDT |
| AENNR | RESB | AENNR | AENR | AENNR |
| AUFNR | RESB | MANDT | AUFK | MANDT |
| AUFNR | RESB | AUFNR | AUFK | AUFNR |
| BAUGR | RESB | BAUGR | MARA | MATNR |
| BAUGR | RESB | MANDT | MARA | MANDT |
| BEIKZ | RESB | MANDT | T417 | MANDT |
| BEIKZ | RESB | BEIKZ | T417 | BEIKZ |
| BNFPO | RESB | MANDT | EBAN | MANDT |
| BNFPO | RESB | BANFN | EBAN | BANFN |
| BNFPO | RESB | BNFPO | EBAN | BNFPO |
| BWART | RESB | MANDT | T156 | MANDT |
| BWART | RESB | BWART | T156 | BWART |
| CHARG | RESB | MANDT | MCHA | MANDT |
| CHARG | RESB | MATNR | MCHA | MATNR |
| CHARG | RESB | WERKS | MCHA | WERKS |
| CHARG | RESB | CHARG | MCHA | CHARG |
| EBELE | RESB | MANDT | EKET | MANDT |
| EBELE | RESB | EBELN | EKET | EBELN |
| EBELE | RESB | EBELP | EKET | EBELP |
| EBELE | RESB | EBELE | EKET | ETENR |
| EBELN | RESB | EBELN | EKKO | EBELN |
| EBELN | RESB | MANDT | EKKO | MANDT |
| EBELP | RESB | MANDT | EKPO | MANDT |
| EBELP | RESB | EBELN | EKPO | EBELN |
| EBELP | RESB | EBELP | EKPO | EBELP |
| EKGRP | RESB | EKGRP | T024 | EKGRP |
| EKGRP | RESB | MANDT | T024 | MANDT |
| ERFME | RESB | MANDT | T006 | MANDT |
| ERFME | RESB | ERFME | T006 | MSEHI |
| ERSKZ | RESB | MANDT | T413 | MANDT |
| ERSKZ | RESB | ERSKZ | T413 | ERSKZ |
| FLGAT | RESB | FLGAT | TCA07 | FLGAT |
| FUNCT | RESB | MANDT | TC29V | MANDT |
| FUNCT | RESB | FUNCT | TC29V | FUNCT |
| GSBER | RESB | MANDT | TGSB | MANDT |
| GSBER | RESB | GSBER | TGSB | GSBER |
| INFNR | RESB | MANDT | EINA | MANDT |
| INFNR | RESB | INFNR | EINA | INFNR |
| KDAUF | RESB | MANDT | VBUK | MANDT |
| KDAUF | RESB | KDAUF | VBUK | VBELN |
| KNTTP | RESB | MANDT | T163K | MANDT |
| KNTTP | RESB | KNTTP | T163K | KNTTP |
| LGNUM | RESB | MANDT | T300 | MANDT |
| LGNUM | RESB | LGNUM | T300 | LGNUM |
| LGORT | RESB | MANDT | T001L | MANDT |
| LGORT | RESB | WERKS | T001L | WERKS |
| LGORT | RESB | LGORT | T001L | LGORT |
| LGPLA | RESB | LGTYP | LAGP | LGTYP |
| LGPLA | RESB | LGPLA | LAGP | LGPLA |
| LGPLA | RESB | MANDT | LAGP | MANDT |
| LGPLA | RESB | LGNUM | LAGP | LGNUM |
| LGTYP | RESB | LGTYP | T301 | LGTYP |
| LGTYP | RESB | MANDT | T301 | MANDT |
| LGTYP | RESB | LGNUM | T301 | LGNUM |
| LIFNR | RESB | MANDT | LFA1 | MANDT |
| LIFNR | RESB | LIFNR | LFA1 | LIFNR |
| LTXSP | RESB | LTXSP | T002 | SPRAS |
| MANDT | RESB | MANDT | T000 | MANDT |
| MATKL | RESB | MANDT | T023 | MANDT |
| MATKL | RESB | MATKL | T023 | MATKL |
| MATNR | RESB | MANDT | MARA | MANDT |
| MATNR | RESB | MATNR | MARA | MATNR |
| MEINS | RESB | MANDT | T006 | MANDT |
| MEINS | RESB | MEINS | T006 | MSEHI |
| NLFMV | RESB | MANDT | T006 | MANDT |
| NLFMV | RESB | NLFMV | T006 | MSEHI |
| NOMAT | RESB | MANDT | MARA | MANDT |
| NOMAT | RESB | NOMAT | MARA | MATNR |
| OBJNR | RESB | MANDT | ONR00 | MANDT |
| OBJNR | RESB | OBJNR | ONR00 | OBJNR |
| OIO_SPROC | SYST | MANDT | OIO_CM_SPROC | MANDT |
| OIO_SPROC | RESB | OIO_SPROC | OIO_CM_SPROC | SPROC |
| PLNUM | RESB | MANDT | PLAF | MANDT |
| PLNUM | RESB | PLNUM | PLAF | PLNUM |
| POSTP | RESB | MANDT | T418 | MANDT |
| POSTP | RESB | POSTP | T418 | POSTP |
| PRIO_REQ | RESB | PRIO_REQ | PREQ | PRIO_REQ |
| PRIO_REQ | RESB | MANDT | PREQ | MANDT |
| PRIO_URG | RESB | MANDT | PURG | MANDT |
| PRIO_URG | RESB | PRIO_URG | PURG | PRIO_URG |
| PRREG | RESB | MANDT | T441R | MANDT |
| PRREG | RESB | PRREG | T441R | PRREG |
| RFORM | RESB | MANDT | T418F | MANDT |
| RFORM | RESB | RFORM | T418F | RFORM |
| ROKME | RESB | MANDT | T006 | MANDT |
| ROKME | RESB | ROKME | T006 | MSEHI |
| ROMEI | RESB | MANDT | T006 | MANDT |
| ROMEI | RESB | ROMEI | T006 | MSEHI |
| SANKA | RESB | MANDT | TCK08 | MANDT |
| SANKA | RESB | SANKA | TCK08 | SELKZ |
| SERNR | RESB | MANDT | SNUM | MANDT |
| SERNR | RESB | SERNR | SNUM | SERNR |
| SOBKZ | RESB | MANDT | T148 | MANDT |
| SOBKZ | RESB | SOBKZ | T148 | SOBKZ |
| UMLGO | RESB | UMLGO | T001L | LGORT |
| UMLGO | RESB | MANDT | T001L | MANDT |
| UMLGO | RESB | UMWRK | T001L | WERKS |
| UMWRK | RESB | MANDT | T001W | MANDT |
| UMWRK | RESB | UMWRK | T001W | WERKS |
| VERTI | RESB | WERKS | T437V | WERKS |
| VERTI | RESB | VERTI | T437V | VERTL |
| VERTI | RESB | MANDT | T437V | MANDT |
| WAERS | RESB | MANDT | TCURC | MANDT |
| WAERS | RESB | WAERS | TCURC | WAERS |
| WERKS | RESB | MANDT | T001W | MANDT |
| WERKS | RESB | WERKS | T001W | WERKS |
| ZUMEI | RESB | MANDT | T006 | MANDT |
| ZUMEI | RESB | ZUMEI | T006 | MSEHI |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/resb.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
