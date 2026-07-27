---
table_name: TVAK
module: SD
short_description: "Sales Document Types"
source_url: https://leanx.eu/en/sap/table/tvak.html
scraped_date: 2026-07-27
field_count: 168
key_field_count: 2
fk_relationship_count: 153
---

# TVAK — Sales Document Types

## Overview
TVAK (Sales Document Types) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link TVAK to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| AUART | Y | AUART |  | CHAR | 4 | 0 | Sales Document Type |
| KOPGR |  | BIFGR | TVHB | CHAR | 4 | 0 | Screen sequence group for document header & item |
| LFARV |  | LFARV | TVLK | CHAR | 4 | 0 | Default delivery type |
| FKARV |  | FKARV | TVFK | CHAR | 4 | 0 | Proposed billing type for a delivery-related billing doc. |
| FKARA |  | FKARA | TVFK | CHAR | 4 | 0 | Proposed billing type for an order-related billing document |
| NUMKI |  | NUMKI |  | CHAR | 2 | 0 | Number range in the case of internal number assignment |
| NUMKE |  | NUMKE |  | CHAR | 2 | 0 | Number range in the case of external number assignment |
| INCPO |  | INCPO |  | NUMC | 6 | 0 | Increment of item number in the SD document |
| UEVOR |  | UEVOR_VA |  | CHAR | 20 | 0 | F-code default for overview screen |
| AUGRP |  | CHAR2 |  | CHAR | 2 | 0 | Version Number Component |
| UMFNG |  | UMFNG |  | CHAR | 20 | 0 | Display Range |
| DABAR |  | DABAR |  | CHAR | 1 | 0 | Default release type |
| PARGR |  | PARGR | TVPG | CHAR | 4 | 0 | Partner Determination Procedure |
| FAKSK |  | FAKSP | TVFS | CHAR | 2 | 0 | Block |
| LIFSK |  | LIFSK | TVLS | CHAR | 2 | 0 | Delivery block (document header) |
| TRVOG |  | TRVOG_VA |  | CHAR | 1 | 0 | Transaction group |
| SPAPO |  | SPAPO |  | CHAR | 1 | 0 | Division in sales order item comes from the material |
| SPAPR |  | SPAPR |  | CHAR | 1 | 0 | Check division |
| VSTRM |  | VSTRM |  | CHAR | 1 | 0 | Activate delivery scheduling |
| TRTRM |  | TRTRM |  | CHAR | 1 | 0 | Activate transportation scheduling |
| TXN08 |  | TXN08 |  | CHAR | 8 | 0 | Number of the standard text |
| DIAFE |  | DIAUV |  | CHAR | 1 | 0 | Dialog message for incompletion |
| FELDK |  | FELDK | TVHF | CHAR | 4 | 0 | Field selection group for document header |
| DATVO |  | DATVO_VAK |  | CHAR | 1 | 0 | Propose current date as requested delivery date |
| AWAHR |  | AWAHR_AK |  | NUMC | 3 | 0 | Sales probability |
| VBTYP |  | VBTYP |  | CHAR | 1 | 0 | SD document category |
| VSBED |  | VSBED_VAK | TVSB | CHAR | 2 | 0 | Shipping conditions |
| BEZOB |  | BEZOB |  | CHAR | 1 | 0 | Reference mandatory |
| TXTGR |  | TXTGR | TTXG | CHAR | 2 | 0 | Text determination procedure |
| KALVG |  | KALVG | TVKV | CHAR | 1 | 0 | Document procedure (for determining pricing procedure) |
| ERNAM |  | ERNAM |  | CHAR | 12 | 0 | Name of Person who Created the Object |
| FEHGR |  | FEHGR | TVUV | CHAR | 2 | 0 | Incompletion procedure for sales document |
| INFLS |  | INFLS |  | CHAR | 1 | 0 | Read customer-material info record ? |
| KUNN0 |  | KUNN0 |  | CHAR | 1 | 0 | Customer number ZERO (0) allowed |
| KLIMP |  | KLIMP |  | CHAR | 1 | 0 | Check credit limit |
| KALSM |  | KALSMB | T683 | CHAR | 6 | 0 | Output determination procedure |
| KAPPL |  | NA_KAPPL | T681A | CHAR | 2 | 0 | Application for output conditions |
| KSCHL |  | NA_KSCHL |  | CHAR | 4 | 0 | Output Type |
| SPERR |  | SPEVB |  | CHAR | 1 | 0 | Sales document block |
| STGAK |  | STGAK | TVSF | CHAR | 2 | 0 | Statistics group for sales document type |
| KALSU |  | KALSU | T683 | CHAR | 6 | 0 | Procedure for material determination |
| KALLI |  | KALLI | T683 | CHAR | 6 | 0 | Procedure for material listing |
| KALAU |  | KALAU | T683 | CHAR | 6 | 0 | Procedure for material exclusion |
| FKAIV |  | FKAIV | TVFK | CHAR | 4 | 0 | Billing type for intercompany billing |
| CMGRA |  | CMGRA | T691D | CHAR | 2 | 0 | Credit group sales order |
| OBJART_HIN |  | SDOBJARTH | TOADV | CHAR | 10 | 0 | Archiving document type when you create a document |
| OBJART_VER |  | SDOBJARTV | TOADV | CHAR | 10 | 0 | Archiving document type used when you change a document |
| HITYP_PR |  | HITYP_PR | THIT | CHAR | 1 | 0 | Hierarchy type for pricing |
| ABRVW |  | ABRVW | TVLV | CHAR | 3 | 0 | Usage Indicator |
| ABDIS |  | ABDIS |  | CHAR | 1 | 0 | MRP for delivery schedule types |
| KPRGBZ |  | PRGRS |  | CHAR | 1 | 0 | Date type (day, week, month, interval) |
| PRDATV |  | PRDATV |  | CHAR | 1 | 0 | Proposed pricing date based on the requested dlv.date |
| VLAUF |  | VLAUF |  | DEC | 2 | 0 | Lead Time in Days |
| GUEBGV |  | GUEBGV |  | CHAR | 1 | 0 | Proposed valid-from date |
| VTERL |  | VTERL |  | CHAR | 1 | 0 | Contract data allowed for sales order type |
| HNWAG |  | HNWAG |  | CHAR | 1 | 0 | On/off switch for messages about quotations |
| HNWKM |  | HNWKM |  | CHAR | 1 | 0 | On/off switch for messages about outline agreements |
| STSMA |  | J_STSMA | TJ20 | CHAR | 8 | 0 | Status Profile |
| LISOF |  | LISOF |  | CHAR | 1 | 0 | Create delivery immediately |
| AUARA |  | AUARA | TVAK | CHAR | 4 | 0 | Proposal for order type for the subsequent function |
| KORLI |  | KORLI | TVLK | CHAR | 4 | 0 | Delivery type for correction deliveries |
| VPROF |  | VPROF | TVVD | CHAR | 4 | 0 | Profile with default values for contract data |
| AUFAK |  | AUFAK | TVAK | CHAR | 4 | 0 | Order type for request for billing |
| DIAPA |  | DIAPA |  | CHAR | 1 | 0 | Dialog message for product attribute |
| FPART |  | FPART | TFPLA | CHAR | 2 | 0 | Billing/Invoicing Plan Type |
| KSCHL_KO |  | KSCHL_KO | T685 | CHAR | 4 | 0 | Condition type for copying costs from line items |
| EXCOK |  | EXCOK |  | CHAR | 1 | 0 | Carry out legal control for sales document type |
| EXMOD |  | EXMOD |  | CHAR | 1 | 0 | Time interval for legal control |
| KSKPF |  | KSKPF | T683 | CHAR | 6 | 0 | Pricing procedure for contract conditions at header level |
| KSPOS |  | KSPOS | T683 | CHAR | 6 | 0 | Pricing procedure for contract conditions at item level |
| LIFSM |  | LIFSM | TVLS | CHAR | 2 | 0 | Delivery block |
| FKTKT |  | FKTKT | TVKK | CHAR | 4 | 0 | Activity type for the actions procedure |
| EXDIA |  | EXDIA |  | CHAR | 1 | 0 | Automatic dialog in document for legal control |
| ABGRU_IN |  | ABGRU_IN | TVAG | CHAR | 2 | 0 | Reason for rejection, internally assigned by system |
| PRBST |  | PRBST |  | CHAR | 1 | 0 | Check purchase order number |
| SCHEME_GRP |  | SCHEME_GRP | TVGRPS | CHAR | 4 | 0 | Referencing requirement: Procedure |
| HNWGK |  | HNWGK |  | CHAR | 1 | 0 | On/off switch for master contract messages |
| PUSH_GRP |  | PUSH_GRP |  | CHAR | 1 | 0 | Update lower level contract - on/off |
| ABRUF_PART |  | ABRUF_PART |  | CHAR | 1 | 0 | Check partner authorizations |
| RPART |  | RPART | TFPLA | CHAR | 2 | 0 | Payment card plan type |
| AKTFI |  | AKTFI |  | CHAR | 1 | 0 | Promo determination |
| VBKLT |  | VBKLT_VA |  | CHAR | 1 | 0 | Sales document indicator (for display in TVAK only) |
| J_1BNFTYPE |  | J_1BNFTYPE | J_1BAA | CHAR | 2 | 0 | Nota Fiscal Type |
| INCUP |  | INCUP |  | NUMC | 6 | 0 | Increment of sub-item number in sales document |
| BABSS |  | BABSSCH_CM | T691R | CHAR | 2 | 0 | Document payment guarantee procedure |
| EMPFI |  | EMPFI |  | CHAR | 1 | 0 | Receiving point determination |
| DELCF |  | DELCF |  | CHAR | 1 | 0 | Commitment dates switch for calculation rule |
| CCPGR |  | CCPGA | TVCAA | CHAR | 2 | 0 | Payment cards: Checking group - Sales document |
| EXCBC |  | EXCBC |  | CHAR | 1 | 0 | Boycott list check of standard partners f.Foreign Trade - On |
| EXCEM |  | EXCEM |  | CHAR | 1 | 0 | Embargo check of standard partners for Foreign Trade - On |
| EXCLG |  | EXCLG |  | CHAR | 1 | 0 | Indicator: Save legal control log |
| HNWK2 |  | HNWK2 |  | CHAR | 1 | 0 | Add ref. to all contracts partner is authorized to release |
| EXTNR_RMA |  | RMA_EXTNR |  | CHAR | 1 | 0 | Use document number to enter external PO number |
| TDID |  | TDID |  | CHAR | 4 | 0 | Text ID |
| AAUART1 |  | AAUART |  | CHAR | 4 | 0 | Alternative sales document type |
| AAUART2 |  | AAUART |  | CHAR | 4 | 0 | Alternative sales document type |
| RFPA_SW |  | RFPA_SW |  | CHAR | 1 | 0 | Route schedule switch for order types |
| VARIANT |  | TCVARIANT | SHDTVCIU | CHAR | 30 | 0 | Transaction variant |
| ATPGM |  | ATPGM |  | CHAR | 1 | 0 | Type of group calls for the availability check |
| VERLI |  | VERLI |  | CHAR | 1 | 0 | Procedure for material listing |
| TENUR |  | TENUR |  | CHAR | 1 | 0 | Carry out backwards delivery scheduling only |
| J_1AFCTYPE |  | J_1AFCTYP |  | CHAR | 2 | 0 | Category of Credit Memo Billing Document |
| FAUPR |  | FAUPR | TVFAP | CHAR | 14 | 0 | Shipment Cost Information Profile |
| PVBSM |  | PVBSM | TPVV | CHAR | 2 | 0 | Document procedure for determining product proposal proced. |
| BPROC |  | BPROC | TVBPROC | CHAR | 4 | 0 | ATP: Business Transaction for ATP |
| ERMAT |  | ERMAT |  | CHAR | 1 | 0 | Material entry control |
| BSTVO |  | BSTVO |  | CHAR | 1 | 0 | Propose current date as purchase order date |
| EXTCONT |  | /CBAD/EXTCONT |  | CHAR | 1 | 0 | Advanced Order Processing and Billing |
| KSCHL_BUDGET |  | /CBAD/KSCHL_BUDGET |  | CHAR | 4 | 0 | Condition Budget |
| KSCHL_CAPS |  | /CBAD/KSCHL_CAPS |  | CHAR | 4 | 0 | Condition Caps |
| MSR_ACTIVE |  | MSR_ACTIVE |  | CHAR | 1 | 0 | Advanced Returns Management Active |
| MSR_NEXT_NUMBER |  | MSR_GET_NEXT_NUMBER |  | CHAR | 1 | 0 | Determination of Returns Order Number |
| MSR_AUARA |  | MSR_AUARA | TVAK | CHAR | 4 | 0 | Default Credit Memo Request Order Type |
| MSR_BILLING_BLK |  | MSR_BILLING_BLOCK | TVFS | CHAR | 2 | 0 | Billing Block |
| MSR_CM_IMMEDIATE |  | MSR_CM_IMMEDIATELY |  | CHAR | 1 | 0 | Create Credit Memo Automatically |
| MSR_LFART |  | MSR_LFART | TVLK | CHAR | 4 | 0 | Default Delivery Type for Send Back to Customer |
| FCS_ACTIVE |  | FCS_ACTIVE |  | CHAR | 1 | 0 | Full Text Search for Sold-To Party Active |
| MSR_DELIVERY_BLK |  | MSR_DELIVERY_BLOCK | TVLS | CHAR | 2 | 0 | Delivery Block |
| MSR_SDF_AUART |  | MSR_REPLACEMENT_AUART | TVAK | CHAR | 4 | 0 | Sales Document Type for Subsequent Delivery Free of Charge |
| RDP_PROFILE |  | LOGTRM_RDP_PROFILE | L2TC_RDP_PROFILE | CHAR | 8 | 0 | Risk Distribution Plan Profile |
| FKART_MEV_POST |  | FKART_MEV_POST | TVFK | CHAR | 4 | 0 | Billing Type for Period-End Posting |
| FKART_MEV_POST_IB |  | FKART_MEV_POST_IB | TVFK | CHAR | 4 | 0 | Billing Type for Period-End Posting (ICB) |
| VCLASSIFIC |  | /SAPHT/SW_CONTRCLASS |  | CHAR | 1 | 0 | Contract classification SD customizing |
| KALPG |  | /SAPHT/SW_KALPG |  | CHAR | 6 | 0 | Product List eligibility: Procedure for product lists |
| KALVL |  | /SAPHT/SW_KALVL |  | CHAR | 6 | 0 | Procedure for material listing |
| /SAPMP/PDACT |  | /SAPMP/PDACT |  | CHAR | 1 | 0 | Activate Inheritance |
| /SAPMP/PPROT |  | /SAPMP/PPROT |  | CHAR | 1 | 0 | Log of Characteristic Value Inheritance |
| /SAPMP/PUSER |  | /SAPMP/PUSER |  | CHAR | 1 | 0 | Inheritance: Overwrite User Values |
| /SAPMP/PAUSW |  | /SAPMP/PAUSW |  | CHAR | 1 | 0 | Inheritance of Characteristics Selection List |
| /SAPMP/GAUF |  | /SAPMP/GAUF |  | CHAR | 1 | 0 | Global/Local Group May Be Undone |
| AD01AURET |  | AD01AURET | TVAK | CHAR | 4 | 0 | Order type billing request for retroactive billing |
| AD04NUMFLG |  | AD04NUMFLG |  | CHAR | 1 | 0 | Document type relevant for numbering |
| KALGT |  | KALGT | T683 | CHAR | 6 | 0 | Procedure for GTIN Mapping |
| UNITSALE |  | HB_UNTSALE |  | CHAR | 1 | 0 | Unit Sales |
| CPFREE |  | HB_CPFREE |  | CHAR | 1 | 0 | Suppress Copy Control |
| NO_BUTTON |  | NO_BUTTON |  | NUMC | 1 | 0 | Number of Generate Button in Browser |
| XZEROORDER |  | ISM_ZEROORDER |  | CHAR | 1 | 0 | IS-M: Generate Order with Quantity 0 |
| XASSORTMENT |  | XASSORTMENT |  | CHAR | 1 | 0 | IS-M: Allowed Contract Type for Assortments (Retail) |
| ISM_CONTRACT |  | ISM_CONTRACT |  | CHAR | 2 | 0 | IS-M: Contract Usage |
| ISM_WERKSDET |  | ISM_WERKSDET |  | CHAR | 1 | 0 | Plant Determination Type in Order |
| J_3GKBAUL |  | J_3GKBAUL |  | CHAR | 1 | 0 | ETM-Relevant Indicator |
| MILL_SE_ATNAM |  | MILL_SE_ATNAM1 |  | CHAR | 30 | 0 | Characteristic name |
| OIPIPEVAL |  | OID_PIPEV |  | CHAR | 1 | 0 | Validation indicator for pipeline fields (X=ON, blank=OFF) |
| OIISOILPD |  | OID_BYPASS |  | CHAR | 1 | 0 | IS-Oil plant determination indicator: x=yes blank=no |
| OICSEGI |  | OIA_CSEGI |  | CHAR | 1 | 0 | Quantity schedule creation permitted |
| OIMSG_PRD |  | OIDMSG_PRD |  | CHAR | 1 | 0 | Message type for product with contract restrictions |
| OIMSG_SHP |  | OIDMSG_SHP |  | CHAR | 1 | 0 | Message type for contract restrictions ship-to party |
| OIMSG_QTY |  | OIDMSG_QTY |  | CHAR | 1 | 0 | Message type for contract restrictions quantity |
| OIMSG_TRM |  | OIDMSG_TRM |  | CHAR | 1 | 0 | Message type for contract restrictions payment terms |
| OIMSG_DAT |  | OIDMSG_DAT |  | CHAR | 1 | 0 | Message type for contract restrictions validity period |
| OIMSG_UOM |  | OIDMSG_UOM |  | CHAR | 1 | 0 | Message type for contract restrictions unit of measure |
| OIPRTFNC |  | OID_PTRFNC | TPAR | CHAR | 2 | 0 | Partner function |
| OIFCONTI |  | OIF_CONTI |  | CHAR | 1 | 0 | IS-Oil MRN indicator for additional contract data |
| OICFKARTDI |  | OICFKARTDI | TVFK | CHAR | 4 | 0 | Differential invoice billing type proposal |
| OIPARVW1 |  | PARVW | TPAR | CHAR | 2 | 0 | Partner Function |
| OIPARVW2 |  | PARVW | TPAR | CHAR | 2 | 0 | Partner Function |
| OIPARVW3 |  | PARVW | TPAR | CHAR | 2 | 0 | Partner Function |
| OIPARVW4 |  | PARVW | TPAR | CHAR | 2 | 0 | Partner Function |
| OIPARVW5 |  | PARVW | TPAR | CHAR | 2 | 0 | Partner Function |
| OIPARVW6 |  | PARVW | TPAR | CHAR | 2 | 0 | Partner Function |
| OIPARVW7 |  | PARVW | TPAR | CHAR | 2 | 0 | Partner Function |
| OIPARVW8 |  | PARVW | TPAR | CHAR | 2 | 0 | Partner Function |
| OIPARVW9 |  | PARVW | TPAR | CHAR | 2 | 0 | Partner Function |
| OISUBHEAD |  | OID_SSCRHD |  | CHAR | 4 | 0 | Subscreen number (header) |
| OISUBITEM |  | OID_SSCRIT |  | CHAR | 4 | 0 | Subscreen number (item level) |
| OIUSEREXIT |  | GRPNO |  | NUMC | 3 | 0 | Number of the routine used for copying |
| OIU_FKARA |  | OIU_FKARA | TVFK | CHAR | 4 | 0 | PRA Order related billing type |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| ABGRU_IN | TVAK | MANDT | TVAG | MANDT |
| ABGRU_IN | TVAK | ABGRU_IN | TVAG | ABGRU |
| ABRVW | TVAK | MANDT | TVLV | MANDT |
| ABRVW | TVAK | ABRVW | TVLV | ABRVW |
| AD01AURET | SY | MANDT | TVAK | MANDT |
| AD01AURET | TVAK | AD01AURET | TVAK | AUART |
| AUARA | TVAK | MANDT | TVAK | MANDT |
| AUARA | TVAK | AUARA | TVAK | AUART |
| AUFAK | TVAK | MANDT | TVAK | MANDT |
| AUFAK | TVAK | AUFAK | TVAK | AUART |
| BABSS | TVAK | MANDT | T691R | MANDT |
| BABSS | TVAK | BABSS | T691R | BABSS |
| BPROC | TVAK | MANDT | TVBPROC | MANDT |
| BPROC | TVAK | BPROC | TVBPROC | BPROC |
| CCPGR | TVAK | CCPGR | TVCAA | CCPGA |
| CCPGR | TVAK | MANDT | TVCAA | MANDT |
| CCPGR | '01' |  | TVCAA | CCVOR |
| CMGRA | TVAK | MANDT | T691D | MANDT |
| CMGRA | TVAK | CMGRA | T691D | CRMGR_CM |
| FAKSK | TVAK | MANDT | TVFS | MANDT |
| FAKSK | TVAK | FAKSK | TVFS | FAKSP |
| FAUPR | TVAK | MANDT | TVFAP | MANDT |
| FAUPR | TVAK | FAUPR | TVFAP | FAUPR |
| FEHGR | TVAK | FEHGR | TVUV | FEHGR |
| FEHGR | TVAK | MANDT | TVUV | MANDT |
| FELDK | TTAB | OBJEKT_BCF | TVHF | OBJEKT |
| FELDK | TVAK | FELDK | TVHF | FAWGR |
| FELDK | TVAK | MANDT | TVHF | MANDT |
| FKAIV | TVAK | MANDT | TVFK | MANDT |
| FKAIV | TVAK | FKAIV | TVFK | FKART |
| FKARA | TVAK | FKARA | TVFK | FKART |
| FKARA | TVAK | MANDT | TVFK | MANDT |
| FKART_MEV_POST | TVAK | MANDT | TVFK | MANDT |
| FKART_MEV_POST | TVAK | FKART_MEV_POST | TVFK | FKART |
| FKART_MEV_POST_IB | TVAK | MANDT | TVFK | MANDT |
| FKART_MEV_POST_IB | TVAK | FKART_MEV_POST_IB | TVFK | FKART |
| FKARV | TVAK | MANDT | TVFK | MANDT |
| FKARV | TVAK | FKARV | TVFK | FKART |
| FKTKT | TVAK | MANDT | TVKK | MANDT |
| FKTKT | TVAK | FKTKT | TVKK | KTAAR |
| FPART | TVAK | MANDT | TFPLA | MANDT |
| FPART | TVAK | FPART | TFPLA | FPART |
| HITYP_PR | TVAK | HITYP_PR | THIT | HITYP |
| HITYP_PR | TVAK | MANDT | THIT | MANDT |
| J_1BNFTYPE | TVAK | MANDT | J_1BAA | MANDT |
| J_1BNFTYPE | TVAK | J_1BNFTYPE | J_1BAA | NFTYPE |
| KALAU | TVAK | MANDT | T683 | MANDT |
| KALAU | 'G' |  | T683 | KVEWE |
| KALAU | TVAK | KAPPL | T683 | KAPPL |
| KALAU | TVAK | KALAU | T683 | KALSM |
| KALGT | TVAK | MANDT | T683 | MANDT |
| KALGT | 'D' |  | T683 | KVEWE |
| KALGT | 'VG' |  | T683 | KAPPL |
| KALGT | TVAK | KALGT | T683 | KALSM |
| KALLI | 'G' |  | T683 | KVEWE |
| KALLI | TVAK | KAPPL | T683 | KAPPL |
| KALLI | TVAK | KALLI | T683 | KALSM |
| KALLI | TVAK | MANDT | T683 | MANDT |
| KALSM | TVAK | KALSM | T683 | KALSM |
| KALSM | SYST | MANDT | T683 | MANDT |
| KALSM | 'B' |  | T683 | KVEWE |
| KALSM | TVAK | KAPPL | T683 | KAPPL |
| KALSU | TVAK | MANDT | T683 | MANDT |
| KALSU | 'D' |  | T683 | KVEWE |
| KALSU | TVAK | KAPPL | T683 | KAPPL |
| KALSU | TVAK | KALSU | T683 | KALSM |
| KALVG | TVAK | KALVG | TVKV | KALVG |
| KALVG | TVAK | MANDT | TVKV | MANDT |
| KAPPL | TVAK | KAPPL | T681A | KAPPL |
| KOPGR | TVAK | MANDT | TVHB | MANDT |
| KOPGR | TTAB | OBJEKT_BCF | TVHB | OBJEKT |
| KOPGR | TVAK | KOPGR | TVHB | BIFGR |
| KORLI | TVAK | MANDT | TVLK | MANDT |
| KORLI | TVAK | KORLI | TVLK | LFART |
| KSCHL_KO | TVAK | KSCHL_KO | T685 | KSCHL |
| KSCHL_KO | TVAK | MANDT | T685 | MANDT |
| KSCHL_KO | 'A' |  | T685 | KVEWE |
| KSCHL_KO | 'V ' |  | T685 | KAPPL |
| KSKPF | TVAK | MANDT | T683 | MANDT |
| KSKPF | 'A' |  | T683 | KVEWE |
| KSKPF | 'V' |  | T683 | KAPPL |
| KSKPF | TVAK | KSKPF | T683 | KALSM |
| KSPOS | 'A' |  | T683 | KVEWE |
| KSPOS | 'V' |  | T683 | KAPPL |
| KSPOS | TVAK | KSPOS | T683 | KALSM |
| KSPOS | TVAK | MANDT | T683 | MANDT |
| LFARV | TVAK | MANDT | TVLK | MANDT |
| LFARV | TVAK | LFARV | TVLK | LFART |
| LIFSK | TVAK | MANDT | TVLS | MANDT |
| LIFSK | TVAK | LIFSK | TVLS | LIFSP |
| LIFSM | TVAK | MANDT | TVLS | MANDT |
| LIFSM | TVAK | LIFSM | TVLS | LIFSP |
| MANDT | TVAK | MANDT | T000 | MANDT |
| MSR_AUARA | TVAK | MANDT | TVAK | MANDT |
| MSR_AUARA | TVAK | MSR_AUARA | TVAK | AUART |
| MSR_BILLING_BLK | TVAK | MANDT | TVFS | MANDT |
| MSR_BILLING_BLK | TVAK | MSR_BILLING_BLK | TVFS | FAKSP |
| MSR_DELIVERY_BLK | TVAK | MANDT | TVLS | MANDT |
| MSR_DELIVERY_BLK | TVAK | MSR_DELIVERY_BLK | TVLS | LIFSP |
| MSR_LFART | TVAK | MSR_LFART | TVLK | LFART |
| MSR_LFART | TVAK | MANDT | TVLK | MANDT |
| MSR_SDF_AUART | TVAK | MSR_SDF_AUART | TVAK | AUART |
| MSR_SDF_AUART | TVAK | MANDT | TVAK | MANDT |
| OBJART_HIN | TVAK | MANDT | TOADV | MANDT |
| OBJART_HIN | TVAK | OBJART_HIN | TOADV | AR_OBJECT |
| OBJART_VER | TVAK | OBJART_VER | TOADV | AR_OBJECT |
| OBJART_VER | TVAK | MANDT | TOADV | MANDT |
| OICFKARTDI | TVFK | MANDT | TVFK | MANDT |
| OICFKARTDI | TVAK | OICFKARTDI | TVFK | FKART |
| OIPARVW1 | TVAK | MANDT | TPAR | MANDT |
| OIPARVW1 | TVAK | OIPARVW1 | TPAR | PARVW |
| OIPARVW2 | TVAK | MANDT | TPAR | MANDT |
| OIPARVW2 | TVAK | OIPARVW2 | TPAR | PARVW |
| OIPARVW3 | TVAK | MANDT | TPAR | MANDT |
| OIPARVW3 | TVAK | OIPARVW3 | TPAR | PARVW |
| OIPARVW4 | TVAK | MANDT | TPAR | MANDT |
| OIPARVW4 | TVAK | OIPARVW4 | TPAR | PARVW |
| OIPARVW5 | TVAK | OIPARVW5 | TPAR | PARVW |
| OIPARVW5 | TVAK | MANDT | TPAR | MANDT |
| OIPARVW6 | TVAK | MANDT | TPAR | MANDT |
| OIPARVW6 | TVAK | OIPARVW6 | TPAR | PARVW |
| OIPARVW7 | TVAK | MANDT | TPAR | MANDT |
| OIPARVW7 | TVAK | OIPARVW7 | TPAR | PARVW |
| OIPARVW8 | TVAK | OIPARVW8 | TPAR | PARVW |
| OIPARVW8 | TVAK | MANDT | TPAR | MANDT |
| OIPARVW9 | TVAK | MANDT | TPAR | MANDT |
| OIPARVW9 | TVAK | OIPARVW9 | TPAR | PARVW |
| OIPRTFNC | TVAK | MANDT | TPAR | MANDT |
| OIPRTFNC | TVAK | OIPRTFNC | TPAR | PARVW |
| OIU_FKARA | TVAK | OIU_FKARA | TVFK | FKART |
| OIU_FKARA | SYST | MANDT | TVFK | MANDT |
| PARGR | TVAK | PARGR | TVPG | PARGR |
| PARGR | TVAK | MANDT | TVPG | MANDT |
| PVBSM | TVAK | MANDT | TPVV | MANDT |
| PVBSM | TVAK | PVBSM | TPVV | PVBSM |
| RDP_PROFILE | TVAK | MANDT | L2TC_RDP_PROFILE | MANDT |
| RDP_PROFILE | TVAK | RDP_PROFILE | L2TC_RDP_PROFILE | PROFILE |
| RPART | TVAK | MANDT | TFPLA | MANDT |
| RPART | TVAK | RPART | TFPLA | FPART |
| SCHEME_GRP | TVAK | SCHEME_GRP | TVGRPS | SCHEME |
| SCHEME_GRP | TVAK | MANDT | TVGRPS | MANDT |
| STGAK | TVAK | MANDT | TVSF | MANDT |
| STGAK | TVAK | STGAK | TVSF | STGVB |
| STSMA | TVAK | MANDT | TJ20 | MANDT |
| STSMA | TVAK | STSMA | TJ20 | STSMA |
| TXTGR | TVAK | MANDT | TTXG | MANDT |
| TXTGR | 'VBBK' |  | TTXG | TDOBJECT |
| TXTGR | TVAK | TXTGR | TTXG | TXTGR |
| VARIANT | TVAK | VARIANT | SHDTVCIU | TCVARIANT |
| VPROF | TVAK | MANDT | TVVD | MANDT |
| VPROF | TVAK | VPROF | TVVD | VPROF |
| VSBED | TVAK | MANDT | TVSB | MANDT |
| VSBED | TVAK | VSBED | TVSB | VSBED |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/tvak.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
