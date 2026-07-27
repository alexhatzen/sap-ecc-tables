---
table_name: EINE
module: MM
short_description: "Purchasing Info Record: Purchasing Organization Data"
source_url: https://leanx.eu/en/sap/table/eine.html
scraped_date: 2026-07-27
field_count: 76
key_field_count: 5
fk_relationship_count: 58
---

# EINE — Purchasing Info Record: Purchasing Organization Data

## Overview
EINE (Purchasing Info Record: Purchasing Organization Data) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link EINE to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| INFNR | Y | INFNR | EINA | CHAR | 10 | 0 | Number of Purchasing Info Record |
| EKORG | Y | EKORG | T024E | CHAR | 4 | 0 | Purchasing Organization |
| ESOKZ | Y | ESOKZ |  | CHAR | 1 | 0 | Purchasing info record category |
| WERKS | Y | EWERK | T001W | CHAR | 4 | 0 | Plant |
| LOEKZ |  | ILOEE |  | CHAR | 1 | 0 | Purch. info: Purch. organization data flagged for deletion |
| ERDAT |  | ERDAT |  | DATS | 8 | 0 | Date on Which Record Was Created |
| ERNAM |  | ERNAM |  | CHAR | 12 | 0 | Name of Person who Created the Object |
| EKGRP |  | BKGRP | T024 | CHAR | 3 | 0 | Purchasing Group |
| WAERS |  | WAERS | TCURC | CUKY | 5 | 0 | Currency Key |
| BONUS |  | WRBON |  | CHAR | 1 | 0 | Indicator: Volume-Based Rebate |
| MGBON |  | MGBON |  | CHAR | 1 | 0 | Indicator: Quantity-Based Volume Rebate |
| MINBM |  | MINBM |  | QUAN | 13 | 3 | Minimum Purchase Order Quantity |
| NORBM |  | NORBM |  | QUAN | 13 | 3 | Standard Purchase Order Quantity |
| APLFZ |  | PLIFZ |  | DEC | 3 | 0 | Planned Delivery Time in Days |
| UEBTO |  | UEBTO |  | DEC | 3 | 1 | Overdelivery Tolerance Limit |
| UEBTK |  | UEBTK |  | CHAR | 1 | 0 | Indicator: Unlimited Overdelivery Allowed |
| UNTTO |  | UNTTO |  | DEC | 3 | 1 | Underdelivery Tolerance Limit |
| ANGNR |  | ANGNR |  | CHAR | 10 | 0 | Quotation Number |
| ANGDT |  | ANGDT |  | DATS | 8 | 0 | Quotation Validity Date |
| ANFNR |  | ANFNR | EKKO | CHAR | 10 | 0 | RFQ Number |
| ANFPS |  | ANFPS | EKPO | NUMC | 5 | 0 | Item Number of RFQ |
| ABSKZ |  | ABSKZ |  | CHAR | 1 | 0 | Rejection Indicator |
| AMODV |  | AMODV |  | DATS | 8 | 0 | Amortization period from |
| AMODB |  | AMODB |  | DATS | 8 | 0 | Amortization period to |
| AMOBM |  | AMOBM |  | QUAN | 15 | 3 | Amortized planned quantity |
| AMOBW |  | AMOBW |  | CURR | 15 | 2 | Amortized planned value |
| AMOAM |  | AMOAM |  | QUAN | 15 | 3 | Amortized actual quantity |
| AMOAW |  | AMOAW |  | CURR | 15 | 2 | Amortized actual value |
| AMORS |  | AMORS |  | CHAR | 1 | 0 | Indicator: Amortization reset |
| BSTYP |  | BSTYP |  | CHAR | 1 | 0 | Purchasing Document Category |
| EBELN |  | EBELN | EKKO | CHAR | 10 | 0 | Purchasing Document Number |
| EBELP |  | EBELP | EKPO | NUMC | 5 | 0 | Item Number of Purchasing Document |
| DATLB |  | DATLB |  | DATS | 8 | 0 | Date of Last PO or Sched. Agreement Document in Info Record |
| NETPR |  | IPREI |  | CURR | 11 | 2 | Net Price in Purchasing Info Record |
| PEINH |  | EPEIN |  | DEC | 5 | 0 | Price Unit |
| BPRME |  | BBPRM | T006 | UNIT | 3 | 0 | Order Price Unit (Purchasing) |
| PRDAT |  | PRGBI |  | DATS | 8 | 0 | Price Valid Until |
| BPUMZ |  | BPUMZ |  | DEC | 5 | 0 | Numerator for Conversion of Order Price Unit into Order Unit |
| BPUMN |  | BPUMN |  | DEC | 5 | 0 | Denominator for Conv. of Order Price Unit into Order Unit |
| MTXNO |  | MTXNO |  | CHAR | 1 | 0 | Material Master Record PO Text Not Relevant |
| WEBRE |  | WEBRE |  | CHAR | 1 | 0 | Indicator: GR-Based Invoice Verification |
| EFFPR |  | EFFPR |  | CURR | 11 | 2 | Effective Price in Purchasing Info Record |
| EKKOL |  | EKKOG |  | CHAR | 4 | 0 | Condition Group with Vendor |
| SKTOF |  | ESKTOF |  | CHAR | 1 | 0 | Item Does Not Qualify for Cash Discount |
| KZABS |  | KZABS |  | CHAR | 1 | 0 | Order Acknowledgment Requirement |
| MWSKZ |  | MWSKZ | T007A | CHAR | 2 | 0 | Tax on sales/purchases code |
| BWTAR |  | BWTAR_D | T149D | CHAR | 10 | 0 | Valuation Type |
| EBONU |  | EBONU |  | CHAR | 2 | 0 | Settlement Group 1 (Purchasing) |
| EVERS |  | EVERS | T027A | CHAR | 2 | 0 | Shipping Instructions |
| EXPRF |  | EXPRF | T616 | CHAR | 8 | 0 | Export/Import Procedure for Foreign Trade |
| BSTAE |  | BSTAE | T163L | CHAR | 4 | 0 | Confirmation Control Key |
| MEPRF |  | MEPRF |  | CHAR | 1 | 0 | Price Determination (Pricing) Date Control |
| INCO1 |  | INCO1 | TINC | CHAR | 3 | 0 | Incoterms (Part 1) |
| INCO2 |  | INCO2 |  | CHAR | 28 | 0 | Incoterms (Part 2) |
| XERSN |  | XERSN |  | CHAR | 1 | 0 | No Evaluated Receipt Settlement (ERS) |
| EBON2 |  | EBON2 |  | CHAR | 2 | 0 | Settlement Group 2 (Rebate Settlement, Purchasing) |
| EBON3 |  | EBON3 |  | CHAR | 2 | 0 | Settlement Group 3 (Rebate Settlement, Purchasing) |
| EBONF |  | EBONF |  | CHAR | 1 | 0 | Item Not Relevant to Subseq. (Period-End Rebate) Settlement |
| MHDRZ |  | MHDRZ |  | DEC | 4 | 0 | Minimum Remaining Shelf Life |
| VERID |  | VERID | MKAL | CHAR | 4 | 0 | Production Version |
| BSTMA |  | MAXBM |  | QUAN | 13 | 3 | Maximum Purchase Order Quantity |
| RDPRF |  | RDPRF | RDPR | CHAR | 4 | 0 | Rounding Profile |
| MEGRU |  | MEGRU | TWMEG | CHAR | 4 | 0 | Unit of Measure Group |
| J_1BNBM |  | J_1BNBMCO1 | T604F | CHAR | 16 | 0 | Brazilian NCM Code |
| SPE_CRE_REF_DOC |  | /SPE/CRE_REF_DOC |  | CHAR | 1 | 0 | Create Purchase Order for Delivery Without Reference |
| IPRKZ |  | DATTP |  | CHAR | 1 | 0 | Period Indicator for Shelf Life Expiration Date |
| CO_ORDER |  | ME_IR_CO_ORDER |  | CHAR | 1 | 0 | Real-Time Consumption Posting of Subcontracting Components |
| VENDOR_RMA_REQ |  | MSR_VRMA_REQ_EINE |  | CHAR | 1 | 0 | Vendor RMA Number Required |
| DIFF_INVOICE |  | DIFF_INVOICE |  | CHAR | 2 | 0 | Differential Invoicing |
| MRPIND |  | J_1IRMRPIND |  | CHAR | 1 | 0 | Max. Retail Price Relevant |
| OIHANTYP |  | OIH_HANTYP | OIH5 | CHAR | 2 | 0 | Excise Duty Handling Type |
| OIPRICIE |  | OAX |  | CHAR | 1 | 0 | Yes/No (X/ ) |
| OIINEX |  | OIH_INEX | OIH16 | CHAR | 2 | 0 | Code for internal or external excise duty rate determination |
| TRANSPORT_CHAIN |  | WRF_PSCD_TC_ID | WRF_PSCD_TCHAINH | CHAR | 10 | 0 | Transportation Chain |
| STAGING_TIME |  | WRF_PSCD_MST |  | DEC | 3 | 0 | Staging Time in Days |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| ANFNR | EINE | MANDT | EKKO | MANDT |
| ANFNR | EINE | ANFNR | EKKO | EBELN |
| ANFPS | EINE | MANDT | EKPO | MANDT |
| ANFPS | EINE | ANFNR | EKPO | EBELN |
| ANFPS | EINE | ANFPS | EKPO | EBELP |
| BPRME | EINE | MANDT | T006 | MANDT |
| BPRME | EINE | BPRME | T006 | MSEHI |
| BSTAE | EINE | MANDT | T163L | MANDT |
| BSTAE | EINE | BSTAE | T163L | BSTAE |
| BWTAR | EINE | MANDT | T149D | MANDT |
| BWTAR | EINE | BWTAR | T149D | BWTAR |
| EBELN | EINE | MANDT | EKKO | MANDT |
| EBELN | EINE | EBELN | EKKO | EBELN |
| EBELP | EINE | EBELP | EKPO | EBELP |
| EBELP | EINE | MANDT | EKPO | MANDT |
| EBELP | EINE | EBELN | EKPO | EBELN |
| EKGRP | EINE | MANDT | T024 | MANDT |
| EKGRP | EINE | EKGRP | T024 | EKGRP |
| EKORG | EINE | MANDT | T024E | MANDT |
| EKORG | EINE | EKORG | T024E | EKORG |
| EVERS | EINE | MANDT | T027A | MANDT |
| EVERS | EINE | EVERS | T027A | EVERS |
| EXPRF | EINE | MANDT | T616 | MANDT |
| EXPRF | T001W | LAND1 | T616 | LAND1 |
| EXPRF | EINE | EXPRF | T616 | EXPRF |
| INCO1 | EINE | MANDT | TINC | MANDT |
| INCO1 | EINE | INCO1 | TINC | INCO1 |
| INFNR | EINE | MANDT | EINA | MANDT |
| INFNR | EINE | INFNR | EINA | INFNR |
| J_1BNBM | 'BR' |  | T604F | LAND1 |
| J_1BNBM | EINE | J_1BNBM | T604F | STEUC |
| J_1BNBM | EINE | MANDT | T604F | MANDT |
| MANDT | EINE | MANDT | T000 | MANDT |
| MEGRU | * |  | TWMEG | MEINS |
| MEGRU | EINE | MANDT | TWMEG | MANDT |
| MEGRU | EINE | MEGRU | TWMEG | MEGRU |
| MWSKZ | EINE | MANDT | T007A | MANDT |
| MWSKZ | T005 | KALSM | T007A | KALSM |
| MWSKZ | EINE | MWSKZ | T007A | MWSKZ |
| OIHANTYP | EINE | MANDT | OIH5 | MANDT |
| OIHANTYP | EINE | OIHANTYP | OIH5 | HANTYP |
| OIINEX | EINE | MANDT | OIH16 | MANDT |
| OIINEX | EINE | OIINEX | OIH16 | INEX |
| RDPRF | EINE | RDPRF | RDPR | RDPRF |
| RDPRF | * |  | RDPR | RDZAE |
| RDPRF | EINE | MANDT | RDPR | MANDT |
| RDPRF | EINE | WERKS | RDPR | WERKS |
| TRANSPORT_CHAIN | SYST | MANDT | WRF_PSCD_TCHAINH | MANDT |
| TRANSPORT_CHAIN | EINE | TRANSPORT_CHAIN | WRF_PSCD_TCHAINH | TC_ID |
| TRANSPORT_CHAIN | * |  | WRF_PSCD_TCHAINH | TC_MODE |
| VERID | EINE | MANDT | MKAL | MANDT |
| VERID | EINA | MATNR | MKAL | MATNR |
| VERID | EINE | WERKS | MKAL | WERKS |
| VERID | EINE | VERID | MKAL | VERID |
| WAERS | EINE | MANDT | TCURC | MANDT |
| WAERS | EINE | WAERS | TCURC | WAERS |
| WERKS | EINE | MANDT | T001W | MANDT |
| WERKS | EINE | WERKS | T001W | WERKS |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/eine.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
