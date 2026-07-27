---
table_name: AUFK
module: CO
short_description: "Order master data"
source_url: https://leanx.eu/en/sap/table/aufk.html
scraped_date: 2026-07-27
field_count: 123
key_field_count: 2
fk_relationship_count: 126
---

# AUFK — Order master data

## Overview
AUFK (Order master data) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link AUFK to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| AUFNR | Y | AUFNR |  | CHAR | 12 | 0 | Order Number |
| AUART |  | AUFART | T003O | CHAR | 4 | 0 | Order Type |
| AUTYP |  | AUFTYP |  | NUMC | 2 | 0 | Order category |
| REFNR |  | AUFREFNR | AUFK | CHAR | 12 | 0 | Reference order number |
| ERNAM |  | AUFERFNAM |  | CHAR | 12 | 0 | Entered by |
| ERDAT |  | AUFERFDAT |  | DATS | 8 | 0 | Created on |
| AENAM |  | AUFAENAM |  | CHAR | 12 | 0 | Last changed by |
| AEDAT |  | AUFAEDAT |  | DATS | 8 | 0 | Change date for Order Master |
| KTEXT |  | AUFTEXT |  | CHAR | 40 | 0 | Description |
| LTEXT |  | AUFLTEXT |  | CHAR | 1 | 0 | Long Text Exists |
| BUKRS |  | BUKRS | T001 | CHAR | 4 | 0 | Company Code |
| WERKS |  | WERKS_D | T001W | CHAR | 4 | 0 | Plant |
| GSBER |  | GSBER | TGSB | CHAR | 4 | 0 | Business Area |
| KOKRS |  | KOKRS | TKA01 | CHAR | 4 | 0 | Controlling Area |
| CCKEY |  | CCKEY |  | CHAR | 23 | 0 | Cost collector key |
| KOSTV |  | AUFKOSTV | CSKS | CHAR | 10 | 0 | Responsible cost center |
| STORT |  | AUFSTORT | T499S | CHAR | 10 | 0 | Location |
| SOWRK |  | AUFSOWRK | T001W | CHAR | 4 | 0 | Location plant |
| ASTKZ |  | AUFSTKZ |  | CHAR | 1 | 0 | Identifier for statistical order |
| WAERS |  | AUFWAERS | TCURC | CUKY | 5 | 0 | Order Currency |
| ASTNR |  | AUFASTNR |  | NUMC | 2 | 0 | Order status |
| STDAT |  | AUFSTDAT |  | DATS | 8 | 0 | Date of last status change |
| ESTNR |  | AUFESTNR | TKO03 | NUMC | 2 | 0 | Status reached so far |
| PHAS0 |  | AUFPHAS0 |  | CHAR | 1 | 0 | Phase "Order created" |
| PHAS1 |  | AUFPHAS1 |  | CHAR | 1 | 0 | Phase "Order released" |
| PHAS2 |  | AUFPHAS2 |  | CHAR | 1 | 0 | Phase "order completed" |
| PHAS3 |  | AUFPHAS3 |  | CHAR | 1 | 0 | Phase "order closed" |
| PDAT1 |  | AUFPDAT1 |  | DATS | 8 | 0 | Planned release date |
| PDAT2 |  | AUFPDAT2 |  | DATS | 8 | 0 | Planned completion date |
| PDAT3 |  | AUFPDAT3 |  | DATS | 8 | 0 | Planned closing date |
| IDAT1 |  | AUFIDAT1 |  | DATS | 8 | 0 | Release date |
| IDAT2 |  | AUFIDAT2 |  | DATS | 8 | 0 | Technical completion date |
| IDAT3 |  | AUFIDAT3 |  | DATS | 8 | 0 | Close date |
| OBJID |  | CCOBJID |  | CHAR | 1 | 0 | Object ID |
| VOGRP |  | AUFSPSET | TKAVG | CHAR | 4 | 0 | Group of disallowed transactions |
| LOEKZ |  | AUFLOEKZ |  | CHAR | 1 | 0 | Deletion flag |
| PLGKZ |  | PLGKZ |  | CHAR | 1 | 0 | Identifier for planning with line items |
| KVEWE |  | KVEWE | T681V | CHAR | 1 | 0 | Usage of the condition table |
| KAPPL |  | KAPPL | T681A | CHAR | 2 | 0 | Application |
| KALSM |  | AUFKALSM | T683 | CHAR | 6 | 0 | Costing Sheet |
| ZSCHL |  | AUFZSCHL |  | CHAR | 6 | 0 | Overhead key |
| ABKRS |  | AUFABKRS | TKO08 | NUMC | 2 | 0 | Processing group |
| KSTAR |  | AUFKSTAR | CSKB | CHAR | 10 | 0 | Settlement cost element |
| KOSTL |  | AUFKOSTL | CSKS | CHAR | 10 | 0 | Cost center for basic settlement |
| SAKNR |  | AUFSAKNR | SKB1 | CHAR | 10 | 0 | G/L account for basic settlement |
| SETNM |  | AUFSETNM |  | CHAR | 12 | 0 | Allocation set |
| CYCLE |  | ST_KOSTL | CSKS | CHAR | 10 | 0 | Cost center to which costs are actually posted |
| SDATE |  | SDATE |  | DATS | 8 | 0 | Start Date |
| SEQNR |  | AUFSEQNR |  | NUMC | 4 | 0 | Sequence number |
| USER0 |  | AUFUSER0 |  | CHAR | 20 | 0 | Applicant |
| USER1 |  | AUFUSER1 |  | CHAR | 20 | 0 | Applicant's telephone number |
| USER2 |  | AUFUSER2 |  | CHAR | 20 | 0 | Person responsible |
| USER3 |  | AUFUSER3 |  | CHAR | 20 | 0 | Telephone number of person in charge |
| USER4 |  | AUFUSER4 |  | CURR | 11 | 2 | Estimated total costs of order |
| USER5 |  | AUFUSER5 |  | DATS | 8 | 0 | Application Date |
| USER6 |  | AUFUSER6 |  | CHAR | 15 | 0 | Department |
| USER7 |  | AUFUSER7 |  | DATS | 8 | 0 | Work Start |
| USER8 |  | AUFUSER8 |  | DATS | 8 | 0 | End of Work |
| USER9 |  | AUFUSER9 |  | CHAR | 1 | 0 | Identifier for work permit issued |
| OBJNR |  | J_OBJNR | ONR00 | CHAR | 22 | 0 | Object number |
| PRCTR |  | PRCTR | CEPC | CHAR | 10 | 0 | Profit Center |
| PSPEL |  | PS_PSP_ELE | PRPS | NUMC | 8 | 0 | Work breakdown structure element (WBS element) |
| AWSLS |  | AWSLS | TKV01 | CHAR | 6 | 0 | Variance Key |
| ABGSL |  | ABGR_SCHL | TKKAA | CHAR | 6 | 0 | Results Analysis Key |
| TXJCD |  | TXJCD | TTXJ | CHAR | 15 | 0 | Tax Jurisdiction |
| FUNC_AREA |  | FKBER | TFKB | CHAR | 16 | 0 | Functional Area |
| SCOPE |  | SCOPE_CV |  | CHAR | 2 | 0 | Object Class |
| PLINT |  | PLINT |  | CHAR | 1 | 0 | Indicator for Integrated Planning |
| KDAUF |  | KDAUF | VBUK | CHAR | 10 | 0 | Sales Order Number |
| KDPOS |  | KDPOS |  | NUMC | 6 | 0 | Item Number in Sales Order |
| AUFEX |  | AUFEX |  | CHAR | 20 | 0 | External order number |
| IVPRO |  | IM_PROFIL | TAPRF | CHAR | 6 | 0 | Investment measure profile |
| LOGSYSTEM |  | LOGSYSTEM | TBDLS | CHAR | 10 | 0 | Logical System |
| FLG_MLTPS |  | CO_MLTPS |  | CHAR | 1 | 0 | Order with multiple items |
| ABUKR |  | IM_ABUKRS | T001 | CHAR | 4 | 0 | Requesting company code |
| AKSTL |  | PS_AKSTL | CSKS | CHAR | 10 | 0 | Requesting cost center |
| SIZECL |  | IM_SIZECL | TAIF5 | CHAR | 2 | 0 | Scale of investment objects |
| IZWEK |  | IZWEK | T087I | CHAR | 2 | 0 | Reason for investment |
| UMWKZ |  | AM_UMWKZ | T087K | CHAR | 5 | 0 | Reason for environmental investment |
| KSTEMPF |  | CO_KSTEMPF |  | CHAR | 1 | 0 | Indicator: Direct cost collector |
| ZSCHM |  | PS_ZSCHM | TPI01 | CHAR | 7 | 0 | Interest Profile for Project/Order Interest Calculation |
| PKOSA |  | PKOSA_D |  | CHAR | 12 | 0 | Cost collector for production process PROCNR |
| ANFAUFNR |  | AUFANFNR | AUFK | CHAR | 12 | 0 | Requesting order |
| PROCNR |  | CKML_F_PROCNR |  | NUMC | 12 | 0 | Production Process |
| PROTY |  | CKML_PROZESS_TYP |  | CHAR | 4 | 0 | Process Category (Procurement/Consumption) |
| RSORD |  | RSORD |  | CHAR | 1 | 0 | Refurbishment order indicator (PM) |
| BEMOT |  | BEMOT | TBMOT | CHAR | 2 | 0 | Accounting Indicator |
| ADRNRA |  | AD_ADDRNUM |  | CHAR | 10 | 0 | Address number |
| ERFZEIT |  | CO_INS_TIME |  | TIMS | 6 | 0 | Time created |
| AEZEIT |  | CO_CHG_TIME |  | TIMS | 6 | 0 | Changed at |
| CSTG_VRNT |  | CK_KLVAR |  | CHAR | 4 | 0 | Costing Variant |
| COSTESTNR |  | CK_KALNR |  | NUMC | 12 | 0 | Cost Estimate Number for Cost Est. w/o Qty Structure |
| VERAA_USER |  | VERAA_USER | USR02 | CHAR | 12 | 0 | Person Responsible for CO Internal Order |
| DUMMY_CI_AUFK |  | CHAR1 |  | CHAR | 1 | 0 | Single-Character Indicator |
| VNAME |  | JV_NAME | T8JV | CHAR | 6 | 0 | Joint Venture |
| RECID |  | JV_RECIND | T8JJ | CHAR | 2 | 0 | Recovery Indicator |
| ETYPE |  | JV_ETYPE | T8JG | CHAR | 3 | 0 | Equity type |
| OTYPE |  | JV_OTYPE |  | CHAR | 4 | 0 | Joint Venture Object Type |
| JV_JIBCL |  | JV_JIBCL | T8J6A | CHAR | 3 | 0 | JIB/JIBE Class |
| JV_JIBSA |  | JV_JIBSA | T8J6C | CHAR | 5 | 0 | JIB/JIBE Subclass A |
| JV_OCO |  | JV_OR_CO |  | CHAR | 1 | 0 | JV original cost object |
| CPD_UPDAT |  | /CPD/PFP_TSTMP |  | DEC | 15 | 0 | Time Stamp |
| /CUM/INDCU |  | /CUM/INDCU |  | CHAR | 1 | 0 | CU: Order is Used for Compatible Units |
| /CUM/CMNUM |  | /CUM/CMNUM |  | CHAR | 12 | 0 | CU: Construction Measure Number |
| /CUM/AUEST |  | /CUM/AUEST |  | CHAR | 1 | 0 | CU: Automatic Copy of Estimated Costs |
| /CUM/DESNUM |  | /CUM/DESNUM |  | CHAR | 12 | 0 | CU: Design Number |
| /MRSS/PL_STRU_ID |  | /MRSS/T_PLAN_STRUCT_ID |  | NUMC | 8 | 0 | Resource planning nodes |
| /MRSS/PL_MAN_TYP |  | /MRSS/T_MANAGER_TYPE |  | CHAR | 1 | 0 | Assignment to resource planner or contact person |
| /MRSS/ORDER_PROB |  | /MRSS/T_ORDER_PROB |  | CHAR | 3 | 0 | Order probability in percent |
| /MRSS/ACT_TYPE |  | /MRSS/T_ACTIVITY_TYPE |  | CHAR | 1 | 0 | Process variant |
| /MRSS/INIT_DONE |  | /MRSS/T_INIT_DONE |  | CHAR | 1 | 0 | Internal initialization carried out once |
| /MRSS/DATACHANGE |  | /MRSS/T_USCREENCTL_DATACHANGED |  | CHAR | 1 | 0 | Data was changed in the controls on the user screen |
| /MRSS/SALES_ORG |  | VKORG |  | CHAR | 4 | 0 | Sales Organization |
| /MRSS/NW_BOOKED |  | /MRSS/T_NW_BOOKED |  | CHAR | 1 | 0 | Network Set to "Booked" |
| VAPLZ |  | GEWRK |  | CHAR | 8 | 0 | Main work center for maintenance tasks |
| WAWRK |  | WERGW |  | CHAR | 4 | 0 | Plant associated with main work center |
| FERC_IND |  | FE_IND | FERC_C7 | CHAR | 4 | 0 | Regulatory indicator |
| AUFK_STATUS |  | ACTCMB_DELE | ACTCMB_TAB | INT1 | 3 | 0 | Status Combination |
| OIHANTYP |  | OIH_HANTYP | OIH5 | CHAR | 2 | 0 | Excise Duty Handling Type |
| CLAIM_CONTROL |  | WTYSC_CLAIM_CONTROL | WTYSCC_CLM_CONT | CHAR | 1 | 0 | Claim creation control indicator |
| UPDATE_NEEDED |  | WTYSC_UPDATE_NEEDED |  | CHAR | 1 | 0 | Claim inconsistency with order indicator |
| UPDATE_CONTROL |  | WTYSC_UPDATE_CONTROL | WTYSCC_UPDT_CONT | CHAR | 1 | 0 | Claim update trigger point from service order |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| ABGSL | AUFK | MANDT | TKKAA | MANDT |
| ABGSL | AUFK | ABGSL | TKKAA | ABGSL |
| ABKRS | AUFK | MANDT | TKO08 | CLIENT |
| ABKRS | AUFK | KOKRS | TKO08 | KOKRS |
| ABKRS | AUFK | ABKRS | TKO08 | ABKRS |
| ABUKR | AUFK | ABUKR | T001 | BUKRS |
| ABUKR | AUFK | MANDT | T001 | MANDT |
| AKSTL | AUFK | AKSTL | CSKS | KOSTL |
| AKSTL | * |  | CSKS | DATBI |
| AKSTL | AUFK | MANDT | CSKS | MANDT |
| AKSTL | AUFK | KOKRS | CSKS | KOKRS |
| ANFAUFNR | AUFK | MANDT | AUFK | MANDT |
| ANFAUFNR | AUFK | ANFAUFNR | AUFK | AUFNR |
| AUART | AUFK | MANDT | T003O | CLIENT |
| AUART | AUFK | AUART | T003O | AUART |
| AUFK_STATUS | AUFK | MANDT | ACTCMB_TAB | MANDT |
| AUFK_STATUS | AUFK | AUFK_STATUS | ACTCMB_TAB | ACTCMB |
| AWSLS | AUFK | AWSLS | TKV01 | AWSLS |
| AWSLS | AUFK | MANDT | TKV01 | MANDT |
| AWSLS | TKV01 | AWOBA | TKV01 | AWOBA |
| BEMOT | AUFK | MANDT | TBMOT | MANDT |
| BEMOT | AUFK | BEMOT | TBMOT | BEMOT |
| BUKRS | AUFK | MANDT | T001 | MANDT |
| BUKRS | AUFK | BUKRS | T001 | BUKRS |
| CLAIM_CONTROL | AUFK | CLAIM_CONTROL | WTYSCC_CLM_CONT | CLAIM_CONTROL |
| CLAIM_CONTROL | SYST | MANDT | WTYSCC_CLM_CONT | MANDT |
| CYCLE | AUFK | MANDT | CSKS | MANDT |
| CYCLE | AUFK | KOKRS | CSKS | KOKRS |
| CYCLE | AUFK | CYCLE | CSKS | KOSTL |
| CYCLE | * |  | CSKS | DATBI |
| ESTNR | AUFK | MANDT | TKO03 | CLIENT |
| ESTNR | AUFK | AUART | TKO03 | ART |
| ESTNR | AUFK | ESTNR | TKO03 | ASTNR |
| ETYPE | AUFK | ETYPE | T8JG | ETYPE |
| ETYPE | * |  | T8JG | FDATE |
| ETYPE | SYST | MANDT | T8JG | MANDT |
| ETYPE | GJV_OBJDAT | BUKRS | T8JG | BUKRS |
| ETYPE | AUFK | VNAME | T8JG | VNAME |
| FERC_IND | AUFK | MANDT | FERC_C7 | MANDT |
| FERC_IND | AUFK | FERC_IND | FERC_C7 | IND |
| FUNC_AREA | AUFK | MANDT | TFKB | MANDT |
| FUNC_AREA | AUFK | FUNC_AREA | TFKB | FKBER |
| GSBER | AUFK | MANDT | TGSB | MANDT |
| GSBER | AUFK | GSBER | TGSB | GSBER |
| IVPRO | AUFK | IVPRO | TAPRF | IVPRO |
| IVPRO | AUFK | MANDT | TAPRF | MANDT |
| IZWEK | AUFK | MANDT | T087I | MANDT |
| IZWEK | AUFK | IZWEK | T087I | IZWEK |
| JV_JIBCL | SYST | MANDT | T8J6A | MANDT |
| JV_JIBCL | GJV_OBJDAT | BUKRS | T8J6A | BUKRS |
| JV_JIBCL | AUFK | JV_JIBCL | T8J6A | CLASS |
| JV_JIBSA | AUFK | JV_JIBCL | T8J6C | CLASS |
| JV_JIBSA | AUFK | JV_JIBSA | T8J6C | SUBCLASS |
| JV_JIBSA | SYST | MANDT | T8J6C | MANDT |
| JV_JIBSA | GJV_OBJDAT | BUKRS | T8J6C | BUKRS |
| KALSM | AUFK | KALSM | T683 | KALSM |
| KALSM | AUFK | MANDT | T683 | MANDT |
| KALSM | AUFK | KVEWE | T683 | KVEWE |
| KALSM | AUFK | KAPPL | T683 | KAPPL |
| KAPPL | AUFK | KAPPL | T681A | KAPPL |
| KDAUF | AUFK | MANDT | VBUK | MANDT |
| KDAUF | AUFK | KDAUF | VBUK | VBELN |
| KOKRS | AUFK | MANDT | TKA01 | MANDT |
| KOKRS | AUFK | KOKRS | TKA01 | KOKRS |
| KOSTL | AUFK | MANDT | CSKS | MANDT |
| KOSTL | AUFK | KOKRS | CSKS | KOKRS |
| KOSTL | AUFK | KOSTL | CSKS | KOSTL |
| KOSTL | * |  | CSKS | DATBI |
| KOSTV | AUFK | KOKRS | CSKS | KOKRS |
| KOSTV | AUFK | KOSTV | CSKS | KOSTL |
| KOSTV | * |  | CSKS | DATBI |
| KOSTV | AUFK | MANDT | CSKS | MANDT |
| KSTAR | AUFK | KOKRS | CSKB | KOKRS |
| KSTAR | AUFK | KSTAR | CSKB | KSTAR |
| KSTAR | * |  | CSKB | DATBI |
| KSTAR | AUFK | MANDT | CSKB | MANDT |
| KVEWE | AUFK | KVEWE | T681V | KVEWE |
| LOGSYSTEM | AUFK | LOGSYSTEM | TBDLS | LOGSYS |
| MANDT | AUFK | MANDT | T000 | MANDT |
| OBJNR | AUFK | MANDT | ONR00 | MANDT |
| OBJNR | AUFK | OBJNR | ONR00 | OBJNR |
| OIHANTYP | SYST | MANDT | OIH5 | MANDT |
| OIHANTYP | AUFK | OIHANTYP | OIH5 | HANTYP |
| PRCTR | AUFK | MANDT | CEPC | MANDT |
| PRCTR | AUFK | PRCTR | CEPC | PRCTR |
| PRCTR | * |  | CEPC | DATBI |
| PRCTR | AUFK | KOKRS | CEPC | KOKRS |
| PSPEL | AUFK | MANDT | PRPS | MANDT |
| PSPEL | AUFK | PSPEL | PRPS | PSPNR |
| RECID | SYST | MANDT | T8JJ | MANDT |
| RECID | GJV_OBJDAT | BUKRS | T8JJ | BUKRS |
| RECID | AUFK | RECID | T8JJ | RECID |
| REFNR | AUFK | MANDT | AUFK | MANDT |
| REFNR | AUFK | REFNR | AUFK | AUFNR |
| SAKNR | AUFK | MANDT | SKB1 | MANDT |
| SAKNR | AUFK | BUKRS | SKB1 | BUKRS |
| SAKNR | AUFK | SAKNR | SKB1 | SAKNR |
| SIZECL | AUFK | MANDT | TAIF5 | MANDT |
| SIZECL | AUFK | SIZECL | TAIF5 | SIZECL |
| SOWRK | AUFK | MANDT | T001W | MANDT |
| SOWRK | AUFK | SOWRK | T001W | WERKS |
| STORT | AUFK | MANDT | T499S | MANDT |
| STORT | AUFK | SOWRK | T499S | WERKS |
| STORT | AUFK | STORT | T499S | STAND |
| TXJCD | AUFK | MANDT | TTXJ | MANDT |
| TXJCD | * |  | TTXJ | KALSM |
| TXJCD | AUFK | TXJCD | TTXJ | TXJCD |
| UMWKZ | AUFK | MANDT | T087K | MANDT |
| UMWKZ | AUFK | UMWKZ | T087K | UMWKZ |
| UPDATE_CONTROL | SYST | MANDT | WTYSCC_UPDT_CONT | MANDT |
| UPDATE_CONTROL | AUFK | UPDATE_CONTROL | WTYSCC_UPDT_CONT | UPDATE_CONTROL |
| VERAA_USER | * |  | USR02 | MANDT |
| VERAA_USER | AUFK | VERAA_USER | USR02 | BNAME |
| VNAME | SYST | MANDT | T8JV | MANDT |
| VNAME | GJV_OBJDAT | BUKRS | T8JV | BUKRS |
| VNAME | AUFK | VNAME | T8JV | VNAME |
| VOGRP | AUFK | MANDT | TKAVG | MANDT |
| VOGRP | AUFK | OBJID | TKAVG | OBJID |
| VOGRP | AUFK | VOGRP | TKAVG | GRUPPE |
| VOGRP | * |  | TKAVG | ACTIVITY |
| WAERS | AUFK | WAERS | TCURC | WAERS |
| WAERS | AUFK | MANDT | TCURC | MANDT |
| WERKS | AUFK | MANDT | T001W | MANDT |
| WERKS | AUFK | WERKS | T001W | WERKS |
| ZSCHM | AUFK | MANDT | TPI01 | MANDT |
| ZSCHM | AUFK | ZSCHM | TPI01 | ZSCHM |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/aufk.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
