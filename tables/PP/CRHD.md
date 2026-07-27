---
table_name: CRHD
module: PP
short_description: "Work Center Header"
source_url: https://leanx.eu/en/sap/table/crhd.html
scraped_date: 2026-07-27
field_count: 128
key_field_count: 3
fk_relationship_count: 146
---

# CRHD — Work Center Header

## Overview
CRHD (Work Center Header) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link CRHD to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| OBJTY | Y | CR_OBJTY |  | CHAR | 2 | 0 | Object types of the CIM resource |
| OBJID | Y | CR_OBJID | CRID | NUMC | 8 | 0 | Object ID of the resource |
| BEGDA |  | BEGDATUM |  | DATS | 8 | 0 | Start Date |
| ENDDA |  | ENDDATUM |  | DATS | 8 | 0 | End Date |
| AEDAT_GRND |  | AEDTM |  | DATS | 8 | 0 | Changed on |
| AENAM_GRND |  | USRNAME |  | CHAR | 12 | 0 | User Name |
| AEDAT_VORA |  | AEDTM |  | DATS | 8 | 0 | Changed on |
| AENAM_VORA |  | USRNAME |  | CHAR | 12 | 0 | User Name |
| AEDAT_TERM |  | AEDTM |  | DATS | 8 | 0 | Changed on |
| AENAM_TERM |  | USRNAME |  | CHAR | 12 | 0 | User Name |
| AEDAT_TECH |  | AEDTM |  | DATS | 8 | 0 | Changed on |
| AENAM_TECH |  | USRNAME |  | CHAR | 12 | 0 | User Name |
| ARBPL |  | ARBPL |  | CHAR | 8 | 0 | Work center |
| WERKS |  | WERKS_D | T001W | CHAR | 4 | 0 | Plant |
| VERWE |  | AP_VERWE | TC30 | CHAR | 4 | 0 | Work Center Category |
| LVORM |  | AP_LOEVORM |  | CHAR | 1 | 0 | Deletion flag for work center |
| PAR01 |  | AP_PAR01 | TC20 | CHAR | 6 | 0 | First work center parameter (for formulas) |
| PAR02 |  | AP_PAR02 | TC20 | CHAR | 6 | 0 | Second work center parameter (for formulas) |
| PAR03 |  | AP_PAR03 | TC20 | CHAR | 6 | 0 | Third work center parameter (for formulas) |
| PAR04 |  | AP_PAR04 | TC20 | CHAR | 6 | 0 | Fourth work center parameter (for formulas) |
| PAR05 |  | AP_PAR05 | TC20 | CHAR | 6 | 0 | Fifth work center parameter (for formulas) |
| PAR06 |  | AP_PAR06 | TC20 | CHAR | 6 | 0 | Sixth work center parameter (for formulas) |
| PARU1 |  | AP_PARUNIT | T006 | UNIT | 3 | 0 | Parameter unit |
| PARU2 |  | AP_PARUNIT | T006 | UNIT | 3 | 0 | Parameter unit |
| PARU3 |  | AP_PARUNIT | T006 | UNIT | 3 | 0 | Parameter unit |
| PARU4 |  | AP_PARUNIT | T006 | UNIT | 3 | 0 | Parameter unit |
| PARU5 |  | AP_PARUNIT | T006 | UNIT | 3 | 0 | Parameter unit |
| PARU6 |  | AP_PARUNIT | T006 | UNIT | 3 | 0 | Parameter unit |
| PARV1 |  | AP_PARVAL |  | QUAN | 9 | 3 | Parameter value |
| PARV2 |  | AP_PARVAL |  | QUAN | 9 | 3 | Parameter value |
| PARV3 |  | AP_PARVAL |  | QUAN | 9 | 3 | Parameter value |
| PARV4 |  | AP_PARVAL |  | QUAN | 9 | 3 | Parameter value |
| PARV5 |  | AP_PARVAL |  | QUAN | 9 | 3 | Parameter value |
| PARV6 |  | AP_PARVAL |  | QUAN | 9 | 3 | Parameter value |
| PLANV |  | AP_PLANV | TC23 | CHAR | 3 | 0 | Key for task list usage |
| STAND |  | AP_STAND | T499S | CHAR | 10 | 0 | Work center location |
| VERAN |  | AP_VERAN | TC24 | CHAR | 3 | 0 | Person responsible for the work center |
| VGWTS |  | VORGSCHL | TC21 | CHAR | 4 | 0 | Standard value key |
| VGM01 |  | AP_VGW_MES |  | CHAR | 1 | 0 | Rule for standard value maintenance |
| VGM02 |  | AP_VGW_MES |  | CHAR | 1 | 0 | Rule for standard value maintenance |
| VGM03 |  | AP_VGW_MES |  | CHAR | 1 | 0 | Rule for standard value maintenance |
| VGM04 |  | AP_VGW_MES |  | CHAR | 1 | 0 | Rule for standard value maintenance |
| VGM05 |  | AP_VGW_MES |  | CHAR | 1 | 0 | Rule for standard value maintenance |
| VGM06 |  | AP_VGW_MES |  | CHAR | 1 | 0 | Rule for standard value maintenance |
| XDEFA |  | AP_DEFAULT |  | CHAR | 1 | 0 | Indicator: Work center for default values |
| XKOST |  | AP_XKOST |  | CHAR | 1 | 0 | Indicator: Work center is maintained for costing |
| XSPRR |  | AP_XSPRR |  | CHAR | 1 | 0 | Indicator: Work center is locked |
| XTERM |  | AP_XTERM |  | CHAR | 1 | 0 | Indicator: Work center is maintained for scheduling |
| ZGR01 |  | IDZEITGRAD | TC31 | CHAR | 3 | 0 | Key for performance efficiency rate |
| ZGR02 |  | IDZEITGRAD | TC31 | CHAR | 3 | 0 | Key for performance efficiency rate |
| ZGR03 |  | IDZEITGRAD | TC31 | CHAR | 3 | 0 | Key for performance efficiency rate |
| ZGR04 |  | IDZEITGRAD | TC31 | CHAR | 3 | 0 | Key for performance efficiency rate |
| ZGR05 |  | IDZEITGRAD | TC31 | CHAR | 3 | 0 | Key for performance efficiency rate |
| ZGR06 |  | IDZEITGRAD | TC31 | CHAR | 3 | 0 | Key for performance efficiency rate |
| KTSCH |  | KTSCH | T435 | CHAR | 7 | 0 | Standard text key |
| LOANZ |  | LOHNANZ |  | DEC | 3 | 0 | Number of Time Tickets |
| LOART |  | LOHNART |  | CHAR | 4 | 0 | Wage Type |
| LOGRP |  | LOHNGRP | T421 | CHAR | 3 | 0 | Wage group |
| QUALF |  | QUALF | T423 | CHAR | 2 | 0 | Suitability |
| RASCH |  | RUEARSCHLU | T428 | CHAR | 2 | 0 | Setup Type Key |
| STEUS |  | STEUS | T430 | CHAR | 4 | 0 | Control key |
| VGE01 |  | VGWRTEH | T006 | UNIT | 3 | 0 | Unit of measure for the standard value |
| VGE02 |  | VGWRTEH | T006 | UNIT | 3 | 0 | Unit of measure for the standard value |
| VGE03 |  | VGWRTEH | T006 | UNIT | 3 | 0 | Unit of measure for the standard value |
| VGE04 |  | VGWRTEH | T006 | UNIT | 3 | 0 | Unit of measure for the standard value |
| VGE05 |  | VGWRTEH | T006 | UNIT | 3 | 0 | Unit of measure for the standard value |
| VGE06 |  | VGWRTEH | T006 | UNIT | 3 | 0 | Unit of measure for the standard value |
| KTSCH_REF |  | KTSCH_REF |  | CHAR | 1 | 0 | Indicator: Standard text key is referenced |
| LOART_REF |  | LOART_REF |  | CHAR | 1 | 0 | Indicator: Wage type is referenced |
| LOANZ_REF |  | LOANZ_REF |  | CHAR | 1 | 0 | Indicator: Number of time tickets is referenced |
| LOGRP_REF |  | LOGRP_REF |  | CHAR | 1 | 0 | Indicator: Wage group is referenced |
| QUALF_REF |  | QUALF_REF |  | CHAR | 1 | 0 | Indicator: Suitability is referenced |
| RASCH_REF |  | RASCH_REF |  | CHAR | 1 | 0 | Indicator: Setup type key is referenced |
| STEUS_REF |  | STEUS_REF |  | CHAR | 1 | 0 | Indicator: Control key is referenced |
| FORT1 |  | AP_FORM_T1 | TC25 | CHAR | 6 | 0 | Formula for setup time |
| FORT2 |  | AP_FORM_T2 | TC25 | CHAR | 6 | 0 | Formula for the duration of processing time |
| FORT3 |  | AP_FORM_T3 | TC25 | CHAR | 6 | 0 | Formula for teardown time |
| KAPID |  | KAPID | KAKO | NUMC | 8 | 0 | Capacity ID |
| ORTGR |  | ORTSGRUPPE |  | CHAR | 4 | 0 | Location group |
| ZEIWN |  | DZEIWN | T006 | UNIT | 3 | 0 | Unit for the standard queue time |
| ZWNOR |  | DZWNOR |  | QUAN | 9 | 3 | Standard queue time |
| ZEIWM |  | DZEIWM | T006 | UNIT | 3 | 0 | Unit for the minumum queue time |
| ZWMIN |  | DZWMIN |  | QUAN | 9 | 3 | Minimum queue time |
| FORMR |  | FLGFORMART |  | CHAR | 1 | 0 | Indicator: same formulas as in capacity |
| MATYP |  | MATYP | TMATY | CHAR | 10 | 0 | Machine type |
| CPLGR |  | CPLGR | T024C | CHAR | 3 | 0 | CAPP planner group |
| SORTB |  | SORTB | TSRTB | CHAR | 9 | 0 | Sort string |
| MTRVP |  | MTRVP |  | DEC | 3 | 1 | Additional time percentage for setup |
| MTMVP |  | MTMVP |  | DEC | 3 | 1 | Additional time percentage for machines |
| MTPVP |  | MTPVP |  | DEC | 3 | 1 | Aditional time percentage for labor |
| RSANZ |  | CR_RS_ANZ |  | NUMC | 3 | 0 | Number of confirmation slips |
| PDEST |  | CR_PDEST | TSP03 | CHAR | 4 | 0 | Printer for shop papers |
| HROID |  | HROBJID | PLOGI | NUMC | 8 | 0 | Object ID |
| FORTN |  | AP_FORM_TN | TC25 | CHAR | 6 | 0 | Formula for the duration of other types of int. processing |
| ZGR01_REF |  | AP_KZREF |  | CHAR | 1 | 0 | Field is referenced |
| ZGR02_REF |  | AP_KZREF |  | CHAR | 1 | 0 | Field is referenced |
| ZGR03_REF |  | AP_KZREF |  | CHAR | 1 | 0 | Field is referenced |
| ZGR04_REF |  | AP_KZREF |  | CHAR | 1 | 0 | Field is referenced |
| ZGR05_REF |  | AP_KZREF |  | CHAR | 1 | 0 | Field is referenced |
| ZGR06_REF |  | AP_KZREF |  | CHAR | 1 | 0 | Field is referenced |
| STEUS_C |  | STEUS | T430 | CHAR | 4 | 0 | Control key |
| STEUS_I |  | STEUS | T430 | CHAR | 4 | 0 | Control key |
| STEUS_N |  | STEUS | T430 | CHAR | 4 | 0 | Control key |
| STEUS_Q |  | STEUS | T430 | CHAR | 4 | 0 | Control key |
| RUZUS |  | RUZUS | TCERS | CHAR | 4 | 0 | Key: rounding and additional values |
| RSANZ_REF |  | RSANZ_REF |  | CHAR | 1 | 0 | Indicator: Number of confirmation slips is referenced |
| HR |  | AP_KZHR |  | CHAR | 1 | 0 | Work center only resides in HR |
| PRVBE |  | PRVBE | PVBE | CHAR | 10 | 0 | Production Supply Area |
| SUBSYS |  | QEIFSUBSYS | QISUB | CHAR | 6 | 0 | Subsystem Identifier for QM Subsystem Interface |
| BDEGR |  | BDEGR |  | CHAR | 3 | 0 | Grouping for Connection to Subsystem |
| RGEKZ |  | RGEKZAP |  | CHAR | 1 | 0 | Indicator: Backflushing |
| HRTYP |  | OTYPE | T778O | CHAR | 2 | 0 | Object Type |
| SLWID |  | SLWID | TCN00 | CHAR | 7 | 0 | Key word ID for user-defined fields |
| LIFNR |  | LIFNR | LFA1 | CHAR | 10 | 0 | Account Number of Vendor or Creditor |
| SLWID_REF |  | AP_KZREF |  | CHAR | 1 | 0 | Field is referenced |
| LIFNR_REF |  | AP_KZREF |  | CHAR | 1 | 0 | Field is referenced |
| VGARB |  | VGWRTAR | T006 | UNIT | 3 | 0 | Unit of measure of work |
| VGDIM |  | VGDIMAR | T006D | CHAR | 6 | 0 | Dimension of work |
| HRPLVAR |  | PLVAR | T778P | CHAR | 2 | 0 | Plan Version |
| VGDAU |  | DAUNORE |  | UNIT | 3 | 0 | Normal duration/unit |
| STOBJ |  | J_OBJNR |  | CHAR | 22 | 0 | Object number |
| RESGR |  | MATRIX_ID | TCYMI | CHAR | 8 | 0 | Matrix identification |
| LGORT_RES |  | LGORT_RES | T001L | CHAR | 4 | 0 | Storage location storage resource |
| MIXMAT |  | MIXMAT |  | CHAR | 1 | 0 | Indicator: mixing of material allowed |
| ISTBED_KZ |  | CY_ISTBEDKZ |  | CHAR | 1 | 0 | Calculation of actual capacity requirements |
| SRTYPE |  | COCF_SR_SRTYPE | COCF_CU_SRTYPE | CHAR | 10 | 0 | Shift Report Type |
| SNTYPE |  | COCF_SN_SNTYPE | TQ80 | CHAR | 2 | 0 | Shift Note Type |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| CPLGR | CRHD | MANDT | T024C | MANDT |
| CPLGR | CRHD | CPLGR | T024C | CPLGR |
| FORT1 | CRHD | MANDT | TC25 | MANDT |
| FORT1 | CRHD | FORT1 | TC25 | IDENT |
| FORT2 | CRHD | MANDT | TC25 | MANDT |
| FORT2 | CRHD | FORT2 | TC25 | IDENT |
| FORT3 | CRHD | MANDT | TC25 | MANDT |
| FORT3 | CRHD | FORT3 | TC25 | IDENT |
| FORTN | CRHD | MANDT | TC25 | MANDT |
| FORTN | CRHD | FORTN | TC25 | IDENT |
| HROID | CRHD | HRTYP | PLOGI | OTYPE |
| HROID | CRHD | HROID | PLOGI | OBJID |
| HROID | CRHD | MANDT | PLOGI | MANDT |
| HROID | CRHD | HRPLVAR | PLOGI | PLVAR |
| HRPLVAR | CRHD | MANDT | T778P | MANDT |
| HRPLVAR | CRHD | HRPLVAR | T778P | PLVAR |
| HRTYP | CRHD | MANDT | T778O | MANDT |
| HRTYP | CRHD | HRTYP | T778O | OTYPE |
| KAPID | CRHD | KAPID | KAKO | KAPID |
| KAPID | CRHD | MANDT | KAKO | MANDT |
| KTSCH | CRHD | MANDT | T435 | MANDT |
| KTSCH | CRHD | KTSCH | T435 | VLSCH |
| LGORT_RES | CRHD | MANDT | T001L | MANDT |
| LGORT_RES | CRHD | WERKS | T001L | WERKS |
| LGORT_RES | CRHD | LGORT_RES | T001L | LGORT |
| LIFNR | CRHD | MANDT | LFA1 | MANDT |
| LIFNR | CRHD | LIFNR | LFA1 | LIFNR |
| LOGRP | CRHD | WERKS | T421 | WERKS |
| LOGRP | CRHD | LOGRP | T421 | LOGRP |
| LOGRP | CRHD | MANDT | T421 | MANDT |
| MANDT | CRHD | MANDT | T000 | MANDT |
| MATYP | CRHD | MANDT | TMATY | MANDT |
| MATYP | CRHD | MATYP | TMATY | MATYP |
| OBJID | CRHD | MANDT | CRID | MANDT |
| OBJID | CRHD | OBJTY | CRID | OBJTY |
| OBJID | CRHD | OBJID | CRID | OBJID |
| PAR01 | CRHD | MANDT | TC20 | MANDT |
| PAR01 | CRHD | PAR01 | TC20 | PARID |
| PAR02 | CRHD | MANDT | TC20 | MANDT |
| PAR02 | CRHD | PAR02 | TC20 | PARID |
| PAR03 | CRHD | PAR03 | TC20 | PARID |
| PAR03 | CRHD | MANDT | TC20 | MANDT |
| PAR04 | CRHD | MANDT | TC20 | MANDT |
| PAR04 | CRHD | PAR04 | TC20 | PARID |
| PAR05 | CRHD | MANDT | TC20 | MANDT |
| PAR05 | CRHD | PAR05 | TC20 | PARID |
| PAR06 | CRHD | PAR06 | TC20 | PARID |
| PAR06 | CRHD | MANDT | TC20 | MANDT |
| PARU1 | CRHD | MANDT | T006 | MANDT |
| PARU1 | CRHD | PARU1 | T006 | MSEHI |
| PARU2 | CRHD | PARU2 | T006 | MSEHI |
| PARU2 | CRHD | MANDT | T006 | MANDT |
| PARU3 | CRHD | MANDT | T006 | MANDT |
| PARU3 | CRHD | PARU3 | T006 | MSEHI |
| PARU4 | CRHD | MANDT | T006 | MANDT |
| PARU4 | CRHD | PARU4 | T006 | MSEHI |
| PARU5 | CRHD | MANDT | T006 | MANDT |
| PARU5 | CRHD | PARU5 | T006 | MSEHI |
| PARU6 | CRHD | MANDT | T006 | MANDT |
| PARU6 | CRHD | PARU6 | T006 | MSEHI |
| PDEST | CRHD | PDEST | TSP03 | PADEST |
| PLANV | CRHD | MANDT | TC23 | MANDT |
| PLANV | CRHD | PLANV | TC23 | PLANV |
| PRVBE | CRHD | MANDT | PVBE | MANDT |
| PRVBE | CRHD | WERKS | PVBE | WERKS |
| PRVBE | CRHD | PRVBE | PVBE | PRVBE |
| QUALF | CRHD | MANDT | T423 | MANDT |
| QUALF | CRHD | WERKS | T423 | WERKS |
| QUALF | CRHD | QUALF | T423 | QUALF |
| RASCH | CRHD | MANDT | T428 | MANDT |
| RASCH | CRHD | WERKS | T428 | WERKS |
| RASCH | CRHD | RASCH | T428 | RASCH |
| RESGR | CRHD | MANDT | TCYMI | MANDT |
| RESGR | CRHD | WERKS | TCYMI | WERKS |
| RESGR | CRHD | RESGR | TCYMI | MATRIX_ID |
| RUZUS | CRHD | MANDT | TCERS | MANDT |
| RUZUS | CRHD | RUZUS | TCERS | RUZUS |
| SLWID | CRHD | MANDT | TCN00 | MANDT |
| SLWID | CRHD | SLWID | TCN00 | SLWID |
| SNTYPE | CRHD | MANDT | TQ80 | MANDT |
| SNTYPE | CRHD | SNTYPE | TQ80 | QMART |
| SORTB | CRHD | MANDT | TSRTB | MANDT |
| SORTB | CRHD | SORTB | TSRTB | SORTB |
| SRTYPE | CRHD | MANDT | COCF_CU_SRTYPE | MANDT |
| SRTYPE | CRHD | SRTYPE | COCF_CU_SRTYPE | SRTYPE |
| STAND | CRHD | STAND | T499S | STAND |
| STAND | CRHD | MANDT | T499S | MANDT |
| STAND | CRHD | WERKS | T499S | WERKS |
| STEUS | CRHD | MANDT | T430 | MANDT |
| STEUS | '*' |  | T430 | PLNAW |
| STEUS | CRHD | STEUS | T430 | STEUS |
| STEUS_C | CRHD | MANDT | T430 | MANDT |
| STEUS_C | '*' |  | T430 | PLNAW |
| STEUS_C | CRHD | STEUS_C | T430 | STEUS |
| STEUS_I | CRHD | STEUS_I | T430 | STEUS |
| STEUS_I | CRHD | MANDT | T430 | MANDT |
| STEUS_I | '*' |  | T430 | PLNAW |
| STEUS_N | CRHD | MANDT | T430 | MANDT |
| STEUS_N | '*' |  | T430 | PLNAW |
| STEUS_N | CRHD | STEUS_N | T430 | STEUS |
| STEUS_Q | '*' |  | T430 | PLNAW |
| STEUS_Q | CRHD | STEUS_Q | T430 | STEUS |
| STEUS_Q | CRHD | MANDT | T430 | MANDT |
| SUBSYS | CRHD | MANDT | QISUB | MANDANT |
| SUBSYS | CRHD | SUBSYS | QISUB | SUBSYS |
| VERAN | CRHD | MANDT | TC24 | MANDT |
| VERAN | CRHD | WERKS | TC24 | WERKS |
| VERAN | CRHD | VERAN | TC24 | VERAN |
| VERWE | CRHD | MANDT | TC30 | MANDT |
| VERWE | CRHD | VERWE | TC30 | VERWE |
| VGARB | CRHD | MANDT | T006 | MANDT |
| VGARB | CRHD | VGARB | T006 | MSEHI |
| VGDIM | CRHD | MANDT | T006D | MANDT |
| VGDIM | CRHD | VGDIM | T006D | DIMID |
| VGE01 | CRHD | MANDT | T006 | MANDT |
| VGE01 | CRHD | VGE01 | T006 | MSEHI |
| VGE02 | CRHD | MANDT | T006 | MANDT |
| VGE02 | CRHD | VGE02 | T006 | MSEHI |
| VGE03 | CRHD | VGE03 | T006 | MSEHI |
| VGE03 | CRHD | MANDT | T006 | MANDT |
| VGE04 | CRHD | MANDT | T006 | MANDT |
| VGE04 | CRHD | VGE04 | T006 | MSEHI |
| VGE05 | CRHD | MANDT | T006 | MANDT |
| VGE05 | CRHD | VGE05 | T006 | MSEHI |
| VGE06 | CRHD | MANDT | T006 | MANDT |
| VGE06 | CRHD | VGE06 | T006 | MSEHI |
| VGWTS | CRHD | MANDT | TC21 | MANDT |
| VGWTS | CRHD | VGWTS | TC21 | VGWTS |
| WERKS | CRHD | MANDT | T001W | MANDT |
| WERKS | CRHD | WERKS | T001W | WERKS |
| ZEIWM | CRHD | MANDT | T006 | MANDT |
| ZEIWM | CRHD | ZEIWM | T006 | MSEHI |
| ZEIWN | CRHD | MANDT | T006 | MANDT |
| ZEIWN | CRHD | ZEIWN | T006 | MSEHI |
| ZGR01 | CRHD | MANDT | TC31 | MANDT |
| ZGR01 | CRHD | ZGR01 | TC31 | ID |
| ZGR02 | CRHD | ZGR02 | TC31 | ID |
| ZGR02 | CRHD | MANDT | TC31 | MANDT |
| ZGR03 | CRHD | MANDT | TC31 | MANDT |
| ZGR03 | CRHD | ZGR03 | TC31 | ID |
| ZGR04 | CRHD | MANDT | TC31 | MANDT |
| ZGR04 | CRHD | ZGR04 | TC31 | ID |
| ZGR05 | CRHD | MANDT | TC31 | MANDT |
| ZGR05 | CRHD | ZGR05 | TC31 | ID |
| ZGR06 | CRHD | MANDT | TC31 | MANDT |
| ZGR06 | CRHD | ZGR06 | TC31 | ID |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/crhd.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
