---
table_name: VBAK
module: SD
short_description: "Sales Document: Header Data"
source_url: https://leanx.eu/en/sap/table/vbak.html
scraped_date: 2026-07-27
field_count: 247
key_field_count: 2
fk_relationship_count: 171
---

# VBAK — Sales Document: Header Data

## Overview
VBAK (Sales Document: Header Data) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link VBAK to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| VBELN | Y | VBELN_VA | VBUK | CHAR | 10 | 0 | Sales Document |
| ERDAT |  | ERDAT |  | DATS | 8 | 0 | Date on Which Record Was Created |
| ERZET |  | ERZET |  | TIMS | 6 | 0 | Entry time |
| ERNAM |  | ERNAM |  | CHAR | 12 | 0 | Name of Person who Created the Object |
| ANGDT |  | ANGDT_V |  | DATS | 8 | 0 | Quotation/Inquiry is valid from |
| BNDDT |  | BNDDT |  | DATS | 8 | 0 | Date until which bid/quotation is binding (valid-to date) |
| AUDAT |  | AUDAT |  | DATS | 8 | 0 | Document Date (Date Received/Sent) |
| VBTYP |  | VBTYP |  | CHAR | 1 | 0 | SD document category |
| TRVOG |  | TRVOG |  | CHAR | 1 | 0 | Transaction group |
| AUART |  | AUART | TVAK | CHAR | 4 | 0 | Sales Document Type |
| AUGRU |  | AUGRU | TVAU | CHAR | 3 | 0 | Order reason (reason for the business transaction) |
| GWLDT |  | GWLDT |  | DATS | 8 | 0 | Warranty Date |
| SUBMI |  | SUBMI_SD |  | CHAR | 10 | 0 | Collective number (SD) |
| LIFSK |  | LIFSK | TVLS | CHAR | 2 | 0 | Delivery block (document header) |
| FAKSK |  | FAKSK | TVFS | CHAR | 2 | 0 | Billing block in SD document |
| NETWR |  | NETWR_AK |  | CURR | 15 | 2 | Net Value of the Sales Order in Document Currency |
| WAERK |  | WAERK | TCURC | CUKY | 5 | 0 | SD Document Currency |
| VKORG |  | VKORG | TVKO | CHAR | 4 | 0 | Sales Organization |
| VTWEG |  | VTWEG | TVKOV | CHAR | 2 | 0 | Distribution Channel |
| SPART |  | SPART | TVTA | CHAR | 2 | 0 | Division |
| VKGRP |  | VKGRP | TVBVK | CHAR | 3 | 0 | Sales Group |
| VKBUR |  | VKBUR | TVKBZ | CHAR | 4 | 0 | Sales Office |
| GSBER |  | GSBER | TGSB | CHAR | 4 | 0 | Business Area |
| GSKST |  | GSKST | TGSB | CHAR | 4 | 0 | Business area from cost center |
| GUEBG |  | GUEBG |  | DATS | 8 | 0 | Valid-from date (outline agreements, product proposals) |
| GUEEN |  | GUEEN |  | DATS | 8 | 0 | Valid-to date (outline agreements, product proposals) |
| KNUMV |  | KNUMV |  | CHAR | 10 | 0 | Number of the document condition |
| VDATU |  | EDATU_VBAK |  | DATS | 8 | 0 | Requested delivery date |
| VPRGR |  | PRGRS_VBAK |  | CHAR | 1 | 0 | Proposed date type |
| AUTLF |  | AUTLF |  | CHAR | 1 | 0 | Complete delivery defined for each sales order? |
| VBKLA |  | VBKLA |  | CHAR | 9 | 0 | Original system with release and transaction control |
| VBKLT |  | VBKLT |  | CHAR | 1 | 0 | SD document indicator |
| KALSM |  | KALSMASD | T683 | CHAR | 6 | 0 | Sales and Distribution: Pricing Procedure in Pricing |
| VSBED |  | VSBED | TVSB | CHAR | 2 | 0 | Shipping Conditions |
| FKARA |  | FKARA | TVFK | CHAR | 4 | 0 | Proposed billing type for an order-related billing document |
| AWAHR |  | AWAHR_AK |  | NUMC | 3 | 0 | Sales probability |
| KTEXT |  | KTEXT_V |  | CHAR | 40 | 0 | Search term for product proposal |
| BSTNK |  | BSTNK |  | CHAR | 20 | 0 | Customer purchase order number |
| BSARK |  | BSARK | T176 | CHAR | 4 | 0 | Customer purchase order type |
| BSTDK |  | BSTDK |  | DATS | 8 | 0 | Customer purchase order date |
| BSTZD |  | BSTZD |  | CHAR | 4 | 0 | Purchase order number supplement |
| IHREZ |  | IHREZ |  | CHAR | 12 | 0 | Your Reference |
| BNAME |  | BNAME_V |  | CHAR | 35 | 0 | Name of orderer |
| TELF1 |  | TELF1_VP |  | CHAR | 16 | 0 | Telephone Number |
| MAHZA |  | MAHZA |  | DEC | 3 | 0 | Number of contacts from the customer |
| MAHDT |  | MAHDT |  | DATS | 8 | 0 | Last customer contact date |
| KUNNR |  | KUNAG | KNA1 | CHAR | 10 | 0 | Sold-to party |
| KOSTL |  | KOSTL |  | CHAR | 10 | 0 | Cost Center |
| STAFO |  | STAFO |  | CHAR | 6 | 0 | Update group for statistics update |
| STWAE |  | STWAE | TCURC | CUKY | 5 | 0 | Statistics currency |
| AEDAT |  | AEDAT |  | DATS | 8 | 0 | Changed On |
| KVGR1 |  | KVGR1 | TVV1 | CHAR | 3 | 0 | Customer group 1 |
| KVGR2 |  | KVGR2 | TVV2 | CHAR | 3 | 0 | Customer group 2 |
| KVGR3 |  | KVGR3 | TVV3 | CHAR | 3 | 0 | Customer group 3 |
| KVGR4 |  | KVGR4 | TVV4 | CHAR | 3 | 0 | Customer group 4 |
| KVGR5 |  | KVGR5 | TVV5 | CHAR | 3 | 0 | Customer group 5 |
| KNUMA |  | KNUMA | KONA | CHAR | 10 | 0 | Agreement (various conditions grouped together) |
| KOKRS |  | KOKRS | TKA01 | CHAR | 4 | 0 | Controlling Area |
| PS_PSP_PNR |  | PS_PSP_PNR | PRPS | NUMC | 8 | 0 | Work Breakdown Structure Element (WBS Element) |
| KURST |  | KURST | TCURV | CHAR | 4 | 0 | Exchange Rate Type |
| KKBER |  | KKBER | T014 | CHAR | 4 | 0 | Credit control area |
| KNKLI |  | KNKLI | KNA1 | CHAR | 10 | 0 | Customer's account number with credit limit reference |
| GRUPP |  | GRUPP_CM |  | CHAR | 4 | 0 | Customer Credit Group |
| SBGRP |  | SBGRP_CM | T024B | CHAR | 3 | 0 | Credit representative group for credit management |
| CTLPC |  | CTLPC_CM | T691A | CHAR | 3 | 0 | Credit management: Risk category |
| CMWAE |  | WAERS_CM | TCURC | CUKY | 5 | 0 | Currency key of credit control area |
| CMFRE |  | CMFRE |  | DATS | 8 | 0 | Release date of the document determined by credit management |
| CMNUP |  | CMNUP |  | DATS | 8 | 0 | Date of next credit check of document |
| CMNGV |  | CMNGV |  | DATS | 8 | 0 | Next date |
| AMTBL |  | AMTBL_CM |  | CURR | 15 | 2 | Released credit value of the document |
| HITYP_PR |  | HITYP_PR | THIT | CHAR | 1 | 0 | Hierarchy type for pricing |
| ABRVW |  | ABRVW | TVLV | CHAR | 3 | 0 | Usage Indicator |
| ABDIS |  | ABDIS |  | CHAR | 1 | 0 | MRP for delivery schedule types |
| VGBEL |  | VGBEL | VBUK | CHAR | 10 | 0 | Document number of the reference document |
| OBJNR |  | OBJKO | ONR00 | CHAR | 22 | 0 | Object number at header level |
| BUKRS_VF |  | BUKRS_VF | T001 | CHAR | 4 | 0 | Company code to be billed |
| TAXK1 |  | TAXK1_AK |  | CHAR | 1 | 0 | Alternative tax classification |
| TAXK2 |  | TAXK2 |  | CHAR | 1 | 0 | Tax classification 2 for customer |
| TAXK3 |  | TAXK3 |  | CHAR | 1 | 0 | Tax classification 3 for customer |
| TAXK4 |  | TAXK4 |  | CHAR | 1 | 0 | Tax Classification 4 Customer |
| TAXK5 |  | TAXK5 |  | CHAR | 1 | 0 | Tax classification 5 for customer |
| TAXK6 |  | TAXK6 |  | CHAR | 1 | 0 | Tax classification 6 for customer |
| TAXK7 |  | TAXK7 |  | CHAR | 1 | 0 | Tax classification 7 for customer |
| TAXK8 |  | TAXK8 |  | CHAR | 1 | 0 | Tax classification 8 for customer |
| TAXK9 |  | TAXK9 |  | CHAR | 1 | 0 | Tax classification 9 for customer |
| XBLNR |  | XBLNR_V1 |  | CHAR | 16 | 0 | Reference Document Number |
| ZUONR |  | ORDNR_V |  | CHAR | 18 | 0 | Assignment number |
| VGTYP |  | VBTYP_V |  | CHAR | 1 | 0 | Document category of preceding SD document |
| KALSM_CH |  | KALSMA_CH | T683 | CHAR | 6 | 0 | Search procedure for batch determination |
| AGRZR |  | AGRZR |  | NUMC | 2 | 0 | Accrual period for order-related billing docs.to be accrued |
| AUFNR |  | AUFNR | AUFK | CHAR | 12 | 0 | Order Number |
| QMNUM |  | QMNUM | QMEL | CHAR | 12 | 0 | Notification No |
| VBELN_GRP |  | VBELN_GRP |  | CHAR | 10 | 0 | Mster contract number |
| SCHEME_GRP |  | SCHEME_GRP | TVGRPS | CHAR | 4 | 0 | Referencing requirement: Procedure |
| ABRUF_PART |  | ABRUF_PART |  | CHAR | 1 | 0 | Check partner authorizations |
| ABHOD |  | ABHOD |  | DATS | 8 | 0 | Pick up date |
| ABHOV |  | ABHOZ |  | TIMS | 6 | 0 | Pick up time |
| ABHOB |  | ABHOZ |  | TIMS | 6 | 0 | Pick up time |
| RPLNR |  | RPLNR | FPLA | CHAR | 10 | 0 | Number of payment card plan type |
| VZEIT |  | EZEIT_VBAK |  | TIMS | 6 | 0 | Proposed schedule line time (local with ref. to sales org.) |
| STCEG_L |  | LAND1TX | T005 | CHAR | 3 | 0 | Tax Destination Country |
| LANDTX |  | LANDTX | T005 | CHAR | 3 | 0 | Tax departure country |
| XEGDR |  | XEGDR |  | CHAR | 1 | 0 | Indicator: Triangular deal within the EU ? |
| ENQUEUE_GRP |  | ENQUEUE_GRP |  | CHAR | 1 | 0 | Block master contr. until all lower level contracts updated |
| DAT_FZAU |  | DAT_FZAU |  | DATS | 8 | 0 | Cml delivery order qty date |
| FMBDAT |  | MBDAT |  | DATS | 8 | 0 | Material Staging/Availability Date |
| VSNMR_V |  | VSNMR_V |  | CHAR | 12 | 0 | Sales document version number |
| HANDLE |  | TSEGGUID_VBAK |  | CHAR | 22 | 0 | International unique key for VBAK-VBELN |
| PROLI |  | ADGE_PROLI | TDGC5 | CHAR | 3 | 0 | Dangerous Goods Management Profile in SD Documents |
| CONT_DG |  | ADGE_NCDG |  | CHAR | 1 | 0 | Indicator: Document contains dangerous goods |
| CRM_GUID |  | CHAR70 |  | CHAR | 70 | 0 | Character field, length 70 |
| UPD_TMSTMP |  | TIMESTAMPL |  | DEC | 21 | 7 | UTC Time Stamp in Long Form (YYYYMMDDhhmmssmmmuuun) |
| MSR_ID |  | MSR_PROCESS_ID |  | CHAR | 10 | 0 | Process Identification Number |
| TM_CTRL_KEY |  | TM_CTRL_KEY |  | CHAR | 4 | 0 | Control Key for Document Transfer to TM |
| HANDOVERLOC |  | HANDOVER_LOC |  | CHAR | 10 | 0 | Location for a physical handover of goods |
| /XLSO/SO_VALD_FM |  | DATS |  | DATS | 8 | 0 | Field of type DATS |
| /XLSO/SO_VALD_TO |  | DATS |  | DATS | 8 | 0 | Field of type DATS |
| /XLSO/PAYMENT_OP |  | /XLSO/E_PAY_METHOD |  | CHAR | 2 | 0 | Payment Method |
| /XLSO/TRANS_CTXT |  | /XLSO/E_TRANS_CTXT |  | NUMC | 8 | 0 | Transaction Context GUID |
| /XLSO/CATALOG_ID |  | WMINR |  | CHAR | 10 | 0 | Product catalog number |
| /XLSO/VARIANT_ID |  | WMVARD |  | CHAR | 3 | 0 | Product catalog variant |
| PSM_BUDAT |  | PSM_BUDAT |  | DATS | 8 | 0 | Posting Date in the Document |
| SWENR |  | HB_SWENR | VIOB01 | CHAR | 8 | 0 | Business Entity Number |
| SMENR |  | HB_SMENR | VIMI01 | CHAR | 8 | 0 | Number of Sales Unit |
| PHASE |  | HB_SPHSE | HBSSPH | CHAR | 11 | 0 | Sales Phase |
| MTLAUR |  | HB_MTLAUR | CHBSNCM | CHAR | 1 | 0 | Marker for Low Income Housing |
| STAGE |  | HB_STAGE |  | INT4 | 10 | 0 | Construction Stage |
| HB_CONT_REASON |  | HB_CONT | HBSCREASON | CHAR | 2 | 0 | Contingency data |
| HB_EXPDATE |  | HB_EXP |  | DATS | 8 | 0 | Expiration date |
| HB_RESDATE |  | HB_RES |  | DATS | 8 | 0 | Resolution date |
| MILL_APPL_ID |  | MILL_APPL_ID |  | CHAR | 2 | 0 | Application ID Category for Configuration |
| OID_EXTBOL |  | OID_EXTBOL |  | CHAR | 16 | 0 | External bill of lading |
| OID_MISCDL |  | OID_MISCDL |  | CHAR | 16 | 0 | Miscellaneous delivery number |
| OIDMSG_SHP |  | OIDMSG_SHP |  | CHAR | 1 | 0 | Message type for contract restrictions ship-to party |
| OIDSTS_SHP |  | OIDSTS_SHP |  | CHAR | 1 | 0 | Status of contract restriction for ship-to party |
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
| OIINEX |  | OIH_INEX | OIH16 | CHAR | 2 | 0 | Code for internal or external excise duty rate determination |
| OIISOIL |  | OID_ISOIL |  | CHAR | 1 | 0 | Sales order created by IS-Oil: X=Yes BLANK=No |
| OIPTRFNC |  | OID_PTRFNC |  | CHAR | 2 | 0 | Partner function |
| OIPARTNR |  | OID_PARTNR |  | CHAR | 10 | 0 | Customer name (sold-to party or ship-to party) |
| OILASTOR |  | OID_LASTOR |  | CHAR | 10 | 0 | Last order number |
| OIDRC |  | OIC_DRC | OICDC | CHAR | 5 | 0 | Differential Reference Code (DRC) |
| OIEXGNUM |  | OIA_EXGNUM | OIA01 | CHAR | 10 | 0 | Exchange agreement number |
| OIEXGTYP |  | OIA_EXGTYP | TOIA2 | CHAR | 4 | 0 | Exchange type |
| OICHEADOFF |  | KNRZE |  | CHAR | 10 | 0 | Head office account number (in branch accounts) |
| OIPBL |  | OIF_PBLNR | OIFSPBL | CHAR | 10 | 0 | Business location identifier (IS-Oil MRN) |
| OIDRESTR |  | OIDRESTR |  | CHAR | 1 | 0 | Contract restrictions flag |
| OIDMSG_PRD |  | OIDMSG_PRD |  | CHAR | 1 | 0 | Message type for product with contract restrictions |
| OIDMSG_QTY |  | OIDMSG_QTY |  | CHAR | 1 | 0 | Message type for contract restrictions quantity |
| OIDMSG_UOM |  | OIDMSG_UOM |  | CHAR | 1 | 0 | Message type for contract restrictions unit of measure |
| OIDMSG_DAT |  | OIDMSG_DAT |  | CHAR | 1 | 0 | Message type for contract restrictions validity period |
| OIDMSG_TRM |  | OIDMSG_TRM |  | CHAR | 1 | 0 | Message type for contract restrictions payment terms |
| OICNTPER |  | OID_CNTPER |  | CHAR | 35 | 0 | Contact person |
| OICNTNTE |  | OID_CNTNTE |  | CHAR | 35 | 0 | Contact note |
| OICNTPHO |  | OID_CNTPHO |  | CHAR | 16 | 0 | Contact tel. number |
| OID_SORTL |  | OID_SORTL |  | NUMC | 10 | 0 | Descending sort key for sales orders (converted date) |
| OID_SORT2 |  | OID_SORT2 |  | NUMC | 10 | 0 | Descending sort key for sales orders (converted time) |
| OICFKARTDI |  | OICFKARTDI |  | CHAR | 4 | 0 | Differential invoice billing type proposal |
| OIAEVGTYPE |  | OIA_EVTYPE |  | CHAR | 1 | 0 | Evergreen type |
| OIU_CT_TYPE_CD |  | OIU_CT_TYPE_CD | OIU_CM_CTTYP | CHAR | 2 | 0 | Contract Type |
| OIU_CUST_VEND_CD |  | OIU_CUST_VEND_CD |  | CHAR | 1 | 0 | Customer/Vendor Indicator |
| OIU_APPR_FL |  | OIU_APPL_FL |  | CHAR | 1 | 0 | Approval indicator |
| OIU_APPR_DT |  | OIU_APPR_DT |  | DATS | 8 | 0 | Approval Date |
| OIU_EXEC_DT |  | OIU_EXEC_DT |  | DATS | 8 | 0 | Contract Execution Date |
| OIU_STD_CT_FL |  | OIU_STD_CT_FL |  | CHAR | 1 | 0 | Standard Contract Flag |
| OIU_PREV_CT_NO |  | OIU_PREV_CT_NO |  | CHAR | 10 | 0 | Old / Previous Contract Number |
| OIU_GPLT_COMPANY |  | OIU_GPLT_BUKRS | T001 | CHAR | 4 | 0 | Gas Plant Company |
| OIU_GPLT_VNAME |  | OIU_GPLT_VNAME | OIU_DO_JV | CHAR | 6 | 0 | Gas Plant Venture |
| OIU_GPLT_DOI_NO |  | OIU_GPLT_DOI_NO |  | CHAR | 5 | 0 | Gasplant DOI No |
| OIU_MK_REP_NO |  | OIU_MK_REP_NO |  | CHAR | 10 | 0 | Marketing Representative No |
| OIU_MK_REP_ISQ |  | OIU_MK_REP_ISQ_NO |  | CHAR | 2 | 0 | Marketing Representative Interest Sequence No |
| OIU_DEST_SALE_CD |  | OIU_DEST_SALE_CD |  | CHAR | 1 | 0 | Plant Destination Of Product Sale Codes |
| OIU_LIFE_LSE_FL |  | OIU_LIFE_LSE_FL |  | CHAR | 1 | 0 | Life Lease Flag |
| OIU_INV_NO |  | OIU_INV_NO |  | CHAR | 6 | 0 | Contract Invoice Number |
| OIU_INV_FL |  | OIU_INV_FL |  | CHAR | 1 | 0 | Invoice Flag |
| OIU_OBLIG_DT |  | OIU_OBLIG_DT |  | DATS | 8 | 0 | Obligation Date |
| OIU_DESK_CD |  | OIU_DESK_CD |  | CHAR | 3 | 0 | Desk Codes |
| OIU_EIA_GINA_CD |  | OIU_EIA_GINA_CD |  | CHAR | 2 | 0 | Energy Information Agency Report Code |
| OIU_CT_STATUS_CD |  | OIU_CT_STATUS_CD |  | CHAR | 2 | 0 | Contract Status Code |
| OIU_SPOT_TERM_CD |  | OIU_SPOT_TERM_CD |  | CHAR | 1 | 0 | Spot/Term |
| OIU_STNDEDQ_CD |  | OIU_STNDEDQ_CD |  | CHAR | 1 | 0 | Varying/Equ Daily Qu |
| OIU_IOTR_FL |  | OIU_IOTR_FL |  | CHAR | 1 | 0 | Price includes Tax Reimbursement. |
| OIU_INTRA_INTER |  | OIU_INTRA_INTER_CD |  | CHAR | 1 | 0 | Boundary (Intra/Inter) Codes |
| OIU_EXRES_SPLT |  | OIU_EXRES_SPLT_CD |  | CHAR | 1 | 0 | Excess Residue Return (Before/After) Lease Plant Split Code |
| OIU_EVGN_FL |  | OIU_EVGN_FL |  | CHAR | 1 | 0 | Evergreen Flag |
| OIU_EVGNPD_BAS |  | OIU_EVGNPD_BAS_CD |  | CHAR | 2 | 0 | Evergreen Period Basis |
| OIU_EVGN_PERD_QY |  | OIU_EVGN_PERD_QY |  | NUMC | 3 | 0 | Evergreen Period Duration |
| OIU_PREIM_TM_CD |  | OIU_PREIM_TM_CD |  | CHAR | 2 | 0 | Primary Term Basis |
| OIU_PRIM_TM_QY |  | OIU_PRIM_TM_QY |  | NUMC | 3 | 0 | Primary Term Length |
| OIU_SEC_TM_CD |  | OIU_SEC_TM_CD |  | CHAR | 2 | 0 | Secondary Term Basis |
| OIU_SEC_TM_QY |  | OIU_SEC_TM_QY |  | NUMC | 3 | 0 | Secondary Term Length |
| OIU_EXP_NOTIF_DT |  | OIU_EXP_NOTIF_DT |  | DATS | 8 | 0 | Expiration Notification Date |
| OIU_INTIT_RDT_DT |  | OIU_INTIT_RDT_DT |  | DATS | 8 | 0 | Initial Redetermination Date |
| OIU_NEXT_RDT_DT |  | OIU_NEXT_RDT_DT |  | DATS | 8 | 0 | Next redetermination date |
| OIU_RTC_DT |  | OIU_RTC_DT |  | DATS | 8 | 0 | Right to cancel date |
| OIU_RDT_N_PERD |  | OIU_RDT_N_PERD_QY |  | QUAN | 13 | 3 | Re-determination Notification Period (in Days) |
| OIU_RDT_REFQ_CD |  | OIU_RDT_REFQ_CD |  | CHAR | 2 | 0 | Redetermination Frequency Code |
| OIU_RTF_CD |  | OIU_RTF_DT |  | DATS | 8 | 0 | Ratification Date |
| OIU_IMB_PRVSN_FL |  | OIU_IMB_PRVSN_FL |  | CHAR | 1 | 0 | Imbalance Provision Flag |
| OIU_FFEE_RMB_FL |  | OIU_FFEE_RMB_FL |  | CHAR | 1 | 0 | Filing Fee Reimbursement Flag |
| OIU_FIRM_INTRPT |  | OIU_FIRM_INTRPT_CD |  | CHAR | 1 | 0 | Firm/Interruptable Code |
| OIU_BAL_BAS_CD |  | OIU_BAL_BAS_CD |  | CHAR | 1 | 0 | Balancing Basis Code |
| OIU_PNTY_BAS_CD |  | OIU_PNTY_BAS_CD |  | CHAR | 1 | 0 | Penalty Basis Code |
| OIU_TRANSP_BA |  | OIU_TRANSP_BAS_CD |  | CHAR | 1 | 0 | Transportation Basis Code |
| OIU_DLY_MAX_T_QY |  | OIU_DLY_MAX_T_QY |  | QUAN | 13 | 3 | Daily Maximum Transport Quantity |
| OIU_PRCS_FL |  | OIU_PRCS_FL |  | CHAR | 1 | 0 | Processing Flag |
| OIU_SPR_FL |  | OIU_SPR_FL |  | CHAR | 1 | 0 | Separation Flag |
| OIU_DEHYD_FL |  | OIU_DEHYD_FL |  | CHAR | 1 | 0 | Dehydration Flag |
| OIU_COMPR_FL |  | OIU_COMPR_FL |  | CHAR | 1 | 0 | Compression Flag |
| OIU_PYMT_METH_CD |  | OIU_PYMT_METH_CD |  | CHAR | 1 | 0 | Payment Method Code |
| OIU_CON_MATNR |  | OIU_CON_MATNR |  | CHAR | 18 | 0 | Contaminant material |
| OIU_CON_MAX_QY |  | OIU_CON_MAX_QY |  | NUMC | 3 | 0 | Contaminant Percent |
| OIU_AFFIL_FL |  | OIU_AFFIL_FL |  | CHAR | 1 | 0 | Affiliate Flag |
| OIU_MMS_TYPE_CD |  | OIUREP_MMS_2014_SALES_TYPE_CD | OIUREP_SALESTY | CHAR | 4 | 0 | Production: MMS-2014 - Sales Type Code |
| OIU_MMS_ETPAY_FL |  | OIUREP_MMS_2014_CT_EST_PAY_FL |  | CHAR | 1 | 0 | MMS-2014: Contracts with Estimated Payment |
| OIUH_CT_NO |  | OIUH_CT_NO |  | CHAR | 6 | 0 | Contract Number |
| TAS |  | FMFG_TAS |  | CHAR | 30 | 0 | Treasury Account Symbol |
| BETC |  | FMFG_BETC |  | CHAR | 10 | 0 | Business Event Type Code |
| MOD_ALLOW |  | FMFG_MOD_ALLOW |  | CHAR | 1 | 0 | Modification Allowed |
| CANCEL_ALLOW |  | FMFG_CANCEL_ALLOW |  | CHAR | 1 | 0 | Cancellation Allowed |
| PAY_METHOD |  | DZWELS |  | CHAR | 10 | 0 | List of the Payment Methods to be Considered |
| BPN |  | FMFG_BPN | T880 | CHAR | 6 | 0 | Business Partner Number |
| REP_FREQ |  | FMFG_REP_FREQ |  | CHAR | 3 | 0 | Reporting Frequency |
| LOGSYSB |  | LOGSYSB |  | CHAR | 10 | 0 | Logical system with which document was created |
| KALCD |  | KALCD |  | CHAR | 6 | 0 | Procedure for Campaign Determination |
| MULTI |  | CMPC_MULT_CAMPAIGN |  | CHAR | 1 | 0 | Multiple Campaigns/Trade Promotions Active Indicator |
| SPPAYM |  | SPPAYM |  | CHAR | 2 | 0 | Payment Form for Special Payment Method |
| WTYSC_CLM_HDR |  | WTYSC_CLM_HDR |  | CHAR | 16 | 0 | Claim header |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| ABRVW | VBAK | MANDT | TVLV | MANDT |
| ABRVW | VBAK | ABRVW | TVLV | ABRVW |
| AUART | VBAK | MANDT | TVAK | MANDT |
| AUART | VBAK | AUART | TVAK | AUART |
| AUFNR | VBAK | MANDT | AUFK | MANDT |
| AUFNR | VBAK | AUFNR | AUFK | AUFNR |
| AUGRU | VBAK | AUGRU | TVAU | AUGRU |
| AUGRU | VBAK | MANDT | TVAU | MANDT |
| BPN | VBAK | MANDT | T880 | MANDT |
| BPN | VBAK | BPN | T880 | RCOMP |
| BSARK | VBAK | MANDT | T176 | MANDT |
| BSARK | VBAK | BSARK | T176 | BSARK |
| BUKRS_VF | VBAK | MANDT | T001 | MANDT |
| BUKRS_VF | VBAK | BUKRS_VF | T001 | BUKRS |
| CMWAE | VBAK | CMWAE | TCURC | WAERS |
| CMWAE | VBAK | MANDT | TCURC | MANDT |
| CTLPC | VBAK | CTLPC | T691A | CTLPC |
| CTLPC | VBAK | KKBER | T691A | KKBER |
| CTLPC | VBAK | MANDT | T691A | MANDT |
| FAKSK | VBAK | MANDT | TVFS | MANDT |
| FAKSK | VBAK | FAKSK | TVFS | FAKSP |
| FKARA | VBAK | FKARA | TVFK | FKART |
| FKARA | VBAK | MANDT | TVFK | MANDT |
| GSBER | VBAK | MANDT | TGSB | MANDT |
| GSBER | VBAK | GSBER | TGSB | GSBER |
| GSKST | VBAK | MANDT | TGSB | MANDT |
| GSKST | VBAK | GSKST | TGSB | GSBER |
| HB_CONT_REASON | * |  | HBSCREASON | MANDT |
| HB_CONT_REASON | VBAK | HB_CONT_REASON | HBSCREASON | HB_CONT |
| HITYP_PR | VBAK | MANDT | THIT | MANDT |
| HITYP_PR | VBAK | HITYP_PR | THIT | HITYP |
| KALSM | VBAK | MANDT | T683 | MANDT |
| KALSM | T681V | KVEWE | T683 | KVEWE |
| KALSM | T681A | KAPPL | T683 | KAPPL |
| KALSM | VBAK | KALSM | T683 | KALSM |
| KALSM_CH | VBAK | MANDT | T683 | MANDT |
| KALSM_CH | T681V | KVEWE | T683 | KVEWE |
| KALSM_CH | T681A | KAPPL | T683 | KAPPL |
| KALSM_CH | VBAK | KALSM_CH | T683 | KALSM |
| KKBER | VBAK | MANDT | T014 | MANDT |
| KKBER | VBAK | KKBER | T014 | KKBER |
| KNKLI | VBAK | MANDT | KNA1 | MANDT |
| KNKLI | VBAK | KNKLI | KNA1 | KUNNR |
| KNUMA | VBAK | MANDT | KONA | MANDT |
| KNUMA | VBAK | KNUMA | KONA | KNUMA |
| KOKRS | VBAK | KOKRS | TKA01 | KOKRS |
| KOKRS | VBAK | MANDT | TKA01 | MANDT |
| KUNNR | VBAK | MANDT | KNA1 | MANDT |
| KUNNR | VBAK | KUNNR | KNA1 | KUNNR |
| KURST | VBAK | KURST | TCURV | KURST |
| KURST | VBAK | MANDT | TCURV | MANDT |
| KVGR1 | VBAK | MANDT | TVV1 | MANDT |
| KVGR1 | VBAK | KVGR1 | TVV1 | KVGR1 |
| KVGR2 | VBAK | MANDT | TVV2 | MANDT |
| KVGR2 | VBAK | KVGR2 | TVV2 | KVGR2 |
| KVGR3 | VBAK | KVGR3 | TVV3 | KVGR3 |
| KVGR3 | VBAK | MANDT | TVV3 | MANDT |
| KVGR4 | VBAK | MANDT | TVV4 | MANDT |
| KVGR4 | VBAK | KVGR4 | TVV4 | KVGR4 |
| KVGR5 | VBAK | MANDT | TVV5 | MANDT |
| KVGR5 | VBAK | KVGR5 | TVV5 | KVGR5 |
| LANDTX | VBAK | MANDT | T005 | MANDT |
| LANDTX | VBAK | LANDTX | T005 | LAND1 |
| LIFSK | VBAK | LIFSK | TVLS | LIFSP |
| LIFSK | VBAK | MANDT | TVLS | MANDT |
| MANDT | VBAK | MANDT | T000 | MANDT |
| MTLAUR | * |  | CHBSNCM | MANDT |
| MTLAUR | VBAK | MTLAUR | CHBSNCM | INCOME |
| OBJNR | VBAK | MANDT | ONR00 | MANDT |
| OBJNR | VBAK | OBJNR | ONR00 | OBJNR |
| OIC_DCITYC | VBAK | OIC_DCITYC | T005G | CITYC |
| OIC_DCITYC | SYST | MANDT | T005G | MANDT |
| OIC_DCITYC | VBAK | OIC_DLAND1 | T005G | LAND1 |
| OIC_DCITYC | VBAK | OIC_DREGIO | T005G | REGIO |
| OIC_DCOUNC | VBAK | OIC_DLAND1 | T005E | LAND1 |
| OIC_DCOUNC | VBAK | OIC_DREGIO | T005E | REGIO |
| OIC_DCOUNC | VBAK | OIC_DCOUNC | T005E | COUNC |
| OIC_DCOUNC | SYST | MANDT | T005E | MANDT |
| OIC_DLAND1 | VBAK | OIC_DLAND1 | T005 | LAND1 |
| OIC_DLAND1 | SYST | MANDT | T005 | MANDT |
| OIC_DREGIO | VBAK | OIC_DLAND1 | T005S | LAND1 |
| OIC_DREGIO | VBAK | OIC_DREGIO | T005S | BLAND |
| OIC_DREGIO | SYST | MANDT | T005S | MANDT |
| OIC_LIFNR | SYST | MANDT | LFA1 | MANDT |
| OIC_LIFNR | VBAK | OIC_LIFNR | LFA1 | LIFNR |
| OIC_MOT | SYST | MANDT | TVTR | MANDT |
| OIC_MOT | VBAK | OIC_MOT | TVTR | VKTRA |
| OIC_OCITYC | SYST | MANDT | T005G | MANDT |
| OIC_OCITYC | VBAK | OIC_OLAND1 | T005G | LAND1 |
| OIC_OCITYC | VBAK | OIC_OREGIO | T005G | REGIO |
| OIC_OCITYC | VBAK | OIC_OCITYC | T005G | CITYC |
| OIC_OCOUNC | VBAK | OIC_OREGIO | T005E | REGIO |
| OIC_OCOUNC | VBAK | OIC_OCOUNC | T005E | COUNC |
| OIC_OCOUNC | SYST | MANDT | T005E | MANDT |
| OIC_OCOUNC | VBAK | OIC_OLAND1 | T005E | LAND1 |
| OIC_OLAND1 | SYST | MANDT | T005 | MANDT |
| OIC_OLAND1 | VBAK | OIC_OLAND1 | T005 | LAND1 |
| OIC_OREGIO | SYST | MANDT | T005S | MANDT |
| OIC_OREGIO | VBAK | OIC_OLAND1 | T005S | LAND1 |
| OIC_OREGIO | VBAK | OIC_OREGIO | T005S | BLAND |
| OIDRC | VBAK | MANDT | OICDC | MANDT |
| OIDRC | VBAK | OIDRC | OICDC | OIDRC |
| OIEXGNUM | VBAK | MANDT | OIA01 | MANDT |
| OIEXGNUM | VBAK | OIEXGNUM | OIA01 | EXGNUM |
| OIEXGTYP | VBAK | MANDT | TOIA2 | MANDT |
| OIEXGTYP | VBAK | OIEXGTYP | TOIA2 | EXGTYP |
| OIINEX | VBAK | OIINEX | OIH16 | INEX |
| OIINEX | VBAK | MANDT | OIH16 | MANDT |
| OIPBL | VBAK | MANDT | OIFSPBL | MANDT |
| OIPBL | VBAK | OIPBL | OIFSPBL | PBLNR |
| OIU_CT_TYPE_CD | VBAK | OIU_CT_TYPE_CD | OIU_CM_CTTYP | CT_TYPE_CD |
| OIU_GPLT_COMPANY | SYST | MANDT | T001 | MANDT |
| OIU_GPLT_COMPANY | VBAK | OIU_GPLT_COMPANY | T001 | BUKRS |
| OIU_GPLT_VNAME | VBAK | OIU_GPLT_COMPANY | OIU_DO_JV | BUKRS |
| OIU_GPLT_VNAME | VBAK | OIU_GPLT_VNAME | OIU_DO_JV | VNAME |
| OIU_GPLT_VNAME | SYST | MANDT | OIU_DO_JV | MANDT |
| OIU_MMS_TYPE_CD | SYST | MANDT | OIUREP_SALESTY | MANDT |
| OIU_MMS_TYPE_CD | VBAK | OIU_MMS_TYPE_CD | OIUREP_SALESTY | SALES_TYPE_CD |
| PHASE | VBAK | PHASE | HBSSPH | PHASE |
| PHASE | * |  | HBSSPH | MANDT |
| PHASE | * |  | HBSSPH | BUKRS |
| PHASE | VBAK | SWENR | HBSSPH | SWENR |
| PROLI | VBAK | MANDT | TDGC5 | MANDT |
| PROLI | VBAK | PROLI | TDGC5 | PROLI |
| PS_PSP_PNR | VBAK | MANDT | PRPS | MANDT |
| PS_PSP_PNR | VBAK | PS_PSP_PNR | PRPS | PSPNR |
| QMNUM | VBAK | MANDT | QMEL | MANDT |
| QMNUM | VBAK | QMNUM | QMEL | QMNUM |
| RPLNR | VBAK | MANDT | FPLA | MANDT |
| RPLNR | VBAK | RPLNR | FPLA | FPLNR |
| SBGRP | VBAK | MANDT | T024B | MANDT |
| SBGRP | VBAK | SBGRP | T024B | SBGRP |
| SBGRP | VBAK | KKBER | T024B | KKBER |
| SCHEME_GRP | VBAK | MANDT | TVGRPS | MANDT |
| SCHEME_GRP | VBAK | SCHEME_GRP | TVGRPS | SCHEME |
| SMENR | VBAK | SWENR | VIMI01 | SWENR |
| SMENR | VBAK | SMENR | VIMI01 | SMENR |
| SMENR | * |  | VIMI01 | MANDT |
| SMENR | * |  | VIMI01 | BUKRS |
| SPART | VBAK | MANDT | TVTA | MANDT |
| SPART | VBAK | VKORG | TVTA | VKORG |
| SPART | VBAK | VTWEG | TVTA | VTWEG |
| SPART | VBAK | SPART | TVTA | SPART |
| STCEG_L | VBAK | MANDT | T005 | MANDT |
| STCEG_L | VBAK | STCEG_L | T005 | LAND1 |
| STWAE | VBAK | MANDT | TCURC | MANDT |
| STWAE | VBAK | STWAE | TCURC | WAERS |
| SWENR | * |  | VIOB01 | MANDT |
| SWENR | * |  | VIOB01 | BUKRS |
| SWENR | VBAK | SWENR | VIOB01 | SWENR |
| VBELN | VBAK | MANDT | VBUK | MANDT |
| VBELN | VBAK | VBELN | VBUK | VBELN |
| VGBEL | VBAK | MANDT | VBUK | MANDT |
| VGBEL | VBAK | VGBEL | VBUK | VBELN |
| VKBUR | VBAK | MANDT | TVKBZ | MANDT |
| VKBUR | VBAK | VKORG | TVKBZ | VKORG |
| VKBUR | VBAK | VTWEG | TVKBZ | VTWEG |
| VKBUR | VBAK | SPART | TVKBZ | SPART |
| VKBUR | VBAK | VKBUR | TVKBZ | VKBUR |
| VKGRP | VBAK | MANDT | TVBVK | MANDT |
| VKGRP | VBAK | VKBUR | TVBVK | VKBUR |
| VKGRP | VBAK | VKGRP | TVBVK | VKGRP |
| VKORG | VBAK | VKORG | TVKO | VKORG |
| VKORG | VBAK | MANDT | TVKO | MANDT |
| VSBED | VBAK | MANDT | TVSB | MANDT |
| VSBED | VBAK | VSBED | TVSB | VSBED |
| VTWEG | VBAK | MANDT | TVKOV | MANDT |
| VTWEG | VBAK | VKORG | TVKOV | VKORG |
| VTWEG | VBAK | VTWEG | TVKOV | VTWEG |
| WAERK | VBAK | MANDT | TCURC | MANDT |
| WAERK | VBAK | WAERK | TCURC | WAERS |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/vbak.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
