---
table_name: PROJ
module: PS
short_description: "Project definition"
source_url: https://leanx.eu/en/sap/table/proj.html
scraped_date: 2026-07-27
field_count: 95
key_field_count: 2
fk_relationship_count: 113
---

# PROJ — Project definition

## Overview
PROJ (Project definition) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link PROJ to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| PSPNR | Y | PS_INTNR |  | NUMC | 8 | 0 | Project definition (internal) |
| PSPID |  | PS_PSPID |  | CHAR | 24 | 0 | Project Definition |
| POST1 |  | PS_POST1 |  | CHAR | 40 | 0 | PS: Short description (1st text line) |
| OBJNR |  | J_OBJNR | ONR00 | CHAR | 22 | 0 | Object number |
| ERNAM |  | ERNAM |  | CHAR | 12 | 0 | Name of Person who Created the Object |
| ERDAT |  | ERDAT |  | DATS | 8 | 0 | Date on Which Record Was Created |
| AENAM |  | AENAM |  | CHAR | 12 | 0 | Name of Person Who Changed Object |
| AEDAT |  | UPDAT |  | DATS | 8 | 0 | Date on which object was last changed |
| KIMSK |  | PS_KIMSK |  | CHAR | 24 | 0 | Selection mask for WBS element short IDs |
| AUTOD |  | PS_AUTOD |  | CHAR | 1 | 0 | Automatic value transfer from WBS element to project def. |
| STSPD |  | PS_STSPD | TJ20 | CHAR | 8 | 0 | Status profile for project definition |
| STSPR |  | PS_STSPR | TJ20 | CHAR | 8 | 0 | Status profile for WBS element |
| VERNR |  | PS_VERNR | TCJ04 | NUMC | 8 | 0 | Number of the responsible person (project manager) |
| VERNA |  | PS_VERNA |  | CHAR | 25 | 0 | Name of responsible person (Project manager) |
| ASTNR |  | PS_ASTNR | TCJ05 | NUMC | 8 | 0 | Applicant number |
| ASTNA |  | PS_ASTNA |  | CHAR | 25 | 0 | Applicant |
| VBUKR |  | PS_VBUKR | T001 | CHAR | 4 | 0 | Company code for the project |
| VGSBR |  | PS_VGSBR | TGSB | CHAR | 4 | 0 | Business area for the project |
| VKOKR |  | PS_VKOKR | TKA01 | CHAR | 4 | 0 | Controlling area for the project |
| PRCTR |  | PRCTR | CEPC | CHAR | 10 | 0 | Profit Center |
| PWHIE |  | PS_PWHIE | TCURC | CUKY | 5 | 0 | WBS currency (project definition) |
| ZUORD |  | PS_ZUORD |  | NUMC | 1 | 0 | Network assignment |
| TRMEQ |  | PS_TRMEQ |  | CHAR | 1 | 0 | Indicator: WBS dates detailed by activity dates |
| PLFAZ |  | PS_PLFAZ |  | DATS | 8 | 0 | Project planned start date |
| PLSEZ |  | PS_PLSEZ |  | DATS | 8 | 0 | Project planned finish date |
| WERKS |  | WERKS_D | T001W | CHAR | 4 | 0 | Plant |
| KALID |  | FABKL | TFACD | CHAR | 2 | 0 | Factory calendar key |
| VGPLF |  | PS_VGPLF |  | NUMC | 1 | 0 | Planning method for project basic dates |
| EWPLF |  | PS_EWPLF |  | NUMC | 1 | 0 | Planning method for project forecast dates |
| ZTEHT |  | PS_ZTEHT | T006 | UNIT | 3 | 0 | Time unit in time scheduling |
| NZANZ |  | NETZOBERFL |  | CHAR | 1 | 0 | Indicator: Network header visible to end user |
| PLNAW |  | PLNAW | TCA09 | CHAR | 1 | 0 | Application of the task list |
| VPROF |  | PROFIDNZPL | TCN41 | CHAR | 7 | 0 | Network profile |
| PROFL |  | PROFIDPROJ | TCJ41 | CHAR | 7 | 0 | Project Profile |
| BPROF |  | BP_BPROFIL | TBP1C | CHAR | 6 | 0 | Budget Profile |
| TXTSP |  | SPRAS | T002 | LANG | 1 | 0 | Language Key |
| KOSTL |  | KOSTL | CSKS | CHAR | 10 | 0 | Cost Center |
| KTRG |  | KSTRG | CKPH | CHAR | 12 | 0 | Cost Object |
| AEDTE |  | PS_AEDTE |  | DATS | 8 | 0 | Date of last scheduling of the overall network (basic dates) |
| AEDTP |  | PS_AEDTP |  | DATS | 8 | 0 | Date of last scheduling of the overall network (forecast) |
| BERST |  | PS_BERST |  | CHAR | 16 | 0 | Authorization key for project master data |
| BERTR |  | PS_BERTR |  | CHAR | 16 | 0 | Authorization key for project dates (WBS) |
| BERKO |  | PS_BERKO |  | CHAR | 16 | 0 | Authorization key for costs and revenues |
| BERBU |  | PS_BERBU |  | CHAR | 16 | 0 | Authorization key for project budget |
| SPSNR |  | PS_ISPSP | PROJS | NUMC | 8 | 0 | Current number for standard project |
| BESTA |  | PS_BESTAND |  | CHAR | 1 | 0 | Project stock |
| SCOPE |  | SCOPE_CV |  | CHAR | 2 | 0 | Object Class |
| XSTAT |  | PS_XSTAT |  | CHAR | 1 | 0 | Statistical WBS element |
| TXJCD |  | TXJCD | TTXJ | CHAR | 15 | 0 | Tax Jurisdiction |
| ZSCHM |  | PS_ZSCHM | TPI01 | CHAR | 7 | 0 | Interest Profile for Project/Order Interest Calculation |
| SCPRF |  | PS_SCHDPRF | TCXPS | CHAR | 12 | 0 | Profile for WBS scheduling |
| IMPRF |  | IM_PROFIL | TAPRF | CHAR | 6 | 0 | Investment measure profile |
| FMPRF |  | PSFM_PRF | TBP1C | CHAR | 6 | 0 | Payment plan profile |
| ABGSL |  | ABGR_SCHL | TKKAA | CHAR | 6 | 0 | Results Analysis Key |
| POSTU |  | PS_POSTU |  | CHAR | 40 | 0 | PS: Short description (1st text line) in all caps |
| PPROF |  | BP_PPROFIL | TBP1C | CHAR | 6 | 0 | Planning profile |
| PLINT |  | PLINT |  | CHAR | 1 | 0 | Indicator for Integrated Planning |
| LOEVM |  | LOEVM |  | CHAR | 1 | 0 | Deletion Indicator |
| INACT |  | PS_INACT |  | CHAR | 1 | 0 | Indicator: Project definition inactive |
| KZBWS |  | KZBWS |  | CHAR | 1 | 0 | Valuation of Special Stock |
| SMPRF |  | SIM_PROFIL | TCN54 | CHAR | 7 | 0 | Simulation profile |
| FLGVRG |  | PS_FLGVRG |  | CHAR | 1 | 0 | Indicator: Bottom-up calculation with activity dates |
| GRTOP |  | GRONTOP |  | CHAR | 1 | 0 | Indicator: Automatic requirements grouping |
| PGPRF |  | PGPROFID | TPGPRF | CHAR | 6 | 0 | Distribution profile |
| STORT |  | PS_STORT | T499S | CHAR | 10 | 0 | Location |
| LOGSYSTEM |  | LOGSYSTEM |  | CHAR | 10 | 0 | Logical System |
| KZERB |  | PS_KZERB |  | CHAR | 1 | 0 | Indicator: Project summarization via master data charact. |
| PARGR |  | PARGR | V_TVPG_S | CHAR | 4 | 0 | Partner Determination Procedure |
| FUNC_AREA |  | FKBER | TFKB | CHAR | 16 | 0 | Functional Area |
| VKORG |  | VKORG | TVKO | CHAR | 4 | 0 | Sales Organization |
| VTWEG |  | VTWEG | TVKOV | CHAR | 2 | 0 | Distribution Channel |
| SPART |  | SPART | TVTA | CHAR | 2 | 0 | Division |
| DPPPROF |  | AD01PROFNR | AD01C_PROF | CHAR | 8 | 0 | Dynamic Item Processor Profile |
| VPKSTU |  | SEU_LEVEL |  | NUMC | 2 | 0 | Node level |
| PSPID_EDIT |  | PS_PSPID_EDIT |  | CHAR | 24 | 0 | Project Number (External) Edited |
| VNAME |  | JV_NAME | T8JV | CHAR | 6 | 0 | Joint Venture |
| RECID |  | JV_RECIND | T8JJ | CHAR | 2 | 0 | Recovery Indicator |
| ETYPE |  | JV_ETYPE | T8JE | CHAR | 3 | 0 | Equity type |
| OTYPE |  | JV_OTYPE |  | CHAR | 4 | 0 | Joint Venture Object Type |
| JIBCL |  | JV_JIBCL | T8J6A | CHAR | 3 | 0 | JIB/JIBE Class |
| JIBSA |  | JV_JIBSA | T8J6C | CHAR | 5 | 0 | JIB/JIBE Subclass A |
| ZFILEPATH |  | CHAR40 |  | CHAR | 40 | 0 | Character field of length 40 |
| ZFILE1NAME |  | CHAR20 |  | CHAR | 20 | 0 | Char 20 |
| ZFILE1EXTE |  | CHAR3 |  | CHAR | 3 | 0 | 3-Byte field |
| ZFILE2NAME |  | CHAR20 |  | CHAR | 20 | 0 | Char 20 |
| ZFILE2EXTE |  | CHAR3 |  | CHAR | 3 | 0 | 3-Byte field |
| ZFILE3NAME |  | CHAR20 |  | CHAR | 20 | 0 | Char 20 |
| ZFILE3EXTE |  | CHAR3 |  | CHAR | 3 | 0 | 3-Byte field |
| SCHTYP |  | PS_SCHED_TYPE |  | CHAR | 1 | 0 | Scheduling scenario |
| SPROG |  | PS_SPROG |  | DATS | 8 | 0 | Forecast start date of project definition |
| EPROG |  | PS_EPROG |  | DATS | 8 | 0 | Forecast finish date for project definition |
| CPD_UPDAT |  | /CPD/PFP_TSTMP |  | DEC | 15 | 0 | Time Stamp |
| FERC_IND |  | FE_IND | FERC_C7 | CHAR | 4 | 0 | Regulatory indicator |
| PROJ_STATUS |  | ACTCMB_DELE | ACTCMB_TAB | INT1 | 3 | 0 | Status Combination |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| ABGSL | PROJ | MANDT | TKKAA | MANDT |
| ABGSL | PROJ | ABGSL | TKKAA | ABGSL |
| ASTNR | PROJ | MANDT | TCJ05 | MANDT |
| ASTNR | PROJ | ASTNR | TCJ05 | ASTNR |
| BPROF | '41' |  | TBP1C | WRTTP |
| BPROF | PROJ | MANDT | TBP1C | MANDT |
| BPROF | PROJ | BPROF | TBP1C | PROFIL |
| BPROF | 'P' |  | TBP1C | APPLIK |
| DPPPROF | SYST | MANDT | AD01C_PROF | MANDT |
| DPPPROF | PROJ | DPPPROF | AD01C_PROF | PROFNR |
| DPPPROF | * |  | AD01C_PROF | DPUS |
| ETYPE | PROJ | MANDT | T8JE | MANDT |
| ETYPE | PROJ | VBUKR | T8JE | BUKRS |
| ETYPE | PROJ | ETYPE | T8JE | ETYPE |
| FERC_IND | PROJ | MANDT | FERC_C7 | MANDT |
| FERC_IND | PROJ | FERC_IND | FERC_C7 | IND |
| FMPRF | PROJ | MANDT | TBP1C | MANDT |
| FMPRF | PROJ | FMPRF | TBP1C | PROFIL |
| FMPRF | 'P' |  | TBP1C | APPLIK |
| FMPRF | '62' |  | TBP1C | WRTTP |
| FUNC_AREA | SYST | MANDT | TFKB | MANDT |
| FUNC_AREA | PROJ | FUNC_AREA | TFKB | FKBER |
| IMPRF | PROJ | MANDT | TAPRF | MANDT |
| IMPRF | PROJ | IMPRF | TAPRF | IVPRO |
| JIBCL | PROJ | MANDT | T8J6A | MANDT |
| JIBCL | PROJ | VBUKR | T8J6A | BUKRS |
| JIBCL | PROJ | JIBCL | T8J6A | CLASS |
| JIBSA | PROJ | JIBCL | T8J6C | CLASS |
| JIBSA | PROJ | JIBSA | T8J6C | SUBCLASS |
| JIBSA | PROJ | MANDT | T8J6C | MANDT |
| JIBSA | PROJ | VBUKR | T8J6C | BUKRS |
| KALID | PROJ | KALID | TFACD | IDENT |
| KOSTL | PROJ | MANDT | CSKS | MANDT |
| KOSTL | PROJ | VKOKR | CSKS | KOKRS |
| KOSTL | PROJ | KOSTL | CSKS | KOSTL |
| KOSTL | PROJ | PLFAZ | CSKS | DATBI |
| KTRG | PROJ | PLFAZ | CKPH | DATBI |
| KTRG | PROJ | MANDT | CKPH | MANDT |
| KTRG | PROJ | KTRG | CKPH | KSTRG |
| MANDT | PROJ | MANDT | T000 | MANDT |
| OBJNR | PROJ | MANDT | ONR00 | MANDT |
| OBJNR | PROJ | OBJNR | ONR00 | OBJNR |
| PARGR | * |  | V_TVPG_S | SPRAS |
| PARGR | SY | MANDT | V_TVPG_S | MANDT |
| PARGR | PROJ | PARGR | V_TVPG_S | PARGR |
| PARGR | * |  | V_TVPG_S | PAOBJ |
| PGPRF | SY | MANDT | TPGPRF | MANDT |
| PGPRF | PROJ | PGPRF | TPGPRF | PROFID |
| PLNAW | PROJ | PLNAW | TCA09 | PLNAW |
| PLNAW | PROJ | MANDT | TCA09 | MANDT |
| PPROF | PROJ | MANDT | TBP1C | MANDT |
| PPROF | PROJ | PPROF | TBP1C | PROFIL |
| PPROF | 'P' |  | TBP1C | APPLIK |
| PPROF | '01' |  | TBP1C | WRTTP |
| PRCTR | PROJ | PRCTR | CEPC | PRCTR |
| PRCTR | * |  | CEPC | DATBI |
| PRCTR | * |  | CEPC | KOKRS |
| PRCTR | PROJ | MANDT | CEPC | MANDT |
| PROFL | PROJ | PROFL | TCJ41 | PROFIDPROJ |
| PROFL | PROJ | MANDT | TCJ41 | MANDT |
| PROJ_STATUS | PROJ | MANDT | ACTCMB_TAB | MANDT |
| PROJ_STATUS | PROJ | PROJ_STATUS | ACTCMB_TAB | ACTCMB |
| PWHIE | PROJ | MANDT | TCURC | MANDT |
| PWHIE | PROJ | PWHIE | TCURC | WAERS |
| RECID | PROJ | MANDT | T8JJ | MANDT |
| RECID | PROJ | VBUKR | T8JJ | BUKRS |
| RECID | PROJ | RECID | T8JJ | RECID |
| SCPRF | PROJ | MANDT | TCXPS | MANDT |
| SCPRF | PROJ | SCPRF | TCXPS | PROFIL |
| SMPRF | PROJ | SMPRF | TCN54 | VER_PROFIL |
| SMPRF | PROJ | MANDT | TCN54 | MANDT |
| SPART | PROJ | VTWEG | TVTA | VTWEG |
| SPART | PROJ | SPART | TVTA | SPART |
| SPART | SYST | MANDT | TVTA | MANDT |
| SPART | PROJ | VKORG | TVTA | VKORG |
| SPSNR | PROJ | MANDT | PROJS | MANDT |
| SPSNR | PROJ | SPSNR | PROJS | PSPNR |
| STORT | PROJ | STORT | T499S | STAND |
| STORT | SYST | MANDT | T499S | MANDT |
| STORT | PROJ | WERKS | T499S | WERKS |
| STSPD | PROJ | STSPD | TJ20 | STSMA |
| STSPD | PROJ | MANDT | TJ20 | MANDT |
| STSPR | PROJ | MANDT | TJ20 | MANDT |
| STSPR | PROJ | STSPR | TJ20 | STSMA |
| TXJCD | PROJ | MANDT | TTXJ | MANDT |
| TXJCD | T005 | KALSM | TTXJ | KALSM |
| TXJCD | PROJ | TXJCD | TTXJ | TXJCD |
| TXTSP | PROJ | TXTSP | T002 | SPRAS |
| VBUKR | PROJ | MANDT | T001 | MANDT |
| VBUKR | PROJ | VBUKR | T001 | BUKRS |
| VERNR | PROJ | MANDT | TCJ04 | MANDT |
| VERNR | PROJ | VERNR | TCJ04 | VERNR |
| VGSBR | PROJ | MANDT | TGSB | MANDT |
| VGSBR | PROJ | VGSBR | TGSB | GSBER |
| VKOKR | PROJ | MANDT | TKA01 | MANDT |
| VKOKR | PROJ | VKOKR | TKA01 | KOKRS |
| VKORG | SYST | MANDT | TVKO | MANDT |
| VKORG | PROJ | VKORG | TVKO | VKORG |
| VNAME | PROJ | VNAME | T8JV | VNAME |
| VNAME | PROJ | MANDT | T8JV | MANDT |
| VNAME | PROJ | VBUKR | T8JV | BUKRS |
| VPROF | PROJ | MANDT | TCN41 | MANDT |
| VPROF | PROJ | PLNAW | TCN41 | PLNAW |
| VPROF | PROJ | VPROF | TCN41 | PROFIDNETZ |
| VTWEG | SYST | MANDT | TVKOV | MANDT |
| VTWEG | PROJ | VKORG | TVKOV | VKORG |
| VTWEG | PROJ | VTWEG | TVKOV | VTWEG |
| WERKS | PROJ | MANDT | T001W | MANDT |
| WERKS | PROJ | WERKS | T001W | WERKS |
| ZSCHM | PROJ | ZSCHM | TPI01 | ZSCHM |
| ZSCHM | PROJ | MANDT | TPI01 | MANDT |
| ZTEHT | PROJ | MANDT | T006 | MANDT |
| ZTEHT | PROJ | ZTEHT | T006 | MSEHI |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/proj.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
