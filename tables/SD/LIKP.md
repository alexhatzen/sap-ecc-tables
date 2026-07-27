---
table_name: LIKP
module: SD
short_description: "SD Document: Delivery Header Data"
source_url: https://leanx.eu/en/sap/table/likp.html
scraped_date: 2026-07-27
field_count: 210
key_field_count: 2
fk_relationship_count: 153
---

# LIKP — SD Document: Delivery Header Data

## Overview
LIKP (SD Document: Delivery Header Data) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link LIKP to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| VBELN | Y | VBELN_VL | VBUK | CHAR | 10 | 0 | Delivery |
| ERNAM |  | ERNAM |  | CHAR | 12 | 0 | Name of Person who Created the Object |
| ERZET |  | ERZET |  | TIMS | 6 | 0 | Entry time |
| ERDAT |  | ERDAT |  | DATS | 8 | 0 | Date on Which Record Was Created |
| BZIRK |  | BZIRK | T171 | CHAR | 6 | 0 | Sales district |
| VSTEL |  | VSTEL | TVST | CHAR | 4 | 0 | Shipping Point/Receiving Point |
| VKORG |  | VKORG | TVKO | CHAR | 4 | 0 | Sales Organization |
| LFART |  | LFART | TVLK | CHAR | 4 | 0 | Delivery Type |
| AUTLF |  | AUTLF |  | CHAR | 1 | 0 | Complete delivery defined for each sales order? |
| KZAZU |  | KZAZU_D |  | CHAR | 1 | 0 | Order Combination Indicator |
| WADAT |  | WADAK |  | DATS | 8 | 0 | Planned goods movement date |
| LDDAT |  | LDDAT |  | DATS | 8 | 0 | Loading Date |
| TDDAT |  | TDDAT_D |  | DATS | 8 | 0 | Transportation Planning Date |
| LFDAT |  | LFDAT_V |  | DATS | 8 | 0 | Delivery Date |
| KODAT |  | KODAT |  | DATS | 8 | 0 | Picking Date |
| ABLAD |  | ABLAD |  | CHAR | 25 | 0 | Unloading Point |
| INCO1 |  | INCO1 | TINC | CHAR | 3 | 0 | Incoterms (Part 1) |
| INCO2 |  | INCO2 |  | CHAR | 28 | 0 | Incoterms (Part 2) |
| EXPKZ |  | EXPKZ |  | CHAR | 1 | 0 | Export indicator |
| ROUTE |  | ROUTE | TVRO | CHAR | 6 | 0 | Route |
| FAKSK |  | FAKSK | TVFS | CHAR | 2 | 0 | Billing block in SD document |
| LIFSK |  | LIFSK | TVLS | CHAR | 2 | 0 | Delivery block (document header) |
| VBTYP |  | VBTYP |  | CHAR | 1 | 0 | SD document category |
| KNFAK |  | KNFAK | TFACD | CHAR | 2 | 0 | Customer factory calendar |
| TPQUA |  | TPQUA |  | CHAR | 1 | 0 | not currently in use |
| TPGRP |  | TPGRP |  | CHAR | 2 | 0 | not currently in use |
| LPRIO |  | LPRIO | TPRIO | NUMC | 2 | 0 | Delivery Priority |
| VSBED |  | VSBED | TVSB | CHAR | 2 | 0 | Shipping Conditions |
| KUNNR |  | KUNWE | KNA1 | CHAR | 10 | 0 | Ship-to party |
| KUNAG |  | KUNAG | KNA1 | CHAR | 10 | 0 | Sold-to party |
| KDGRP |  | KDGRP | T151 | CHAR | 2 | 0 | Customer group |
| STZKL |  | STZKL |  | DEC | 3 | 2 | Not Currently in Use |
| STZZU |  | STZZU |  | DEC | 3 | 0 | not currently in use |
| BTGEW |  | GSGEW |  | QUAN | 15 | 3 | Total Weight |
| NTGEW |  | NTGEW_15 |  | QUAN | 15 | 3 | Net weight |
| GEWEI |  | GEWEI | T006 | UNIT | 3 | 0 | Weight Unit |
| VOLUM |  | VOLUM_15 |  | QUAN | 15 | 3 | Volume |
| VOLEH |  | VOLEH | T006 | UNIT | 3 | 0 | Volume unit |
| ANZPK |  | ANZPK |  | NUMC | 5 | 0 | Total number of packages in delivery |
| BEROT |  | BEROT |  | CHAR | 20 | 0 | Picked items location |
| LFUHR |  | LFUHR |  | TIMS | 6 | 0 | Time of delivery |
| GRULG |  | GRULG | TVLG | CHAR | 4 | 0 | Weight group for delivery (To group) |
| LSTEL |  | LSTEL | TVLA | CHAR | 2 | 0 | Loading Point |
| TRAGR |  | TRAGR | TTGR | CHAR | 4 | 0 | Transportation Group |
| FKARV |  | FKARV | TVFK | CHAR | 4 | 0 | Proposed billing type for a delivery-related billing doc. |
| FKDAT |  | FKDAT |  | DATS | 8 | 0 | Billing date for billing index and printout |
| PERFK |  | PERFK | TFACD | CHAR | 2 | 0 | Invoice dates (calendar identification) |
| ROUTA |  | ROUTE | TVRO | CHAR | 6 | 0 | Route |
| STAFO |  | STAFO |  | CHAR | 6 | 0 | Update group for statistics update |
| KALSM |  | KALSM_D | T683 | CHAR | 6 | 0 | Procedure (Pricing, Output Control, Acct. Det., Costing,...) |
| KNUMV |  | KNUMV |  | CHAR | 10 | 0 | Number of the document condition |
| WAERK |  | WAERK | TCURC | CUKY | 5 | 0 | SD Document Currency |
| VKBUR |  | VKBUR | TVBUR | CHAR | 4 | 0 | Sales Office |
| VBEAK |  | VBEAK |  | DEC | 6 | 2 | Shipping processing time for the entire document |
| ZUKRL |  | DZUKRL |  | CHAR | 40 | 0 | Combination criteria for delivery |
| VERUR |  | VERUR_VL |  | CHAR | 35 | 0 | Distribution delivery |
| COMMN |  | COMMN | TQCOM | CHAR | 5 | 0 | Communication number for Q-API interface |
| STWAE |  | STWAE | TCURC | CUKY | 5 | 0 | Statistics currency |
| STCUR |  | STCUR |  | DEC | 9 | 5 | Exchange rate for statistics |
| EXNUM |  | EXNUM | EIKP | CHAR | 10 | 0 | Number of foreign trade data in MM and SD documents |
| AENAM |  | AENAM |  | CHAR | 12 | 0 | Name of Person Who Changed Object |
| AEDAT |  | AEDAT |  | DATS | 8 | 0 | Changed On |
| LGNUM |  | LGNUM | T300 | CHAR | 3 | 0 | Warehouse Number / Warehouse Complex |
| LISPL |  | LNSPL_LIKP |  | CHAR | 1 | 0 | Delivery within one warehouse |
| VKOIV |  | VKOIV | TVKO | CHAR | 4 | 0 | Sales organization for intercompany billing |
| VTWIV |  | VTWIV | TVTW | CHAR | 2 | 0 | Distribution channel for intercompany billing |
| SPAIV |  | SPAIV | TSPA | CHAR | 2 | 0 | Division for intercompany billing |
| FKAIV |  | FKAIV | TVFK | CHAR | 4 | 0 | Billing type for intercompany billing |
| PIOIV |  | PIOIV | TFACD | CHAR | 2 | 0 | Date for intercompany billing |
| FKDIV |  | FKDIV |  | DATS | 8 | 0 | Billing date for intercompany billing |
| KUNIV |  | KUNIV | KNA1 | CHAR | 10 | 0 | Customer number for intercompany billing |
| KKBER |  | KKBER | T014 | CHAR | 4 | 0 | Credit control area |
| KNKLI |  | KNKLI | KNA1 | CHAR | 10 | 0 | Customer's account number with credit limit reference |
| GRUPP |  | GRUPP_CM |  | CHAR | 4 | 0 | Customer Credit Group |
| SBGRP |  | SBGRP_CM | T024B | CHAR | 3 | 0 | Credit representative group for credit management |
| CTLPC |  | CTLPC_CM | T691A | CHAR | 3 | 0 | Credit management: Risk category |
| CMWAE |  | WAERS_CM | TCURC | CUKY | 5 | 0 | Currency key of credit control area |
| AMTBL |  | AMTBL_CM |  | CURR | 15 | 2 | Released credit value of the document |
| BOLNR |  | BOLNR |  | CHAR | 35 | 0 | Bill of lading |
| LIFNR |  | ELIFN |  | CHAR | 10 | 0 | Vendor Account Number |
| TRATY |  | TRATY | TVTY | CHAR | 4 | 0 | Means-of-Transport Type |
| TRAID |  | TRAID |  | CHAR | 20 | 0 | Means of Transport ID |
| CMFRE |  | CMFRE |  | DATS | 8 | 0 | Release date of the document determined by credit management |
| CMNGV |  | CMNGV |  | DATS | 8 | 0 | Next date |
| XABLN |  | XABLN |  | CHAR | 10 | 0 | Goods Receipt/Issue Slip Number |
| BLDAT |  | BLDAT |  | DATS | 8 | 0 | Document Date in Document |
| WADAT_IST |  | WADAT_IST |  | DATS | 8 | 0 | Actual Goods Movement Date |
| TRSPG |  | TRSPG | TTSG | CHAR | 2 | 0 | Shipment Blocking Reason |
| TPSID |  | TPSID | TQCOM | CHAR | 5 | 0 | ID for external transport system |
| LIFEX |  | LIFEX |  | CHAR | 35 | 0 | External Identification of Delivery Note |
| TERNR |  | AUFNR | AUFK | CHAR | 12 | 0 | Order Number |
| KALSM_CH |  | KALSMA_CH | T683 | CHAR | 6 | 0 | Search procedure for batch determination |
| KLIEF |  | KLIEF |  | CHAR | 1 | 0 | Correction delivery |
| KALSP |  | KALSP | T683 | CHAR | 6 | 0 | Shipping: Pricing procedure |
| KNUMP |  | KNUMP |  | CHAR | 10 | 0 | Number of document condition - pricing |
| NETWR |  | NETWR_AK |  | CURR | 15 | 2 | Net Value of the Sales Order in Document Currency |
| AULWE |  | AULWE | VALW | CHAR | 10 | 0 | Route Schedule |
| WERKS |  | EMPFW | T001W | CHAR | 4 | 0 | Receiving plant for deliveries |
| LCNUM |  | LCNUM | AKKP | CHAR | 10 | 0 | Financial doc. processing: Internal financial doc. number |
| ABSSC |  | ABSSCHE_CM | T691M | CHAR | 6 | 0 | Payment guarantee procedure |
| KOUHR |  | KOUHR |  | TIMS | 6 | 0 | Picking time (local time, with reference to a plant) |
| TDUHR |  | TDUHR |  | TIMS | 6 | 0 | Transp. Planning Time (Local, Relating to a Shipping Point) |
| LDUHR |  | LDUHR |  | TIMS | 6 | 0 | Loading Time (Local Time Relating to a Shipping Point) |
| WAUHR |  | WAUHR |  | TIMS | 6 | 0 | Time of Goods Issue (Local, Relating to a Plant) |
| LGTOR |  | LGTOR | T30B | CHAR | 3 | 0 | Door for Warehouse Number |
| LGBZO |  | LGBZO | T30C | CHAR | 10 | 0 | Staging Area for Warehouse Complex |
| AKWAE |  | AKWAE | TCURC | CUKY | 5 | 0 | Currency key for letter-of-credit procg in foreign trade |
| AKKUR |  | AKKUR |  | DEC | 9 | 5 | Exchange rate for letter-of-credit procg in foreign trade |
| AKPRZ |  | AKPRZ |  | DEC | 5 | 2 | Depreciation percentage for financial document processing |
| PROLI |  | ADGE_PROLI | TDGC5 | CHAR | 3 | 0 | Dangerous Goods Management Profile in SD Documents |
| XBLNR |  | XBLNR_LIKP |  | CHAR | 25 | 0 | Reference Document Number |
| HANDLE |  | TSEGGUID_LIKP |  | CHAR | 22 | 0 | Worldwide unique key for LIKP-VBELN |
| TSEGFL |  | TSEGEXISTS |  | CHAR | 1 | 0 | Time segment exists |
| TSEGTP |  | TSEGTPLLIK |  | CHAR | 10 | 0 | Event group time segment delivery header |
| TZONIS |  | TSEGZONISS |  | CHAR | 6 | 0 | Time zone of delivering location |
| TZONRC |  | TSEGZONREC |  | CHAR | 6 | 0 | Time zone of recipient location |
| CONT_DG |  | ADGE_NCDG |  | CHAR | 1 | 0 | Indicator: Document contains dangerous goods |
| VERURSYS |  | VERURSYS |  | CHAR | 10 | 0 | Distribution delivery: Original system |
| KZWAB |  | KZWAB |  | CHAR | 1 | 0 | Indicator for controlling goods movement |
| VLSTK |  | VLSTK |  | CHAR | 1 | 0 | Distribution Status (Decentralized Warehouse Processing) |
| TCODE |  | TCODE |  | CHAR | 20 | 0 | Transaction Code |
| VSART |  | VSARTTR | T173 | CHAR | 2 | 0 | Shipping type |
| TRMTYP |  | TRMTYP | MARA | CHAR | 18 | 0 | Means of Transport |
| SDABW |  | SDABW | TVSAK | CHAR | 4 | 0 | Special processing indicator |
| VBUND |  | VBUND |  | CHAR | 6 | 0 | Company ID |
| XWOFF |  | XWOFF |  | CHAR | 1 | 0 | Calculation of val. open |
| DIRTA |  | LVS_DIRTA |  | CHAR | 1 | 0 | Automatic TO Creation Immediately After TR Generation |
| PRVBE |  | PRVBE |  | CHAR | 10 | 0 | Production Supply Area |
| FOLAR |  | LFART |  | CHAR | 4 | 0 | Delivery Type |
| PODAT |  | PODAT |  | DATS | 8 | 0 | Date (proof of delivery) |
| POTIM |  | POTIM |  | TIMS | 6 | 0 | Confirmation time |
| VGANZ |  | SHP_VGANZ |  | INT4 | 10 | 0 | Number of Delivery Items with Precedessor in Other System |
| IMWRK |  | IMWRK |  | CHAR | 1 | 0 | Delivery has Status 'In Plant' |
| SPE_LOEKZ |  | LOEKZ_BK |  | CHAR | 1 | 0 | Document deletion indicator |
| SPE_LOC_SEQ |  | /SPE/RET_LOC_SEQ_D |  | CHAR | 3 | 0 | Sequence of Intermediate Locations in Returns Process |
| SPE_ACC_APP_STS |  | /SPE/RET_ACC_APP_STS |  | CHAR | 1 | 0 | Delivery Confirmation Status |
| SPE_SHP_INF_STS |  | /SPE/RET_SHP_INF_STS |  | CHAR | 1 | 0 | Shipment Information Status |
| SPE_RET_CANC |  | /SPE/RET_CANC |  | CHAR | 1 | 0 | Returns: Flag showing that an ASN is cancelled |
| SPE_WAUHR_IST |  | WAUHR |  | TIMS | 6 | 0 | Time of Goods Issue (Local, Relating to a Plant) |
| SPE_WAZONE_IST |  | TZNZONE |  | CHAR | 6 | 0 | Time Zone |
| SPE_REV_VLSTK |  | VLSTK |  | CHAR | 1 | 0 | Distribution Status (Decentralized Warehouse Processing) |
| SPE_LE_SCENARIO |  | /SPE/LE_SCENARIO |  | CHAR | 1 | 0 | Scenario Logistic Execution |
| SPE_ORIG_SYS |  | /SPE/INB_ORIGIN_SYS |  | CHAR | 1 | 0 | Original System Type |
| SPE_CHNG_SYS |  | /SPE/INB_CHNG_SYS |  | CHAR | 1 | 0 | Last Changer's System Type |
| SPE_GEOROUTE |  | /SPE/DE_ROUTE_ID |  | CHAR | 10 | 0 | Description of a Geographical Route |
| SPE_GEOROUTEIND |  | /SPE/DE_ROUTE_IND |  | CHAR | 1 | 0 | Change Indicator for the Route |
| SPE_CARRIER_IND |  | /SPE/DE_CARRIER_IND |  | CHAR | 1 | 0 | Change Indicator for the Carrier |
| SPE_GTS_REL |  | /SPE/DE_LEG_GTS_CODE |  | CHAR | 2 | 0 | Goods Traffic Type |
| SPE_GTS_RT_CDE |  | /SPE/DE_ROUTE_GTS_CODE |  | CHAR | 10 | 0 | Route Code for SAP Global Trade Services |
| SPE_REL_TMSTMP |  | /SPE/DE_RELEASE_TMSTMP |  | DEC | 15 | 0 | Release Time Stamp |
| SPE_UNIT_SYSTEM |  | /SPE/DE_UNIT_SYSTEM |  | CHAR | 10 | 0 | Measurement Unit System |
| SPE_INV_BFR_GI |  | /SPE/INV_BFR_GI |  | CHAR | 1 | 0 | Invoice Creation Before Goods Issue |
| SPE_QI_STATUS |  | /SPE/RET_QI_STATUS |  | CHAR | 1 | 0 | Status of Quality Inspection for Returns Deliveries |
| SPE_RED_IND |  | /SPE/RED_IND |  | CHAR | 1 | 0 | SPE indicator if redirecting has occured |
| SAKES |  | GTS_SAKES |  | CHAR | 1 | 0 | SAP Global Trade Services: Storage Status of Delivery |
| SPE_LIFEX_TYPE |  | /SPE/DE_LIFEX_TYPE |  | CHAR | 1 | 0 | Type of External Identification |
| SPE_TTYPE |  | /SPE/TTYPE |  | CHAR | 10 | 0 | Means of Transport |
| SPE_PRO_NUMBER |  | /SPE/PRO_NUMBER |  | CHAR | 35 | 0 | Partner Identification : Progressive Identification Number |
| LOC_GUID |  | LOC_GUID16 |  | RAW | 16 | 0 | Akkreditiv (GUID) |
| SPE_BILLING_IND |  | /SPE/DE_BILLING_IND |  | CHAR | 1 | 0 | EWM Billing Indicator |
| PRINTER_PROFILE |  | DRUCK_PROFIL_ID |  | CHAR | 10 | 0 | Description of print profile |
| MSR_ACTIVE |  | MSR_ACTIVE |  | CHAR | 1 | 0 | Advanced Returns Management Active |
| PRTNR |  | PRTNR |  | NUMC | 10 | 0 | Confirmation number |
| STGE_LOC_CHANGE |  | SHP_STGE_LOC_CHANGE |  | CHAR | 1 | 0 | Temporary Change of Storage Locations in Delivery |
| TM_CTRL_KEY |  | TM_CTRL_KEY |  | CHAR | 4 | 0 | Control Key for Document Transfer to TM |
| DLV_SPLIT_INITIA |  | DLV_SPLIT_INITIATOR |  | CHAR | 1 | 0 | Delivery Split Initiator |
| DLV_VERSION |  | DLV_VERSION |  | NUMC | 4 | 0 | Delivery Version |
| HANDOVERLOC |  | HANDOVER_LOC |  | CHAR | 10 | 0 | Location for a physical handover of goods |
| HANDOVERDATE |  | HANDOVER_DATE |  | DATS | 8 | 0 | Handover Date at the Handover Location |
| HANDOVERTIME |  | HANDOVER_TIME |  | TIMS | 6 | 0 | Handover time at the handover location |
| HANDOVERTZONE |  | HANDOVER_TIMEZONE |  | CHAR | 6 | 0 | Time Zone of Handover Location |
| /BEV1/LULEINH |  | /BEV1/LULEINH |  | NUMC | 8 | 0 | Loading Units |
| /BEV1/RPFAESS |  | /BEV1/RPFAESSER |  | DEC | 7 | 0 | Number Category 1 |
| /BEV1/RPKIST |  | /BEV1/RPKISTEN |  | DEC | 7 | 0 | Number Category 2 |
| /BEV1/RPCONT |  | /BEV1/RPONTAIN |  | DEC | 7 | 0 | Number Category 3 |
| /BEV1/RPSONST |  | /BEV1/RPSONST |  | DEC | 7 | 0 | Number Category 4 |
| /BEV1/RPFLGNR |  | /DSD/RP_SEQUENCENR |  | NUMC | 5 | 0 | Loading Sequence Number in the Tour |
| BORGR_GRP |  | BORGR_GRP |  | CHAR | 35 | 0 | Inbound Dely Group: Multi-Level Goods Receipt Automotive |
| OID_EXTBOL |  | OID_EXTBOL |  | CHAR | 16 | 0 | External bill of lading |
| OID_MISCDL |  | OID_MISCDL |  | CHAR | 16 | 0 | Miscellaneous delivery number |
| OIC_TIME |  | OIC_TIME |  | TIMS | 6 | 0 | Time for time-pricing |
| OIWATIM |  | OIC_WATIM |  | TIMS | 6 | 0 | Actual goods issue time (for time pricing) |
| OILDTIM |  | OIC_LDTIM |  | TIMS | 6 | 0 | Loading time |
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
| OICFKARTDI |  | OICFKARTDI |  | CHAR | 4 | 0 | Differential invoice billing type proposal |
| OICSDP_DVERNO |  | OIC_SDP_DVERNO |  | CHAR | 2 | 0 | Version number sequence |
| OIHNOTWERKS |  | OIH_SHADOWPL |  | CHAR | 4 | 0 | Cross Excise Duty Plant |
| OIHCOTDISCH |  | OIHCOTDISCH |  | CHAR | 1 | 0 | Trigger Import Posting at Proof of Delivery Receipt |
| PODKZ |  | PODKZ |  | CHAR | 1 | 0 | Relevant for POD processing |
| OIO_HOLD |  | OIO_HOLD |  | CHAR | 1 | 0 | Indicator: Hold Delivery Onshore |
| OIO_HOLD_ORIG |  | OIO_HOLD_ORIG |  | CHAR | 1 | 0 | Flag: Delivery was Originally Held at Base Location |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| ABSSC | LIKP | ABSSC | T691M | ABSSC |
| ABSSC | LIKP | MANDT | T691M | MANDT |
| AKWAE | LIKP | MANDT | TCURC | MANDT |
| AKWAE | LIKP | AKWAE | TCURC | WAERS |
| AULWE | LIKP | AULWE | VALW | AULWE |
| AULWE | LIKP | MANDT | VALW | MANDT |
| BZIRK | LIKP | BZIRK | T171 | BZIRK |
| BZIRK | LIKP | MANDT | T171 | MANDT |
| CMWAE | LIKP | MANDT | TCURC | MANDT |
| CMWAE | LIKP | CMWAE | TCURC | WAERS |
| COMMN | LIKP | COMMN | TQCOM | COMMN |
| CTLPC | LIKP | MANDT | T691A | MANDT |
| CTLPC | LIKP | CTLPC | T691A | CTLPC |
| CTLPC | LIKP | KKBER | T691A | KKBER |
| EXNUM | LIKP | MANDT | EIKP | MANDT |
| EXNUM | LIKP | EXNUM | EIKP | EXNUM |
| FAKSK | LIKP | MANDT | TVFS | MANDT |
| FAKSK | LIKP | FAKSK | TVFS | FAKSP |
| FKAIV | LIKP | MANDT | TVFK | MANDT |
| FKAIV | LIKP | FKAIV | TVFK | FKART |
| FKARV | LIKP | MANDT | TVFK | MANDT |
| FKARV | LIKP | FKARV | TVFK | FKART |
| GEWEI | LIKP | GEWEI | T006 | MSEHI |
| GEWEI | LIKP | MANDT | T006 | MANDT |
| GRULG | LIKP | GRULG | TVLG | GRULG |
| GRULG | LIKP | MANDT | TVLG | MANDT |
| INCO1 | LIKP | MANDT | TINC | MANDT |
| INCO1 | LIKP | INCO1 | TINC | INCO1 |
| KALSM | LIKP | MANDT | T683 | MANDT |
| KALSM | T681V | KVEWE | T683 | KVEWE |
| KALSM | T681V | KAPPL | T683 | KAPPL |
| KALSM | LIKP | KALSM | T683 | KALSM |
| KALSM_CH | T681V | KVEWE | T683 | KVEWE |
| KALSM_CH | T681V | KAPPL | T683 | KAPPL |
| KALSM_CH | LIKP | KALSM_CH | T683 | KALSM |
| KALSM_CH | LIKP | MANDT | T683 | MANDT |
| KALSP | T681V | KAPPL | T683 | KAPPL |
| KALSP | LIKP | KALSP | T683 | KALSM |
| KALSP | LIKP | MANDT | T683 | MANDT |
| KALSP | T681V | KVEWE | T683 | KVEWE |
| KDGRP | LIKP | MANDT | T151 | MANDT |
| KDGRP | LIKP | KDGRP | T151 | KDGRP |
| KKBER | LIKP | MANDT | T014 | MANDT |
| KKBER | LIKP | KKBER | T014 | KKBER |
| KNFAK | LIKP | KNFAK | TFACD | IDENT |
| KNKLI | LIKP | MANDT | KNA1 | MANDT |
| KNKLI | LIKP | KNKLI | KNA1 | KUNNR |
| KUNAG | LIKP | MANDT | KNA1 | MANDT |
| KUNAG | LIKP | KUNAG | KNA1 | KUNNR |
| KUNIV | LIKP | KUNIV | KNA1 | KUNNR |
| KUNIV | LIKP | MANDT | KNA1 | MANDT |
| KUNNR | LIKP | MANDT | KNA1 | MANDT |
| KUNNR | LIKP | KUNNR | KNA1 | KUNNR |
| LCNUM | LIKP | MANDT | AKKP | MANDT |
| LCNUM | LIKP | LCNUM | AKKP | LCNUM |
| LFART | LIKP | MANDT | TVLK | MANDT |
| LFART | LIKP | LFART | TVLK | LFART |
| LGBZO | LIKP | MANDT | T30C | MANDT |
| LGBZO | LIKP | LGNUM | T30C | LGNUM |
| LGBZO | LIKP | LGBZO | T30C | LGBZO |
| LGNUM | LIKP | MANDT | T300 | MANDT |
| LGNUM | LIKP | LGNUM | T300 | LGNUM |
| LGTOR | LIKP | MANDT | T30B | MANDT |
| LGTOR | LIKP | LGNUM | T30B | LGNUM |
| LGTOR | LIKP | LGTOR | T30B | LGTOR |
| LIFSK | LIKP | MANDT | TVLS | MANDT |
| LIFSK | LIKP | LIFSK | TVLS | LIFSP |
| LPRIO | LIKP | MANDT | TPRIO | MANDT |
| LPRIO | LIKP | LPRIO | TPRIO | LPRIO |
| LSTEL | LIKP | MANDT | TVLA | MANDT |
| LSTEL | LIKP | VSTEL | TVLA | VSTEL |
| LSTEL | LIKP | LSTEL | TVLA | LSTEL |
| MANDT | LIKP | MANDT | T000 | MANDT |
| OIC_DCITYC | SYST | MANDT | T005G | MANDT |
| OIC_DCITYC | LIKP | OIC_DLAND1 | T005G | LAND1 |
| OIC_DCITYC | LIKP | OIC_DREGIO | T005G | REGIO |
| OIC_DCITYC | LIKP | OIC_DCITYC | T005G | CITYC |
| OIC_DCOUNC | LIKP | OIC_DREGIO | T005E | REGIO |
| OIC_DCOUNC | LIKP | OIC_DCOUNC | T005E | COUNC |
| OIC_DCOUNC | SYST | MANDT | T005E | MANDT |
| OIC_DCOUNC | LIKP | OIC_DLAND1 | T005E | LAND1 |
| OIC_DLAND1 | LIKP | OIC_DLAND1 | T005 | LAND1 |
| OIC_DLAND1 | SYST | MANDT | T005 | MANDT |
| OIC_DREGIO | LIKP | OIC_DREGIO | T005S | BLAND |
| OIC_DREGIO | SYST | MANDT | T005S | MANDT |
| OIC_DREGIO | LIKP | OIC_DLAND1 | T005S | LAND1 |
| OIC_LIFNR | SYST | MANDT | LFA1 | MANDT |
| OIC_LIFNR | LIKP | OIC_LIFNR | LFA1 | LIFNR |
| OIC_MOT | LIKP | OIC_MOT | TVTR | VKTRA |
| OIC_MOT | SYST | MANDT | TVTR | MANDT |
| OIC_OCITYC | LIKP | OIC_OLAND1 | T005G | LAND1 |
| OIC_OCITYC | LIKP | OIC_OREGIO | T005G | REGIO |
| OIC_OCITYC | LIKP | OIC_OCITYC | T005G | CITYC |
| OIC_OCITYC | SYST | MANDT | T005G | MANDT |
| OIC_OCOUNC | LIKP | OIC_OCOUNC | T005E | COUNC |
| OIC_OCOUNC | SYST | MANDT | T005E | MANDT |
| OIC_OCOUNC | LIKP | OIC_OLAND1 | T005E | LAND1 |
| OIC_OCOUNC | LIKP | OIC_OREGIO | T005E | REGIO |
| OIC_OLAND1 | SYST | MANDT | T005 | MANDT |
| OIC_OLAND1 | LIKP | OIC_OLAND1 | T005 | LAND1 |
| OIC_OREGIO | SYST | MANDT | T005S | MANDT |
| OIC_OREGIO | LIKP | OIC_OLAND1 | T005S | LAND1 |
| OIC_OREGIO | LIKP | OIC_OREGIO | T005S | BLAND |
| PERFK | LIKP | PERFK | TFACD | IDENT |
| PIOIV | LIKP | PIOIV | TFACD | IDENT |
| PROLI | LIKP | PROLI | TDGC5 | PROLI |
| PROLI | LIKP | MANDT | TDGC5 | MANDT |
| ROUTA | LIKP | ROUTA | TVRO | ROUTE |
| ROUTA | LIKP | MANDT | TVRO | MANDT |
| ROUTE | LIKP | MANDT | TVRO | MANDT |
| ROUTE | LIKP | ROUTE | TVRO | ROUTE |
| SBGRP | LIKP | SBGRP | T024B | SBGRP |
| SBGRP | LIKP | KKBER | T024B | KKBER |
| SBGRP | LIKP | MANDT | T024B | MANDT |
| SDABW | LIKP | MANDT | TVSAK | MANDT |
| SDABW | LIKP | SDABW | TVSAK | SDABW |
| SPAIV | LIKP | SPAIV | TSPA | SPART |
| SPAIV | LIKP | MANDT | TSPA | MANDT |
| STWAE | LIKP | MANDT | TCURC | MANDT |
| STWAE | LIKP | STWAE | TCURC | WAERS |
| TERNR | LIKP | MANDT | AUFK | MANDT |
| TERNR | LIKP | TERNR | AUFK | AUFNR |
| TPSID | LIKP | TPSID | TQCOM | COMMN |
| TRAGR | LIKP | MANDT | TTGR | MANDT |
| TRAGR | LIKP | TRAGR | TTGR | TRAGR |
| TRATY | LIKP | MANDT | TVTY | MANDT |
| TRATY | LIKP | TRATY | TVTY | TRATY |
| TRMTYP | LIKP | MANDT | MARA | MANDT |
| TRMTYP | LIKP | TRMTYP | MARA | MATNR |
| TRSPG | LIKP | MANDT | TTSG | MANDT |
| TRSPG | LIKP | TRSPG | TTSG | TRSPG |
| VBELN | LIKP | MANDT | VBUK | MANDT |
| VBELN | LIKP | VBELN | VBUK | VBELN |
| VKBUR | LIKP | MANDT | TVBUR | MANDT |
| VKBUR | LIKP | VKBUR | TVBUR | VKBUR |
| VKOIV | LIKP | MANDT | TVKO | MANDT |
| VKOIV | LIKP | VKOIV | TVKO | VKORG |
| VKORG | LIKP | VKORG | TVKO | VKORG |
| VKORG | LIKP | MANDT | TVKO | MANDT |
| VOLEH | LIKP | MANDT | T006 | MANDT |
| VOLEH | LIKP | VOLEH | T006 | MSEHI |
| VSART | LIKP | MANDT | T173 | MANDT |
| VSART | LIKP | VSART | T173 | VSART |
| VSBED | LIKP | MANDT | TVSB | MANDT |
| VSBED | LIKP | VSBED | TVSB | VSBED |
| VSTEL | LIKP | MANDT | TVST | MANDT |
| VSTEL | LIKP | VSTEL | TVST | VSTEL |
| VTWIV | LIKP | MANDT | TVTW | MANDT |
| VTWIV | LIKP | VTWIV | TVTW | VTWEG |
| WAERK | LIKP | MANDT | TCURC | MANDT |
| WAERK | LIKP | WAERK | TCURC | WAERS |
| WERKS | LIKP | MANDT | T001W | MANDT |
| WERKS | LIKP | WERKS | T001W | WERKS |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/likp.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
