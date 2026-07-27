---
table_name: EKBE
module: MM
short_description: "History per Purchasing Document"
source_url: https://leanx.eu/en/sap/table/ekbe.html
scraped_date: 2026-07-27
field_count: 90
key_field_count: 8
fk_relationship_count: 30
---

# EKBE — History per Purchasing Document

## Overview
EKBE (History per Purchasing Document) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link EKBE to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| EBELN | Y | EBELN | EKKO | CHAR | 10 | 0 | Purchasing Document Number |
| EBELP | Y | EBELP | EKPO | NUMC | 5 | 0 | Item Number of Purchasing Document |
| ZEKKN | Y | DZEKKN |  | NUMC | 2 | 0 | Sequential Number of Account Assignment |
| VGABE | Y | VGABE |  | CHAR | 1 | 0 | Transaction/event type, purchase order history |
| GJAHR | Y | MJAHR |  | NUMC | 4 | 0 | Material Document Year |
| BELNR | Y | MBLNR |  | CHAR | 10 | 0 | Number of Material Document |
| BUZEI | Y | MBLPO |  | NUMC | 4 | 0 | Item in Material Document |
| BEWTP |  | BEWTP | T163B | CHAR | 1 | 0 | PO history category |
| BWART |  | BWART | T156 | CHAR | 3 | 0 | Movement Type (Inventory Management) |
| BUDAT |  | BUDAT |  | DATS | 8 | 0 | Posting Date in the Document |
| MENGE |  | MENGE_D |  | QUAN | 13 | 3 | Quantity |
| BPMNG |  | MENGE_BPR |  | QUAN | 13 | 3 | Quantity in purchase order price unit |
| DMBTR |  | DMBTR |  | CURR | 13 | 2 | Amount in Local Currency |
| WRBTR |  | WRBTR |  | CURR | 13 | 2 | Amount in document currency |
| WAERS |  | WAERS | TCURC | CUKY | 5 | 0 | Currency Key |
| AREWR |  | AREWR |  | CURR | 13 | 2 | GR/IR account clearing value in local currency |
| WESBS |  | WESBS |  | QUAN | 13 | 3 | Goods Receipt Blocked Stock in Order Unit |
| BPWES |  | BPWES |  | QUAN | 13 | 3 | Quantity in GR blocked stock in order price unit |
| SHKZG |  | SHKZG |  | CHAR | 1 | 0 | Debit/Credit Indicator |
| BWTAR |  | BWTAR_D | T149D | CHAR | 10 | 0 | Valuation Type |
| ELIKZ |  | ELIKZ |  | CHAR | 1 | 0 | "Delivery Completed" Indicator |
| XBLNR |  | XBLNR1 |  | CHAR | 16 | 0 | Reference Document Number |
| LFGJA |  | LFBJA |  | NUMC | 4 | 0 | Fiscal Year of a Reference Document |
| LFBNR |  | LFBNR |  | CHAR | 10 | 0 | Document No. of a Reference Document |
| LFPOS |  | LFPOS |  | NUMC | 4 | 0 | Item of a Reference Document |
| GRUND |  | MB_GRBEW | T157D | NUMC | 4 | 0 | Reason for Movement |
| CPUDT |  | CPUDT |  | DATS | 8 | 0 | Day On Which Accounting Document Was Entered |
| CPUTM |  | CPUTM |  | TIMS | 6 | 0 | Time of Entry |
| REEWR |  | REEWR |  | CURR | 13 | 2 | Invoice Value Entered (in Local Currency) |
| EVERE |  | EVERE | T027C | CHAR | 2 | 0 | Compliance with Shipping Instructions |
| REFWR |  | REFWR |  | CURR | 13 | 2 | Invoice value in foreign currency |
| MATNR |  | MATNR | MARA | CHAR | 18 | 0 | Material Number |
| WERKS |  | WERKS_D | T001W | CHAR | 4 | 0 | Plant |
| XWSBR |  | XWSBR |  | CHAR | 1 | 0 | Reversal of GR allowed for GR-based IV despite invoice |
| ETENS |  | ETENS |  | NUMC | 4 | 0 | Sequential Number of Vendor Confirmation |
| KNUMV |  | KNUMV |  | CHAR | 10 | 0 | Number of the document condition |
| MWSKZ |  | MWSKZ |  | CHAR | 2 | 0 | Tax on sales/purchases code |
| LSMNG |  | LSMNG |  | QUAN | 13 | 3 | Quantity in Unit of Measure from Delivery Note |
| LSMEH |  | LSMEH | T006 | UNIT | 3 | 0 | Unit of Measure From Delivery Note |
| EMATN |  | EMATNR | MARA | CHAR | 18 | 0 | Material Number |
| AREWW |  | AREWW |  | CURR | 13 | 2 | Clearing value on GR/IR clearing account (transac. currency) |
| HSWAE |  | HSWAE | TCURC | CUKY | 5 | 0 | Local currency key |
| BAMNG |  | MENGE_D |  | QUAN | 13 | 3 | Quantity |
| CHARG |  | CHARG_D |  | CHAR | 10 | 0 | Batch Number |
| BLDAT |  | BLDAT |  | DATS | 8 | 0 | Document Date in Document |
| XWOFF |  | XWOFF |  | CHAR | 1 | 0 | Calculation of val. open |
| XUNPL |  | XUNPL |  | CHAR | 1 | 0 | Unplanned Account Assignment from Invoice Verification |
| ERNAM |  | ERNAM |  | CHAR | 12 | 0 | Name of Person who Created the Object |
| SRVPOS |  | SRVPOS |  | CHAR | 18 | 0 | Service number |
| PACKNO |  | PACKNO_EKBE |  | NUMC | 10 | 0 | Package Number of Service |
| INTROW |  | INTROW_EKBE |  | NUMC | 10 | 0 | Line Number of Service |
| BEKKN |  | BEKKN |  | NUMC | 2 | 0 | Number of PO Account Assignment |
| LEMIN |  | SRVRET |  | CHAR | 1 | 0 | Returns Indicator |
| AREWB |  | AREWB |  | CURR | 13 | 2 | Clearing Value on GR/IR Account in PO Currency |
| REWRB |  | REWRB |  | CURR | 13 | 2 | Invoice Amount in PO Currency |
| SAPRL |  | SAPRL |  | CHAR | 4 | 0 | SAP Release |
| MENGE_POP |  | MENGE_D |  | QUAN | 13 | 3 | Quantity |
| BPMNG_POP |  | MENGE_BPR |  | QUAN | 13 | 3 | Quantity in purchase order price unit |
| DMBTR_POP |  | DMBTR |  | CURR | 13 | 2 | Amount in Local Currency |
| WRBTR_POP |  | WRBTR |  | CURR | 13 | 2 | Amount in document currency |
| WESBB |  | WESBB |  | QUAN | 13 | 3 | Valuated Goods Receipt Blocked Stock in Order Unit |
| BPWEB |  | BPWEB |  | QUAN | 13 | 3 | Quantity in Valuated GR Blocked Stock in Order Price Unit |
| WEORA |  | WEORA |  | CHAR | 1 | 0 | Acceptance At Origin |
| AREWR_POP |  | AREWR |  | CURR | 13 | 2 | GR/IR account clearing value in local currency |
| KUDIF |  | KUDIF |  | CURR | 13 | 2 | Exchange Rate Difference Amount |
| RETAMT_FC |  | RET_AMT_FC |  | CURR | 13 | 2 | Retention Amount in Document Currency |
| RETAMT_LC |  | RET_AMT_LC |  | CURR | 13 | 2 | Retention Amount in Company Code Currency |
| RETAMTP_FC |  | RET_AMT_POST_FC |  | CURR | 13 | 2 | Posted Retention Amount in Document Currency |
| RETAMTP_LC |  | RET_AMT_POST_LC |  | CURR | 13 | 2 | Posted Security Retention Amount in Company Code Currency |
| XMACC |  | XMACC |  | CHAR | 1 | 0 | Multiple Account Assignment |
| WKURS |  | WKURS |  | DEC | 9 | 5 | Exchange Rate |
| INV_ITEM_ORIGIN |  | INV_ITM_ORIGIN |  | CHAR | 1 | 0 | Origin of an Invoice Item |
| VBELN_ST |  | VBELN_VL |  | CHAR | 10 | 0 | Delivery |
| VBELP_ST |  | POSNR_VL |  | NUMC | 6 | 0 | Delivery Item |
| FRBNR |  | FRBNR1 |  | CHAR | 16 | 0 | Number of Bill of Lading at Time of Goods Receipt |
| OIA_IPMVAT |  | OIA_IPMVAT |  | CHAR | 1 | 0 | VAT on internally-posted material |
| OIVATH |  | DMBTR |  | CURR | 13 | 2 | Amount in Local Currency |
| OIVATF |  | WRBTR |  | CURR | 13 | 2 | Amount in document currency |
| OIIMATV |  | OIA_IMATV |  | CURR | 13 | 2 | Internal material value |
| OIMATCYC |  | OIA_MATCYC |  | NUMC | 1 | 0 | Invoicing cycle for purchase material costs |
| OITAXVAL |  | OIH_TAXVAL |  | CURR | 13 | 2 | Excise duty value in material inventory account |
| OITAXCON |  | OIH_TAXCON |  | CURR | 13 | 2 | Excise duty tax from pricing conditions |
| OIEDCL |  | OIH_EDCL |  | CURR | 13 | 2 | Excise duty clearing value |
| ET_UPD |  | ET_UPD1 |  | CHAR | 1 | 0 | Procedure for Updating the Schedule Line Quantity |
| /CWM/BAMNG |  | /CWM/BAMNG |  | QUAN | 13 | 3 | Quantity in Parallel Unit of Measure |
| /CWM/WESBS |  | /CWM/WESBS |  | QUAN | 13 | 3 | Goods Receipt Blocked Stock in Base/Parallel Unit of Measure |
| /CWM/TY2TQ |  | /CWM/TY2TQ |  | CHAR | 1 | 0 | Type of Parallel Unit of Measure |
| /CWM/WESBB |  | /CWM/WESBB |  | QUAN | 13 | 3 | Val. Goods Receipt Blocked Stock in Basis or Parallel UoM |
| J_SC_DIE_COMP_F |  | /SAPNEA/J_SC_DIE_COMP_F |  | CHAR | 1 | 0 | Depreciation completion flag |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| BEWTP | EKBE | MANDT | T163B | MANDT |
| BEWTP | EKBE | BEWTP | T163B | BEWTP |
| BWART | EKBE | MANDT | T156 | MANDT |
| BWART | EKBE | BWART | T156 | BWART |
| BWTAR | EKBE | MANDT | T149D | MANDT |
| BWTAR | EKBE | BWTAR | T149D | BWTAR |
| EBELN | EKBE | MANDT | EKKO | MANDT |
| EBELN | EKBE | EBELN | EKKO | EBELN |
| EBELP | EKBE | MANDT | EKPO | MANDT |
| EBELP | EKBE | EBELN | EKPO | EBELN |
| EBELP | EKBE | EBELP | EKPO | EBELP |
| EMATN | EKBE | EMATN | MARA | MATNR |
| EMATN | EKBE | MANDT | MARA | MANDT |
| EVERE | EKBE | EVERE | T027C | EVERE |
| EVERE | EKBE | MANDT | T027C | MANDT |
| EVERE | T027A | EVERS | T027C | EVERS |
| GRUND | EKBE | BWART | T157D | BWART |
| GRUND | EKBE | GRUND | T157D | GRUND |
| GRUND | EKBE | MANDT | T157D | MANDT |
| HSWAE | EKBE | HSWAE | TCURC | WAERS |
| HSWAE | EKBE | MANDT | TCURC | MANDT |
| LSMEH | EKBE | MANDT | T006 | MANDT |
| LSMEH | EKBE | LSMEH | T006 | MSEHI |
| MANDT | EKBE | MANDT | T000 | MANDT |
| MATNR | EKBE | MANDT | MARA | MANDT |
| MATNR | EKBE | MATNR | MARA | MATNR |
| WAERS | EKBE | MANDT | TCURC | MANDT |
| WAERS | EKBE | WAERS | TCURC | WAERS |
| WERKS | EKBE | WERKS | T001W | WERKS |
| WERKS | EKBE | MANDT | T001W | MANDT |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/ekbe.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
