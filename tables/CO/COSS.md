---
table_name: COSS
module: CO
short_description: "CO Object: Cost Totals for Internal Postings"
source_url: https://leanx.eu/en/sap/table/coss.html
scraped_date: 2026-07-27
field_count: 167
key_field_count: 14
fk_relationship_count: 19
---

# COSS — CO Object: Cost Totals for Internal Postings

## Overview
COSS (CO Object: Cost Totals for Internal Postings) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link COSS to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| LEDNR | Y | LEDNR |  | CHAR | 2 | 0 | Ledger for Controlling objects |
| OBJNR | Y | J_OBJNR | ONR00 | CHAR | 22 | 0 | Object number |
| GJAHR | Y | GJAHR |  | NUMC | 4 | 0 | Fiscal Year |
| WRTTP | Y | CO_WRTTP |  | CHAR | 2 | 0 | Value Type |
| VERSN | Y | VERSN | TKA09 | CHAR | 3 | 0 | Version |
| KSTAR | Y | KSTAR | CSKA | CHAR | 10 | 0 | Cost Element |
| HRKFT | Y | CO_SUBKEY |  | CHAR | 14 | 0 | CO key subnumber |
| VRGNG | Y | CO_VORGANG |  | CHAR | 4 | 0 | CO Business Transaction |
| PAROB | Y | PAROB | ONR00 | CHAR | 22 | 0 | Partner Object |
| USPOB | Y | USPOB | ONR00 | CHAR | 22 | 0 | Source Object (Cost Center/Activity Type) |
| BEKNZ | Y | BEKNZ |  | CHAR | 1 | 0 | Debit/credit indicator |
| TWAER | Y | TWAER | TCURC | CUKY | 5 | 0 | Transaction Currency |
| PERBL | Y | PERBL |  | NUMC | 3 | 0 | Period block |
| MEINH |  | CO_MEINH | T006 | UNIT | 3 | 0 | Unit of Measure |
| WTG001 |  | WTGXXX |  | CURR | 15 | 2 | Total Value in Transaction Currency |
| WTG002 |  | WTGXXX |  | CURR | 15 | 2 | Total Value in Transaction Currency |
| WTG003 |  | WTGXXX |  | CURR | 15 | 2 | Total Value in Transaction Currency |
| WTG004 |  | WTGXXX |  | CURR | 15 | 2 | Total Value in Transaction Currency |
| WTG005 |  | WTGXXX |  | CURR | 15 | 2 | Total Value in Transaction Currency |
| WTG006 |  | WTGXXX |  | CURR | 15 | 2 | Total Value in Transaction Currency |
| WTG007 |  | WTGXXX |  | CURR | 15 | 2 | Total Value in Transaction Currency |
| WTG008 |  | WTGXXX |  | CURR | 15 | 2 | Total Value in Transaction Currency |
| WTG009 |  | WTGXXX |  | CURR | 15 | 2 | Total Value in Transaction Currency |
| WTG010 |  | WTGXXX |  | CURR | 15 | 2 | Total Value in Transaction Currency |
| WTG011 |  | WTGXXX |  | CURR | 15 | 2 | Total Value in Transaction Currency |
| WTG012 |  | WTGXXX |  | CURR | 15 | 2 | Total Value in Transaction Currency |
| WTG013 |  | WTGXXX |  | CURR | 15 | 2 | Total Value in Transaction Currency |
| WTG014 |  | WTGXXX |  | CURR | 15 | 2 | Total Value in Transaction Currency |
| WTG015 |  | WTGXXX |  | CURR | 15 | 2 | Total Value in Transaction Currency |
| WTG016 |  | WTGXXX |  | CURR | 15 | 2 | Total Value in Transaction Currency |
| WOG001 |  | WOGXXX |  | CURR | 15 | 2 | Total Value in Object Currency |
| WOG002 |  | WOGXXX |  | CURR | 15 | 2 | Total Value in Object Currency |
| WOG003 |  | WOGXXX |  | CURR | 15 | 2 | Total Value in Object Currency |
| WOG004 |  | WOGXXX |  | CURR | 15 | 2 | Total Value in Object Currency |
| WOG005 |  | WOGXXX |  | CURR | 15 | 2 | Total Value in Object Currency |
| WOG006 |  | WOGXXX |  | CURR | 15 | 2 | Total Value in Object Currency |
| WOG007 |  | WOGXXX |  | CURR | 15 | 2 | Total Value in Object Currency |
| WOG008 |  | WOGXXX |  | CURR | 15 | 2 | Total Value in Object Currency |
| WOG009 |  | WOGXXX |  | CURR | 15 | 2 | Total Value in Object Currency |
| WOG010 |  | WOGXXX |  | CURR | 15 | 2 | Total Value in Object Currency |
| WOG011 |  | WOGXXX |  | CURR | 15 | 2 | Total Value in Object Currency |
| WOG012 |  | WOGXXX |  | CURR | 15 | 2 | Total Value in Object Currency |
| WOG013 |  | WOGXXX |  | CURR | 15 | 2 | Total Value in Object Currency |
| WOG014 |  | WOGXXX |  | CURR | 15 | 2 | Total Value in Object Currency |
| WOG015 |  | WOGXXX |  | CURR | 15 | 2 | Total Value in Object Currency |
| WOG016 |  | WOGXXX |  | CURR | 15 | 2 | Total Value in Object Currency |
| WKG001 |  | WKGXXX |  | CURR | 15 | 2 | Total Value in Controlling Area Currency |
| WKG002 |  | WKGXXX |  | CURR | 15 | 2 | Total Value in Controlling Area Currency |
| WKG003 |  | WKGXXX |  | CURR | 15 | 2 | Total Value in Controlling Area Currency |
| WKG004 |  | WKGXXX |  | CURR | 15 | 2 | Total Value in Controlling Area Currency |
| WKG005 |  | WKGXXX |  | CURR | 15 | 2 | Total Value in Controlling Area Currency |
| WKG006 |  | WKGXXX |  | CURR | 15 | 2 | Total Value in Controlling Area Currency |
| WKG007 |  | WKGXXX |  | CURR | 15 | 2 | Total Value in Controlling Area Currency |
| WKG008 |  | WKGXXX |  | CURR | 15 | 2 | Total Value in Controlling Area Currency |
| WKG009 |  | WKGXXX |  | CURR | 15 | 2 | Total Value in Controlling Area Currency |
| WKG010 |  | WKGXXX |  | CURR | 15 | 2 | Total Value in Controlling Area Currency |
| WKG011 |  | WKGXXX |  | CURR | 15 | 2 | Total Value in Controlling Area Currency |
| WKG012 |  | WKGXXX |  | CURR | 15 | 2 | Total Value in Controlling Area Currency |
| WKG013 |  | WKGXXX |  | CURR | 15 | 2 | Total Value in Controlling Area Currency |
| WKG014 |  | WKGXXX |  | CURR | 15 | 2 | Total Value in Controlling Area Currency |
| WKG015 |  | WKGXXX |  | CURR | 15 | 2 | Total Value in Controlling Area Currency |
| WKG016 |  | WKGXXX |  | CURR | 15 | 2 | Total Value in Controlling Area Currency |
| WKF001 |  | WKFXXX |  | CURR | 15 | 2 | Fixed Value in Controlling Area Currency |
| WKF002 |  | WKFXXX |  | CURR | 15 | 2 | Fixed Value in Controlling Area Currency |
| WKF003 |  | WKFXXX |  | CURR | 15 | 2 | Fixed Value in Controlling Area Currency |
| WKF004 |  | WKFXXX |  | CURR | 15 | 2 | Fixed Value in Controlling Area Currency |
| WKF005 |  | WKFXXX |  | CURR | 15 | 2 | Fixed Value in Controlling Area Currency |
| WKF006 |  | WKFXXX |  | CURR | 15 | 2 | Fixed Value in Controlling Area Currency |
| WKF007 |  | WKFXXX |  | CURR | 15 | 2 | Fixed Value in Controlling Area Currency |
| WKF008 |  | WKFXXX |  | CURR | 15 | 2 | Fixed Value in Controlling Area Currency |
| WKF009 |  | WKFXXX |  | CURR | 15 | 2 | Fixed Value in Controlling Area Currency |
| WKF010 |  | WKFXXX |  | CURR | 15 | 2 | Fixed Value in Controlling Area Currency |
| WKF011 |  | WKFXXX |  | CURR | 15 | 2 | Fixed Value in Controlling Area Currency |
| WKF012 |  | WKFXXX |  | CURR | 15 | 2 | Fixed Value in Controlling Area Currency |
| WKF013 |  | WKFXXX |  | CURR | 15 | 2 | Fixed Value in Controlling Area Currency |
| WKF014 |  | WKFXXX |  | CURR | 15 | 2 | Fixed Value in Controlling Area Currency |
| WKF015 |  | WKFXXX |  | CURR | 15 | 2 | Fixed Value in Controlling Area Currency |
| WKF016 |  | WKFXXX |  | CURR | 15 | 2 | Fixed Value in Controlling Area Currency |
| PAG001 |  | PAGXXX |  | CURR | 15 | 2 | Total Price Variance in CO Area Currency |
| PAG002 |  | PAGXXX |  | CURR | 15 | 2 | Total Price Variance in CO Area Currency |
| PAG003 |  | PAGXXX |  | CURR | 15 | 2 | Total Price Variance in CO Area Currency |
| PAG004 |  | PAGXXX |  | CURR | 15 | 2 | Total Price Variance in CO Area Currency |
| PAG005 |  | PAGXXX |  | CURR | 15 | 2 | Total Price Variance in CO Area Currency |
| PAG006 |  | PAGXXX |  | CURR | 15 | 2 | Total Price Variance in CO Area Currency |
| PAG007 |  | PAGXXX |  | CURR | 15 | 2 | Total Price Variance in CO Area Currency |
| PAG008 |  | PAGXXX |  | CURR | 15 | 2 | Total Price Variance in CO Area Currency |
| PAG009 |  | PAGXXX |  | CURR | 15 | 2 | Total Price Variance in CO Area Currency |
| PAG010 |  | PAGXXX |  | CURR | 15 | 2 | Total Price Variance in CO Area Currency |
| PAG011 |  | PAGXXX |  | CURR | 15 | 2 | Total Price Variance in CO Area Currency |
| PAG012 |  | PAGXXX |  | CURR | 15 | 2 | Total Price Variance in CO Area Currency |
| PAG013 |  | PAGXXX |  | CURR | 15 | 2 | Total Price Variance in CO Area Currency |
| PAG014 |  | PAGXXX |  | CURR | 15 | 2 | Total Price Variance in CO Area Currency |
| PAG015 |  | PAGXXX |  | CURR | 15 | 2 | Total Price Variance in CO Area Currency |
| PAG016 |  | PAGXXX |  | CURR | 15 | 2 | Total Price Variance in CO Area Currency |
| PAF001 |  | PAFXXX |  | CURR | 15 | 2 | Fixed Price Variance in CO Area Currency |
| PAF002 |  | PAFXXX |  | CURR | 15 | 2 | Fixed Price Variance in CO Area Currency |
| PAF003 |  | PAFXXX |  | CURR | 15 | 2 | Fixed Price Variance in CO Area Currency |
| PAF004 |  | PAFXXX |  | CURR | 15 | 2 | Fixed Price Variance in CO Area Currency |
| PAF005 |  | PAFXXX |  | CURR | 15 | 2 | Fixed Price Variance in CO Area Currency |
| PAF006 |  | PAFXXX |  | CURR | 15 | 2 | Fixed Price Variance in CO Area Currency |
| PAF007 |  | PAFXXX |  | CURR | 15 | 2 | Fixed Price Variance in CO Area Currency |
| PAF008 |  | PAFXXX |  | CURR | 15 | 2 | Fixed Price Variance in CO Area Currency |
| PAF009 |  | PAFXXX |  | CURR | 15 | 2 | Fixed Price Variance in CO Area Currency |
| PAF010 |  | PAFXXX |  | CURR | 15 | 2 | Fixed Price Variance in CO Area Currency |
| PAF011 |  | PAFXXX |  | CURR | 15 | 2 | Fixed Price Variance in CO Area Currency |
| PAF012 |  | PAFXXX |  | CURR | 15 | 2 | Fixed Price Variance in CO Area Currency |
| PAF013 |  | PAFXXX |  | CURR | 15 | 2 | Fixed Price Variance in CO Area Currency |
| PAF014 |  | PAFXXX |  | CURR | 15 | 2 | Fixed Price Variance in CO Area Currency |
| PAF015 |  | PAFXXX |  | CURR | 15 | 2 | Fixed Price Variance in CO Area Currency |
| PAF016 |  | PAFXXX |  | CURR | 15 | 2 | Fixed Price Variance in CO Area Currency |
| MEG001 |  | MEGXXX |  | QUAN | 15 | 3 | Total Quantity |
| MEG002 |  | MEGXXX |  | QUAN | 15 | 3 | Total Quantity |
| MEG003 |  | MEGXXX |  | QUAN | 15 | 3 | Total Quantity |
| MEG004 |  | MEGXXX |  | QUAN | 15 | 3 | Total Quantity |
| MEG005 |  | MEGXXX |  | QUAN | 15 | 3 | Total Quantity |
| MEG006 |  | MEGXXX |  | QUAN | 15 | 3 | Total Quantity |
| MEG007 |  | MEGXXX |  | QUAN | 15 | 3 | Total Quantity |
| MEG008 |  | MEGXXX |  | QUAN | 15 | 3 | Total Quantity |
| MEG009 |  | MEGXXX |  | QUAN | 15 | 3 | Total Quantity |
| MEG010 |  | MEGXXX |  | QUAN | 15 | 3 | Total Quantity |
| MEG011 |  | MEGXXX |  | QUAN | 15 | 3 | Total Quantity |
| MEG012 |  | MEGXXX |  | QUAN | 15 | 3 | Total Quantity |
| MEG013 |  | MEGXXX |  | QUAN | 15 | 3 | Total Quantity |
| MEG014 |  | MEGXXX |  | QUAN | 15 | 3 | Total Quantity |
| MEG015 |  | MEGXXX |  | QUAN | 15 | 3 | Total Quantity |
| MEG016 |  | MEGXXX |  | QUAN | 15 | 3 | Total Quantity |
| MEF001 |  | MEFXXX |  | QUAN | 15 | 3 | Fixed Quantity |
| MEF002 |  | MEFXXX |  | QUAN | 15 | 3 | Fixed Quantity |
| MEF003 |  | MEFXXX |  | QUAN | 15 | 3 | Fixed Quantity |
| MEF004 |  | MEFXXX |  | QUAN | 15 | 3 | Fixed Quantity |
| MEF005 |  | MEFXXX |  | QUAN | 15 | 3 | Fixed Quantity |
| MEF006 |  | MEFXXX |  | QUAN | 15 | 3 | Fixed Quantity |
| MEF007 |  | MEFXXX |  | QUAN | 15 | 3 | Fixed Quantity |
| MEF008 |  | MEFXXX |  | QUAN | 15 | 3 | Fixed Quantity |
| MEF009 |  | MEFXXX |  | QUAN | 15 | 3 | Fixed Quantity |
| MEF010 |  | MEFXXX |  | QUAN | 15 | 3 | Fixed Quantity |
| MEF011 |  | MEFXXX |  | QUAN | 15 | 3 | Fixed Quantity |
| MEF012 |  | MEFXXX |  | QUAN | 15 | 3 | Fixed Quantity |
| MEF013 |  | MEFXXX |  | QUAN | 15 | 3 | Fixed Quantity |
| MEF014 |  | MEFXXX |  | QUAN | 15 | 3 | Fixed Quantity |
| MEF015 |  | MEFXXX |  | QUAN | 15 | 3 | Fixed Quantity |
| MEF016 |  | MEFXXX |  | QUAN | 15 | 3 | Fixed Quantity |
| MUV001 |  | MUVXX |  | CHAR | 1 | 0 | Quantities Incomplete |
| MUV002 |  | MUVXX |  | CHAR | 1 | 0 | Quantities Incomplete |
| MUV003 |  | MUVXX |  | CHAR | 1 | 0 | Quantities Incomplete |
| MUV004 |  | MUVXX |  | CHAR | 1 | 0 | Quantities Incomplete |
| MUV005 |  | MUVXX |  | CHAR | 1 | 0 | Quantities Incomplete |
| MUV006 |  | MUVXX |  | CHAR | 1 | 0 | Quantities Incomplete |
| MUV007 |  | MUVXX |  | CHAR | 1 | 0 | Quantities Incomplete |
| MUV008 |  | MUVXX |  | CHAR | 1 | 0 | Quantities Incomplete |
| MUV009 |  | MUVXX |  | CHAR | 1 | 0 | Quantities Incomplete |
| MUV010 |  | MUVXX |  | CHAR | 1 | 0 | Quantities Incomplete |
| MUV011 |  | MUVXX |  | CHAR | 1 | 0 | Quantities Incomplete |
| MUV012 |  | MUVXX |  | CHAR | 1 | 0 | Quantities Incomplete |
| MUV013 |  | MUVXX |  | CHAR | 1 | 0 | Quantities Incomplete |
| MUV014 |  | MUVXX |  | CHAR | 1 | 0 | Quantities Incomplete |
| MUV015 |  | MUVXX |  | CHAR | 1 | 0 | Quantities Incomplete |
| MUV016 |  | MUVXX |  | CHAR | 1 | 0 | Quantities Incomplete |
| BELTP |  | BP_INOUT |  | NUMC | 1 | 0 | Debit type |
| TIMESTMP |  | RKE_HZSTMP |  | DEC | 16 | 0 | Time created (Greenwich Meantime) |
| BUKRS |  | BUKRS |  | CHAR | 4 | 0 | Company Code |
| FKBER |  | FKBER |  | CHAR | 16 | 0 | Functional Area |
| SEGMENT |  | FB_SEGMENT | FAGL_SEGM | CHAR | 10 | 0 | Segment for Segmental Reporting |
| GEBER |  | FM_FUND |  | CHAR | 10 | 0 | Fund |
| GRANT_NBR |  | GM_GRANT_NBR |  | CHAR | 20 | 0 | Grant |
| BUDGET_PD |  | FM_BUDGET_PERIOD |  | CHAR | 10 | 0 | FM: Budget Period |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| KSTAR | COSS | MANDT | CSKA | MANDT |
| KSTAR | TKA01 | KTOPL | CSKA | KTOPL |
| KSTAR | COSS | KSTAR | CSKA | KSTAR |
| MANDT | COSS | MANDT | T000 | MANDT |
| MEINH | COSS | MANDT | T006 | MANDT |
| MEINH | COSS | MEINH | T006 | MSEHI |
| OBJNR | COSS | OBJNR | ONR00 | OBJNR |
| OBJNR | COSS | MANDT | ONR00 | MANDT |
| PAROB | COSS | MANDT | ONR00 | MANDT |
| PAROB | COSS | PAROB | ONR00 | OBJNR |
| SEGMENT | SYST | MANDT | FAGL_SEGM | MANDT |
| SEGMENT | COSS | SEGMENT | FAGL_SEGM | SEGMENT |
| TWAER | COSS | MANDT | TCURC | MANDT |
| TWAER | COSS | TWAER | TCURC | WAERS |
| USPOB | COSS | MANDT | ONR00 | MANDT |
| USPOB | COSS | USPOB | ONR00 | OBJNR |
| VERSN | COSS | MANDT | TKA09 | MANDT |
| VERSN | TKA01 | KOKRS | TKA09 | KOKRS |
| VERSN | COSS | VERSN | TKA09 | VERSN |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/coss.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
