---
table_name: COEP
module: CO
short_description: "CO Object: Line Items (by Period)"
source_url: https://leanx.eu/en/sap/table/coep.html
scraped_date: 2026-07-27
field_count: 83
key_field_count: 4
fk_relationship_count: 70
---

# COEP — CO Object: Line Items (by Period)

## Overview
COEP (CO Object: Line Items (by Period)) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link COEP to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| KOKRS | Y | KOKRS | TKA01 | CHAR | 4 | 0 | Controlling Area |
| BELNR | Y | CO_BELNR | COBK | CHAR | 10 | 0 | Document Number |
| BUZEI | Y | CO_BUZEI |  | NUMC | 3 | 0 | Posting row |
| PERIO |  | CO_PERIO |  | NUMC | 3 | 0 | Period |
| WTGBTR |  | WTGXXX |  | CURR | 15 | 2 | Total Value in Transaction Currency |
| WOGBTR |  | WOGXXX |  | CURR | 15 | 2 | Total Value in Object Currency |
| WKGBTR |  | WKGXXX |  | CURR | 15 | 2 | Total Value in Controlling Area Currency |
| WKFBTR |  | WKFXXX |  | CURR | 15 | 2 | Fixed Value in Controlling Area Currency |
| PAGBTR |  | PAGXXX |  | CURR | 15 | 2 | Total Price Variance in CO Area Currency |
| PAFBTR |  | PAFXXX |  | CURR | 15 | 2 | Fixed Price Variance in CO Area Currency |
| MEGBTR |  | MEGXXX |  | QUAN | 15 | 3 | Total Quantity |
| MEFBTR |  | MEFXXX |  | QUAN | 15 | 3 | Fixed Quantity |
| MBGBTR |  | MBGXXX |  | QUAN | 15 | 3 | Total quantity entered |
| MBFBTR |  | MBFXXX |  | QUAN | 15 | 3 | Fixed quantity entered |
| LEDNR |  | LEDNR |  | CHAR | 2 | 0 | Ledger for Controlling objects |
| OBJNR |  | J_OBJNR | ONR00 | CHAR | 22 | 0 | Object number |
| GJAHR |  | GJAHR |  | NUMC | 4 | 0 | Fiscal Year |
| WRTTP |  | CO_WRTTP |  | CHAR | 2 | 0 | Value Type |
| VERSN |  | VERSN | TKA09 | CHAR | 3 | 0 | Version |
| KSTAR |  | KSTAR | CSKA | CHAR | 10 | 0 | Cost Element |
| HRKFT |  | CO_SUBKEY | COKEY | CHAR | 14 | 0 | CO key subnumber |
| VRGNG |  | CO_VORGANG | TJ01 | CHAR | 4 | 0 | CO Business Transaction |
| PAROB |  | PAROB | ONR00 | CHAR | 22 | 0 | Partner Object |
| PAROB1 |  | PAROB1 | ONR00 | CHAR | 22 | 0 | Partner object (always filled) |
| USPOB |  | USPOB | ONR00 | CHAR | 22 | 0 | Source Object (Cost Center/Activity Type) |
| VBUND |  | RASSC | T880 | CHAR | 6 | 0 | Company ID of trading partner |
| PARGB |  | PARGB | TGSB | CHAR | 4 | 0 | Trading partner's business area |
| BEKNZ |  | BEKNZ |  | CHAR | 1 | 0 | Debit/credit indicator |
| TWAER |  | TWAER | TCURC | CUKY | 5 | 0 | Transaction Currency |
| OWAER |  | OWAER | TCURC | CUKY | 5 | 0 | Currency Key |
| MEINH |  | CO_MEINH | T006 | UNIT | 3 | 0 | Unit of Measure |
| MEINB |  | MEINB | T006 | UNIT | 3 | 0 | Posted Unit of Measure |
| MVFLG |  | CO_MVFLG |  | CHAR | 1 | 0 | Quantity Complete/Incomplete |
| SGTXT |  | CO_SGTXT |  | CHAR | 50 | 0 | Segment text |
| REFBZ |  | CO_REFBZ |  | NUMC | 3 | 0 | Posting row of reference document |
| ZLENR |  | DZLENR |  | NUMC | 3 | 0 | Document Item Number |
| BW_REFBZ |  | BW_REFBZ |  | NUMC | 3 | 0 | Posting Row in Operative Version |
| GKONT |  | GKONT |  | CHAR | 10 | 0 | Offsetting Account Number |
| GKOAR |  | GKOAR |  | CHAR | 1 | 0 | Offsetting Account Type |
| WERKS |  | WERKS_D | T001W | CHAR | 4 | 0 | Plant |
| MATNR |  | MATNR | MARA | CHAR | 18 | 0 | Material Number |
| RBEST |  | CO_RBEST |  | NUMC | 3 | 0 | Category of Reference Purchase Order |
| EBELN |  | EBELN |  | CHAR | 10 | 0 | Purchasing Document Number |
| EBELP |  | EBELP |  | NUMC | 5 | 0 | Item Number of Purchasing Document |
| ZEKKN |  | DZEKKN |  | NUMC | 2 | 0 | Sequential Number of Account Assignment |
| ERLKZ |  | KBLERLKZ |  | CHAR | 1 | 0 | Completion indicator for line item |
| PERNR |  | PERNR_D |  | NUMC | 8 | 0 | Personnel Number |
| BTRKL |  | CO_BTRKL |  | NUMC | 2 | 0 | Amount Class for Value in Controlling Area Currency |
| OBJNR_N1 |  | OBJNR_N1 | ONR00 | CHAR | 22 | 0 | Auxiliary account assignment 1 |
| OBJNR_N2 |  | OBJNR_N2 | ONR00 | CHAR | 22 | 0 | Auxiliary account assignment 2 |
| OBJNR_N3 |  | OBJNR_N3 | ONR00 | CHAR | 22 | 0 | Auxiliary account assignment 3 |
| PAOBJNR |  | RKEOBJNR |  | NUMC | 10 | 0 | Profitability Segment Number (CO-PA) |
| BELTP |  | BP_INOUT |  | NUMC | 1 | 0 | Debit type |
| BUKRS |  | BUKRS | T001 | CHAR | 4 | 0 | Company Code |
| GSBER |  | GSBER | TGSB | CHAR | 4 | 0 | Business Area |
| FKBER |  | FKBER | TFKB | CHAR | 16 | 0 | Functional Area |
| SCOPE |  | SCOPE_CV |  | CHAR | 2 | 0 | Object Class |
| LOGSYSO |  | LOGSYSO | TBDLS | CHAR | 10 | 0 | Logical system of object |
| PKSTAR |  | PKSTAR |  | CHAR | 10 | 0 | Cost element of partner |
| PBUKRS |  | PBUKRS | T001 | CHAR | 4 | 0 | Company code of partner |
| PFKBER |  | SFKBER | TFKB | CHAR | 16 | 0 | Partner Functional Area |
| PSCOPE |  | PSCOPE_CV |  | CHAR | 2 | 0 | Partner object class |
| LOGSYSP |  | LOGSYSP | TBDLS | CHAR | 10 | 0 | Logical system of partner object |
| DABRZ |  | DABRBEZ |  | DATS | 8 | 0 | Reference Date for Settlement |
| BWSTRAT |  | BWSTRAT |  | CHAR | 1 | 0 | Strategy for Determining an Allocation Price |
| OBJNR_HK |  | OBJNR_HK |  | CHAR | 22 | 0 | Object Number of Origin Object |
| TIMESTMP |  | RKE_HZSTMP |  | DEC | 16 | 0 | Time created (Greenwich Meantime) |
| QMNUM |  | QMNUM |  | CHAR | 12 | 0 | Notification No |
| GEBER |  | FM_FUND |  | CHAR | 10 | 0 | Fund |
| PGEBER |  | FM_PFUND |  | CHAR | 10 | 0 | Partner Fund |
| GRANT_NBR |  | GM_GRANT_NBR |  | CHAR | 20 | 0 | Grant |
| PGRANT_NBR |  | GM_GRANT_PARTNER |  | CHAR | 20 | 0 | Partner Grant |
| REFBZ_FI |  | REFBZ_FI |  | NUMC | 3 | 0 | Posting Item of FI Reference Document |
| SEGMENT |  | FB_SEGMENT | FAGL_SEGM | CHAR | 10 | 0 | Segment for Segmental Reporting |
| PSEGMENT |  | FB_PSEGMENT | FAGL_SEGM | CHAR | 10 | 0 | Partner Segment for Segmental Reporting |
| BUDGET_PD |  | FM_BUDGET_PERIOD |  | CHAR | 10 | 0 | FM: Budget Period |
| PBUDGET_PD |  | FM_PBUDGET_PERIOD |  | CHAR | 10 | 0 | FM: Partner Budget Period |
| PRODPER |  | PRODPER |  | NUMC | 6 | 0 | Production Month for JVA in CO |
| Z_PRS_OFFSHORE |  | Z_PRS_OFFSHORE |  | CHAR | 1 | 0 | Professional Services: Delivery Type |
| Z_PRS_BILL_FLAG |  | Z_PRS_BILLABLE_FLAG |  | CHAR | 1 | 0 | Professional Services: Billable/Non-Billable |
| Z_PRS_COUNTRY |  | LAND1 |  | CHAR | 3 | 0 | Country Key |
| Z_PRS_CHARGELEVL |  | Z_PRS_CHARGELEVEL |  | CHAR | 2 | 0 | Professional Services: Charge Level |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| BELNR | COEP | MANDT | COBK | MANDT |
| BELNR | COEP | KOKRS | COBK | KOKRS |
| BELNR | COEP | BELNR | COBK | BELNR |
| BUKRS | COEP | MANDT | T001 | MANDT |
| BUKRS | COEP | BUKRS | T001 | BUKRS |
| FKBER | COEP | MANDT | TFKB | MANDT |
| FKBER | COEP | FKBER | TFKB | FKBER |
| GSBER | COEP | MANDT | TGSB | MANDT |
| GSBER | COEP | GSBER | TGSB | GSBER |
| HRKFT | COEP | MANDT | COKEY | MANDT |
| HRKFT | COEP | HRKFT | COKEY | HRKFT |
| KOKRS | COEP | MANDT | TKA01 | MANDT |
| KOKRS | COEP | KOKRS | TKA01 | KOKRS |
| KSTAR | * |  | CSKA | KTOPL |
| KSTAR | COEP | KSTAR | CSKA | KSTAR |
| KSTAR | SYST | MANDT | CSKA | MANDT |
| LOGSYSO | COEP | LOGSYSO | TBDLS | LOGSYS |
| LOGSYSP | COEP | LOGSYSP | TBDLS | LOGSYS |
| MANDT | COEP | MANDT | T000 | MANDT |
| MATNR | COEP | MANDT | MARA | MANDT |
| MATNR | COEP | MATNR | MARA | MATNR |
| MEINB | COEP | MANDT | T006 | MANDT |
| MEINB | COEP | MEINB | T006 | MSEHI |
| MEINH | COEP | MANDT | T006 | MANDT |
| MEINH | COEP | MEINH | T006 | MSEHI |
| OBJNR | COEP | MANDT | ONR00 | MANDT |
| OBJNR | COEP | OBJNR | ONR00 | OBJNR |
| OBJNR_N1 | COEP | MANDT | ONR00 | MANDT |
| OBJNR_N1 | COEP | OBJNR_N1 | ONR00 | OBJNR |
| OBJNR_N2 | COEP | MANDT | ONR00 | MANDT |
| OBJNR_N2 | COEP | OBJNR_N2 | ONR00 | OBJNR |
| OBJNR_N3 | COEP | MANDT | ONR00 | MANDT |
| OBJNR_N3 | COEP | OBJNR_N3 | ONR00 | OBJNR |
| OWAER | COEP | MANDT | TCURC | MANDT |
| OWAER | COEP | OWAER | TCURC | WAERS |
| PARGB | COEP | MANDT | TGSB | MANDT |
| PARGB | COEP | PARGB | TGSB | GSBER |
| PAROB | COEP | MANDT | ONR00 | MANDT |
| PAROB | COEP | PAROB | ONR00 | OBJNR |
| PAROB1 | COEP | MANDT | ONR00 | MANDT |
| PAROB1 | COEP | PAROB1 | ONR00 | OBJNR |
| PBUKRS | COEP | PBUKRS | T001 | BUKRS |
| PBUKRS | COEP | MANDT | T001 | MANDT |
| PFKBER | COEP | MANDT | TFKB | MANDT |
| PFKBER | COEP | PFKBER | TFKB | FKBER |
| PSEGMENT | SYST | MANDT | FAGL_SEGM | MANDT |
| PSEGMENT | COEP | PSEGMENT | FAGL_SEGM | SEGMENT |
| SEGMENT | COEP | SEGMENT | FAGL_SEGM | SEGMENT |
| SEGMENT | SYST | MANDT | FAGL_SEGM | MANDT |
| TWAER | COEP | MANDT | TCURC | MANDT |
| TWAER | COEP | TWAER | TCURC | WAERS |
| USPOB | COEP | USPOB | ONR00 | OBJNR |
| USPOB | COEP | MANDT | ONR00 | MANDT |
| VBUND | COEP | VBUND | T880 | RCOMP |
| VBUND | COEP | MANDT | T880 | MANDT |
| VERSN | COEP | MANDT | TKA09 | MANDT |
| VERSN | COEP | KOKRS | TKA09 | KOKRS |
| VERSN | COEP | VERSN | TKA09 | VERSN |
| VRGNG | COEP | VRGNG | TJ01 | VRGNG |
| WERKS | COEP | MANDT | T001W | MANDT |
| WERKS | COEP | WERKS | T001W | WERKS |
| ZZREGION | SYST | MANDT | ZREG | MANDT |
| ZZREGION | COEP | ZZREGION | ZREG | ZZREGION |
| ZZSPREG | SYST | MANDT | ZZSPREG | MANDT |
| ZZSPREG | COEP | ZZSPREG | ZZSPREG | ZZSPREG |
| ZZSTATE | SYST | MANDT | T005S | MANDT |
| ZZSTATE | * |  | T005S | LAND1 |
| ZZSTATE | COEP | ZZSTATE | T005S | BLAND |
| ZZUSERFLD1 | SYST | MANDT | ZFU1 | MANDT |
| ZZUSERFLD1 | COEP | ZZUSERFLD1 | ZFU1 | ZZUSERFLD1 |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/coep.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
