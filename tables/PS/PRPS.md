---
table_name: PRPS
module: PS
short_description: "WBS (Work Breakdown Structure) Element Master Data"
source_url: https://leanx.eu/en/sap/table/prps.html
scraped_date: 2026-07-27
field_count: 116
key_field_count: 2
fk_relationship_count: 142
---

# PRPS — WBS (Work Breakdown Structure) Element Master Data

## Overview
PRPS (WBS (Work Breakdown Structure) Element Master Data) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link PRPS to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| PSPNR | Y | PS_POSNR |  | NUMC | 8 | 0 | WBS Element |
| POSID |  | PS_POSID |  | CHAR | 24 | 0 | Work Breakdown Structure Element (WBS Element) |
| POST1 |  | PS_POST1 |  | CHAR | 40 | 0 | PS: Short description (1st text line) |
| OBJNR |  | J_OBJNR | ONR00 | CHAR | 22 | 0 | Object number |
| PSPHI |  | PS_PSPHI | PROJ | NUMC | 8 | 0 | Current number of the appropriate project |
| POSKI |  | PS_POSKI |  | CHAR | 16 | 0 | WBS element short identification |
| ERNAM |  | ERNAM |  | CHAR | 12 | 0 | Name of Person who Created the Object |
| ERDAT |  | ERDAT |  | DATS | 8 | 0 | Date on Which Record Was Created |
| AENAM |  | AENAM |  | CHAR | 12 | 0 | Name of Person Who Changed Object |
| AEDAT |  | UPDAT |  | DATS | 8 | 0 | Date on which object was last changed |
| VERNR |  | PS_VERNR | TCJ04 | NUMC | 8 | 0 | Number of the responsible person (project manager) |
| VERNA |  | PS_VERNA |  | CHAR | 25 | 0 | Name of responsible person (Project manager) |
| ASTNR |  | PS_ASTNR | TCJ05 | NUMC | 8 | 0 | Applicant number |
| ASTNA |  | PS_ASTNA |  | CHAR | 25 | 0 | Applicant |
| PBUKR |  | PS_PBUKR | T001 | CHAR | 4 | 0 | Company code for WBS element |
| PGSBR |  | PS_PGSBR | TGSB | CHAR | 4 | 0 | Business area for WBS element |
| PKOKR |  | PS_PKOKR | TKA01 | CHAR | 4 | 0 | Controlling area for WBS element |
| PRCTR |  | PRCTR | CEPC | CHAR | 10 | 0 | Profit Center |
| PRART |  | PS_PRART | TCJ1 | CHAR | 2 | 0 | Project type |
| STUFE |  | PS_STUFE |  | INT1 | 3 | 0 | Level in Project Hierarchy |
| PLAKZ |  | PS_PLAKZ |  | CHAR | 1 | 0 | Indicator: Planning element |
| BELKZ |  | PS_BELKZ |  | CHAR | 1 | 0 | Indicator: Account assignment element |
| FAKKZ |  | PS_FAKKZ |  | CHAR | 1 | 0 | Indicator: Billing element |
| NPFAZ |  | PS_NPFAR |  | CHAR | 1 | 0 | Relationship of network activity to production order |
| ZUORD |  | PS_ZUORD |  | NUMC | 1 | 0 | Network assignment |
| TRMEQ |  | PS_TRMEQ |  | CHAR | 1 | 0 | Indicator: WBS dates detailed by activity dates |
| KVEWE |  | KVEWE | T681V | CHAR | 1 | 0 | Usage of the condition table |
| KAPPL |  | KAPPL | T681A | CHAR | 2 | 0 | Application |
| KALSM |  | AUFKALSM | T683 | CHAR | 6 | 0 | Costing Sheet |
| ZSCHL |  | AUFZSCHL | TKZSL | CHAR | 6 | 0 | Overhead key |
| ABGSL |  | ABGR_SCHL | TKKAA | CHAR | 6 | 0 | Results Analysis Key |
| AKOKR |  | PS_AKOKR | TKA01 | CHAR | 4 | 0 | Controlling area of requesting cost center |
| AKSTL |  | PS_AKSTL | CSKS | CHAR | 10 | 0 | Requesting cost center |
| FKOKR |  | PS_FKOKR | TKA01 | CHAR | 4 | 0 | Controlling area of responsible cost center |
| FKSTL |  | PS_FKSTL | CSKS | CHAR | 10 | 0 | Responsible cost center |
| FABKL |  | FABKL | TFACD | CHAR | 2 | 0 | Factory calendar key |
| PSPRI |  | NW_PRIO | TCN07 | CHAR | 1 | 0 | Priority |
| EQUNR |  | EQUNR | EQUI | CHAR | 18 | 0 | Equipment Number |
| TPLNR |  | TPLNR | IFLOT | CHAR | 30 | 0 | Functional Location |
| PWPOS |  | PS_PWPOS | TCURC | CUKY | 5 | 0 | WBS element currency |
| WERKS |  | WERKS_D | T001W | CHAR | 4 | 0 | Plant |
| TXTSP |  | SPRAS | T002 | LANG | 1 | 0 | Language Key |
| SLWID |  | SLWID | TCN00 | CHAR | 7 | 0 | Key word ID for user-defined fields |
| USR00 |  | USR00PRPS |  | CHAR | 20 | 0 | 1st user field for 20 characters - WBS element- |
| USR01 |  | USR01PRPS |  | CHAR | 20 | 0 | 2nd user field 20 digits - WBS element |
| USR02 |  | USR02PRPS |  | CHAR | 10 | 0 | 3rd user-defined field 10 digits -WBS element |
| USR03 |  | USR03PRPS |  | CHAR | 10 | 0 | 4th user-defined field 10 digits -WBS element |
| USR04 |  | USR04PRPS |  | QUAN | 13 | 3 | 1st user-defined field for quantity(length 10,3) WBS element |
| USE04 |  | USE04PRPS | T006 | UNIT | 3 | 0 | 1st user defined field for quantity field unit - WBS element |
| USR05 |  | USR05PRPS |  | QUAN | 13 | 3 | 2nd use field for quantity (length 10,3) WBS element |
| USE05 |  | USE05PRPS | T006 | UNIT | 3 | 0 | 2nd user defined field for quantity field unit - WBS element |
| USR06 |  | USR06PRPS |  | CURR | 13 | 3 | 1st user field for values (length 10,3) WBS element |
| USE06 |  | USE06PRPS | TCURC | CUKY | 5 | 0 | 1st user defined field for value field unit - WBS element |
| USR07 |  | USR07PRPS |  | CURR | 13 | 3 | 2nd user field for values (length 10,3) -WBS element |
| USE07 |  | USE07PRPS | TCURC | CUKY | 5 | 0 | 2nd user defined field for value field unit - WBS element |
| USR08 |  | USR08PRPS |  | DATS | 8 | 0 | 1st user field for date -WBS element |
| USR09 |  | USR09PRPS |  | DATS | 8 | 0 | 2nd user field for date -WBS element |
| USR10 |  | USR10PRPS |  | CHAR | 1 | 0 | 1st user field for 'Ind. for evaluations' WBS elem. |
| USR11 |  | USR11PRPS |  | CHAR | 1 | 0 | 2nd user field for 'Indicator for eval.s' WBS elemnt |
| KOSTL |  | PS_KOSTL | CSKS | CHAR | 10 | 0 | Cost center to which costs are actually posted |
| KTRG |  | KSTRG | CKPH | CHAR | 12 | 0 | Cost Object |
| BERST |  | PS_BERST |  | CHAR | 16 | 0 | Authorization key for project master data |
| BERTR |  | PS_BERTR |  | CHAR | 16 | 0 | Authorization key for project dates (WBS) |
| BERKO |  | PS_BERKO |  | CHAR | 16 | 0 | Authorization key for costs and revenues |
| BERBU |  | PS_BERBU |  | CHAR | 16 | 0 | Authorization key for project budget |
| CLASF |  | PS_CLASF |  | CHAR | 1 | 0 | Indicator: WBS element used in project summarization |
| SPSNR |  | PS_SPSNR | PRPSS | NUMC | 8 | 0 | Std WBS: Internal project item number (w/exit on ID) |
| SCOPE |  | SCOPE_CV |  | CHAR | 2 | 0 | Object Class |
| XSTAT |  | PS_XSTAT |  | CHAR | 1 | 0 | Statistical WBS element |
| TXJCD |  | TXJCD | TTXJ | CHAR | 15 | 0 | Tax Jurisdiction |
| ZSCHM |  | PS_ZSCHM | TPI01 | CHAR | 7 | 0 | Interest Profile for Project/Order Interest Calculation |
| IMPRF |  | IM_PROFIL | TAPRF | CHAR | 6 | 0 | Investment measure profile |
| EVGEW |  | EV_WEIGHTD |  | DEC | 8 | 0 | Aggregation weight for POC (PS progress) |
| AENNR |  | AENNR | AENR | CHAR | 12 | 0 | Change Number |
| SUBPR |  | PS_SUBPR | PRTP | CHAR | 12 | 0 | Sub-project in work breakdown structure |
| POSTU |  | PS_POSTU |  | CHAR | 40 | 0 | PS: Short description (1st text line) in all caps |
| PLINT |  | PLINT |  | CHAR | 1 | 0 | Indicator for Integrated Planning |
| LOEVM |  | LOEVM |  | CHAR | 1 | 0 | Deletion Indicator |
| KZBWS |  | KZBWS |  | CHAR | 1 | 0 | Valuation of Special Stock |
| FPLNR |  | FPLNR |  | CHAR | 10 | 0 | Billing plan number / invoicing plan number |
| TADAT |  | TABGDAT |  | DATS | 8 | 0 | Technically complete date |
| IZWEK |  | IZWEK | T087I | CHAR | 2 | 0 | Reason for investment |
| ISIZE |  | IM_SIZECL | TAIF5 | CHAR | 2 | 0 | Scale of investment objects |
| IUMKZ |  | AM_UMWKZ | T087K | CHAR | 5 | 0 | Reason for environmental investment |
| ABUKR |  | IM_ABUKRS | T001 | CHAR | 4 | 0 | Requesting company code |
| GRPKZ |  | GRPSPKZ |  | CHAR | 1 | 0 | Indicator: Grouping WBS element |
| PGPRF |  | PGPROFID | TPGPRF | CHAR | 6 | 0 | Distribution profile |
| LOGSYSTEM |  | LOGSYSTEM |  | CHAR | 10 | 0 | Logical System |
| PSPNR_LOGS |  | NUM08 |  | NUMC | 8 | 0 | Numeric field length 8 |
| STORT |  | PS_STORT | T499S | CHAR | 10 | 0 | Location |
| FUNC_AREA |  | FKBER | TFKB | CHAR | 16 | 0 | Functional Area |
| KLVAR |  | CK_KLVAR |  | CHAR | 4 | 0 | Costing Variant |
| KALNR |  | CK_KALNR |  | NUMC | 12 | 0 | Cost Estimate Number for Cost Est. w/o Qty Structure |
| POSID_EDIT |  | PS_POSID_EDIT |  | CHAR | 24 | 0 | Work Breakdown Structure Element (WBS Element) Edited |
| PSPKZ |  | PL_PSPKZ |  | CHAR | 1 | 0 | Indicator: WBS element for production lot |
| MATNR |  | MATNR |  | CHAR | 18 | 0 | Material Number |
| VLPSP |  | PL_PSP_PNR |  | NUMC | 8 | 0 | WBS: Reference work breakdown structure element |
| VLPKZ |  | PL_VLPKZ |  | CHAR | 1 | 0 | Indicator: Reference WBS element for production lot |
| SORT1 |  | PL_SORT1 |  | CHAR | 10 | 0 | Sort string 1 for production lot |
| SORT2 |  | PL_SORT2 |  | CHAR | 10 | 0 | Sort string 2 for production lot |
| SORT3 |  | PL_SORT3 |  | CHAR | 10 | 0 | Sort string 3 for production lot |
| VNAME |  | JV_NAME | T8JV | CHAR | 6 | 0 | Joint Venture |
| RECID |  | JV_RECIND | T8JJ | CHAR | 2 | 0 | Recovery Indicator |
| ETYPE |  | JV_ETYPE | T8JE | CHAR | 3 | 0 | Equity type |
| OTYPE |  | JV_OTYPE |  | CHAR | 4 | 0 | Joint Venture Object Type |
| JIBCL |  | JV_JIBCL | T8J6A | CHAR | 3 | 0 | JIB/JIBE Class |
| JIBSA |  | JV_JIBSA | T8J6C | CHAR | 5 | 0 | JIB/JIBE Subclass A |
| CGPL_GUID16 |  | CGPL_GUID16_R3 |  | RAW | 16 | 0 | Generic project planning: GUID from external R/3 system |
| CGPL_LOGSYS |  | CGPL_LOGSYS |  | CHAR | 10 | 0 | Generic project planning: Log. system for CGPL_GUID16_R3 |
| CGPL_OBJTYPE |  | CGPL_OBJECT_TYPE_R3 |  | CHAR | 3 | 0 | Generic project planning: object type from ext. R/3 system |
| ADPSP |  | ADDCOMPARE_CORE |  | CHAR | 40 | 0 | Reference Element PM/PS |
| RFIPPNT |  | CN_RPIP | TCNRPIP | CHAR | 20 | 0 | Reference Point for Relationship Between iPPE and PS |
| CPD_UPDAT |  | /CPD/PFP_TSTMP |  | DEC | 15 | 0 | Time Stamp |
| FERC_IND |  | FE_IND | FERC_C7 | CHAR | 4 | 0 | Regulatory indicator |
| PRPS_STATUS |  | ACTCMB_DELE | ACTCMB_TAB | INT1 | 3 | 0 | Status Combination |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| ABGSL | PRPS | ABGSL | TKKAA | ABGSL |
| ABGSL | PRPS | MANDT | TKKAA | MANDT |
| ABUKR | SYST | MANDT | T001 | MANDT |
| ABUKR | PRPS | ABUKR | T001 | BUKRS |
| AENNR | PRPS | MANDT | AENR | MANDT |
| AENNR | PRPS | AENNR | AENR | AENNR |
| AKOKR | PRPS | MANDT | TKA01 | MANDT |
| AKOKR | PRPS | AKOKR | TKA01 | KOKRS |
| AKSTL | PRPS | MANDT | CSKS | MANDT |
| AKSTL | PRPS | AKOKR | CSKS | KOKRS |
| AKSTL | PRPS | AKSTL | CSKS | KOSTL |
| AKSTL | * |  | CSKS | DATBI |
| ASTNR | PRPS | MANDT | TCJ05 | MANDT |
| ASTNR | PRPS | ASTNR | TCJ05 | ASTNR |
| EQUNR | PRPS | MANDT | EQUI | MANDT |
| EQUNR | PRPS | EQUNR | EQUI | EQUNR |
| ETYPE | PRPS | PBUKR | T8JE | BUKRS |
| ETYPE | PRPS | ETYPE | T8JE | ETYPE |
| ETYPE | PRPS | MANDT | T8JE | MANDT |
| FABKL | PRPS | FABKL | TFACD | IDENT |
| FERC_IND | PRPS | MANDT | FERC_C7 | MANDT |
| FERC_IND | PRPS | FERC_IND | FERC_C7 | IND |
| FKOKR | PRPS | MANDT | TKA01 | MANDT |
| FKOKR | PRPS | FKOKR | TKA01 | KOKRS |
| FKSTL | PRPS | FKOKR | CSKS | KOKRS |
| FKSTL | PRPS | FKSTL | CSKS | KOSTL |
| FKSTL | * |  | CSKS | DATBI |
| FKSTL | PRPS | MANDT | CSKS | MANDT |
| FUNC_AREA | PRPS | FUNC_AREA | TFKB | FKBER |
| FUNC_AREA | SYST | MANDT | TFKB | MANDT |
| IMPRF | PRPS | MANDT | TAPRF | MANDT |
| IMPRF | PRPS | IMPRF | TAPRF | IVPRO |
| ISIZE | SY | MANDT | TAIF5 | MANDT |
| ISIZE | PRPS | ISIZE | TAIF5 | SIZECL |
| IUMKZ | SY | MANDT | T087K | MANDT |
| IUMKZ | PRPS | IUMKZ | T087K | UMWKZ |
| IZWEK | SY | MANDT | T087I | MANDT |
| IZWEK | PRPS | IZWEK | T087I | IZWEK |
| JIBCL | PRPS | JIBCL | T8J6A | CLASS |
| JIBCL | PRPS | MANDT | T8J6A | MANDT |
| JIBCL | PRPS | PBUKR | T8J6A | BUKRS |
| JIBSA | PRPS | MANDT | T8J6C | MANDT |
| JIBSA | PRPS | PBUKR | T8J6C | BUKRS |
| JIBSA | PRPS | JIBCL | T8J6C | CLASS |
| JIBSA | PRPS | JIBSA | T8J6C | SUBCLASS |
| KALSM | PRPS | KVEWE | T683 | KVEWE |
| KALSM | PRPS | KAPPL | T683 | KAPPL |
| KALSM | PRPS | KALSM | T683 | KALSM |
| KALSM | PRPS | MANDT | T683 | MANDT |
| KAPPL | PRPS | KAPPL | T681A | KAPPL |
| KOSTL | * |  | CSKS | DATBI |
| KOSTL | PRPS | MANDT | CSKS | MANDT |
| KOSTL | PRPS | FKOKR | CSKS | KOKRS |
| KOSTL | PRPS | KOSTL | CSKS | KOSTL |
| KTRG | PRPS | MANDT | CKPH | MANDT |
| KTRG | PRPS | KTRG | CKPH | KSTRG |
| KTRG | PRPS | AEDAT | CKPH | DATBI |
| KVEWE | PRPS | KVEWE | T681V | KVEWE |
| MANDT | PRPS | MANDT | T000 | MANDT |
| OBJNR | PRPS | MANDT | ONR00 | MANDT |
| OBJNR | PRPS | OBJNR | ONR00 | OBJNR |
| PBUKR | PRPS | MANDT | T001 | MANDT |
| PBUKR | PRPS | PBUKR | T001 | BUKRS |
| PGPRF | SY | MANDT | TPGPRF | MANDT |
| PGPRF | PRPS | PGPRF | TPGPRF | PROFID |
| PGSBR | PRPS | MANDT | TGSB | MANDT |
| PGSBR | PRPS | PGSBR | TGSB | GSBER |
| PKOKR | PRPS | MANDT | TKA01 | MANDT |
| PKOKR | PRPS | PKOKR | TKA01 | KOKRS |
| PRART | PRPS | MANDT | TCJ1 | MANDT |
| PRART | PRPS | PRART | TCJ1 | PRART |
| PRCTR | * |  | CEPC | DATBI |
| PRCTR | * |  | CEPC | KOKRS |
| PRCTR | PRPS | MANDT | CEPC | MANDT |
| PRCTR | PRPS | PRCTR | CEPC | PRCTR |
| PRPS_STATUS | PRPS | MANDT | ACTCMB_TAB | MANDT |
| PRPS_STATUS | PRPS | PRPS_STATUS | ACTCMB_TAB | ACTCMB |
| PSPHI | PRPS | PSPHI | PROJ | PSPNR |
| PSPHI | PRPS | MANDT | PROJ | MANDT |
| PSPRI | PRPS | PSPRI | TCN07 | NPRIO |
| PSPRI | PRPS | MANDT | TCN07 | MANDT |
| PWPOS | PRPS | MANDT | TCURC | MANDT |
| PWPOS | PRPS | PWPOS | TCURC | WAERS |
| RECID | PRPS | MANDT | T8JJ | MANDT |
| RECID | PRPS | PBUKR | T8JJ | BUKRS |
| RECID | PRPS | RECID | T8JJ | RECID |
| RFIPPNT | SYST | MANDT | TCNRPIP | MANDT |
| RFIPPNT | PRPS | RFIPPNT | TCNRPIP | RFPNT |
| SLWID | PRPS | MANDT | TCN00 | MANDT |
| SLWID | PRPS | SLWID | TCN00 | SLWID |
| SPSNR | PRPS | MANDT | PRPSS | MANDT |
| SPSNR | PRPS | SPSNR | PRPSS | PSPNR |
| STORT | PRPS | WERKS | T499S | WERKS |
| STORT | PRPS | STORT | T499S | STAND |
| STORT | SYST | MANDT | T499S | MANDT |
| SUBPR | PRPS | MANDT | PRTP | MANDT |
| SUBPR | PRPS | SUBPR | PRTP | SUBPR |
| TPLNR | PRPS | MANDT | IFLOT | MANDT |
| TPLNR | PRPS | TPLNR | IFLOT | TPLNR |
| TXJCD | PRPS | MANDT | TTXJ | MANDT |
| TXJCD | T005 | KALSM | TTXJ | KALSM |
| TXJCD | PRPS | TXJCD | TTXJ | TXJCD |
| TXTSP | PRPS | TXTSP | T002 | SPRAS |
| USE04 | PRPS | MANDT | T006 | MANDT |
| USE04 | PRPS | USE04 | T006 | MSEHI |
| USE05 | PRPS | USE05 | T006 | MSEHI |
| USE05 | PRPS | MANDT | T006 | MANDT |
| USE06 | PRPS | MANDT | TCURC | MANDT |
| USE06 | PRPS | USE06 | TCURC | WAERS |
| USE07 | PRPS | MANDT | TCURC | MANDT |
| USE07 | PRPS | USE07 | TCURC | WAERS |
| VERNR | PRPS | MANDT | TCJ04 | MANDT |
| VERNR | PRPS | VERNR | TCJ04 | VERNR |
| VNAME | PRPS | MANDT | T8JV | MANDT |
| VNAME | PRPS | PBUKR | T8JV | BUKRS |
| VNAME | PRPS | VNAME | T8JV | VNAME |
| WERKS | PRPS | WERKS | T001W | WERKS |
| WERKS | PRPS | MANDT | T001W | MANDT |
| ZSCHL | PRPS | MANDT | TKZSL | MANDT |
| ZSCHL | PRPS | ZSCHL | TKZSL | ZSCHL |
| ZSCHM | PRPS | ZSCHM | TPI01 | ZSCHM |
| ZSCHM | PRPS | MANDT | TPI01 | MANDT |
| ZZPS01 | SYST | LANGU | ZZZ_PS01 | LANGU |
| ZZPS01 | PRPS | ZZPS01 | ZZZ_PS01 | ZZPS01 |
| ZZPS01 | * |  | ZZZ_PS01 | DESCR |
| ZZPS01 | SYST | MANDT | ZZZ_PS01 | MANDT |
| ZZPS02 | PRPS | ZZPS02 | ZZZ_PS02 | ZZPS02 |
| ZZPS02 | * |  | ZZZ_PS02 | DESCR |
| ZZPS02 | SYST | MANDT | ZZZ_PS02 | MANDT |
| ZZPS02 | SYST | LANGU | ZZZ_PS02 | LANGU |
| ZZPS03 | SYST | MANDT | ZZZ_PS03 | MANDT |
| ZZPS03 | SYST | LANGU | ZZZ_PS03 | LANGU |
| ZZPS03 | PRPS | ZZPS03 | ZZZ_PS03 | ZZPS03 |
| ZZPS03 | * |  | ZZZ_PS03 | DESCR |
| ZZPS04 | SYST | MANDT | ZZZ_PS04 | MANDT |
| ZZPS04 | SYST | LANGU | ZZZ_PS04 | LANGU |
| ZZPS04 | PRPS | ZZPS04 | ZZZ_PS04 | ZZPS04 |
| ZZPS04 | * |  | ZZZ_PS04 | DESCR |
| ZZPS05 | SYST | LANGU | ZZZ_PS05 | LANGU |
| ZZPS05 | PRPS | ZZPS05 | ZZZ_PS05 | ZZPS05 |
| ZZPS05 | * |  | ZZZ_PS05 | DESCR |
| ZZPS05 | SYST | MANDT | ZZZ_PS05 | MANDT |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/prps.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
