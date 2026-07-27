---
table_name: PLKO
module: PP
short_description: "Task list - header"
source_url: https://leanx.eu/en/sap/table/plko.html
scraped_date: 2026-07-27
field_count: 78
key_field_count: 5
fk_relationship_count: 47
---

# PLKO — Task list - header

## Overview
PLKO (Task list - header) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link PLKO to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| PLNTY | Y | PLNTY | TCA01 | CHAR | 1 | 0 | Task List Type |
| PLNNR | Y | PLNNR |  | CHAR | 8 | 0 | Key for Task List Group |
| PLNAL | Y | PLNAL |  | CHAR | 2 | 0 | Group Counter |
| ZAEHL | Y | CIM_COUNT |  | NUMC | 8 | 0 | Internal counter |
| DATUV |  | DATUV |  | DATS | 8 | 0 | Valid-From Date |
| TECHV |  | TECHV |  | CHAR | 12 | 0 | Technical status from |
| AENNR |  | AENNR | AENR | CHAR | 12 | 0 | Change Number |
| LOEKZ |  | LKENZ |  | CHAR | 1 | 0 | Deletion Indicator |
| PARKZ |  | PARKZ |  | CHAR | 1 | 0 | Indicator: inactive changes |
| ANDAT |  | ANDAT |  | DATS | 8 | 0 | Date record created on |
| ANNAM |  | ANNAM |  | CHAR | 12 | 0 | User who created record |
| AEDAT |  | AEDAT |  | DATS | 8 | 0 | Changed On |
| AENAM |  | AENAM |  | CHAR | 12 | 0 | Name of Person Who Changed Object |
| VERWE |  | PLN_VERWE | T411 | CHAR | 3 | 0 | Task list usage |
| WERKS |  | WERKS_D | T001W | CHAR | 4 | 0 | Plant |
| STATU |  | PLNST | T412 | CHAR | 3 | 0 | Status |
| PLNME |  | PLNME | T006 | UNIT | 3 | 0 | Task list unit of measure |
| LOSVN |  | LOSGRVON |  | QUAN | 13 | 3 | From Lot Size |
| LOSBS |  | LOSGRBIS |  | QUAN | 13 | 3 | To lot size |
| VAGRP |  | VAGRP | T024A | CHAR | 3 | 0 | Responsible planner group/department |
| AESZN |  | AESZN |  | CHAR | 6 | 0 | Document change number (without document management system) |
| KTEXT |  | PLANTEXT |  | CHAR | 40 | 0 | Task list description |
| TXTSP |  | SPRAS | T002 | LANG | 1 | 0 | Language Key |
| ABDAT |  | ABRUFDAT |  | DATS | 8 | 0 | Date of the last call |
| ABANZ |  | ABRUFANZ |  | DEC | 4 | 0 | Number of calls |
| PROFIDNETZ |  | PROFID_STD | TCA41 | CHAR | 7 | 0 | Profile |
| KOKRS |  | KOKRS | TKA01 | CHAR | 4 | 0 | Controlling Area |
| QVEWERKS |  | QVEWERKS | T001W | CHAR | 4 | 0 | Plant of Selected Set for Automatic Usage Decision |
| QVEMENGE |  | QVEMENGE |  | CHAR | 8 | 0 | Selected Set for Usage Decision |
| QVEVERSION |  | QVEVERSION |  | CHAR | 6 | 0 | Code Version Used for an Automatic Usage Decision |
| QVEDATUM |  | QVEDATUM |  | DATS | 8 | 0 | Date of Code Used for Usage Decision |
| QVEGRUPPE |  | QVEGRUPPE |  | CHAR | 8 | 0 | Code Group for Automatic Usage Decision |
| QVECODE |  | QVECODE |  | CHAR | 4 | 0 | Code for Automatic Usage Decision |
| QDYNREGEL |  | QDYNREGEL | QDDR | CHAR | 3 | 0 | Dynamic Modification Rule |
| QDYNHEAD |  | QDYNHEAD | TQ39A | CHAR | 1 | 0 | Level at Which Dynamic Modification Parameters Are Defined |
| QPRZIEHVER |  | QPRZIEHVER | QPRVK | CHAR | 8 | 0 | Sample-Drawing Procedure |
| QVERSNPRZV |  | QVERSNPRZV |  | CHAR | 6 | 0 | Version No. of the Sample-Drawing Procedure |
| QKZRASTER |  | QKZRASTER |  | CHAR | 1 | 0 | Inspection Point |
| QDYNSTRING |  | QDYNSTRING |  | CHAR | 10 | 0 | String for Dynamic Modification Criteria (Database Relevant) |
| STRAT |  | STRAT | T351 | CHAR | 6 | 0 | Maintenance strategy |
| PPOOL |  | PPOOL |  | CHAR | 6 | 0 | Maintenance package pool |
| ISTRU |  | ISTRU | MARA | CHAR | 18 | 0 | Assembly |
| IWERK |  | IWERK |  | CHAR | 4 | 0 | Maintenance Planning Plant |
| ANLZU |  | ANLZU | T357M | CHAR | 1 | 0 | Syst.Condition |
| ARBID |  | IGEWERK |  | NUMC | 8 | 0 | Work center group with planning function |
| EXTNUM |  | QEXTNUM | TQ12 | CHAR | 1 | 0 | External Numbering of Units to be Inspected |
| DELKZ |  | CP_DELKZ |  | CHAR | 1 | 0 | Indicator: Delete completely in reorganization run |
| ARBTY |  | CR_OBJTY |  | CHAR | 2 | 0 | Object types of the CIM resource |
| STUPR |  | STUPR |  | CHAR | 8 | 0 | Setup recipe |
| CLNDR |  | CLNDR |  | CHAR | 8 | 0 | Clean-out recipe |
| PRTYP |  | C2_PRTYP |  | NUMC | 1 | 0 | Process type |
| REODAT |  | REODAT |  | DATS | 8 | 0 | Archive date |
| NETID |  | CR_OBJID | CRID | NUMC | 8 | 0 | Object ID of the resource |
| FLG_CHK |  | FLG_CHKED |  | CHAR | 1 | 0 | Ind: Task list was submitted for consistency check |
| PSPNR |  | PS_SPS_ELE | PRPSS | NUMC | 8 | 0 | Standard WBS element |
| TTRAS |  | CP_TTRAS |  | NUMC | 6 | 0 | Task lists: Internal representation of the period pattern |
| KZKFG |  | CP_KZKFG |  | CHAR | 1 | 0 | Ind: Configurable object |
| PLNNR_ALT |  | CP_PLNNR_A |  | CHAR | 20 | 0 | Old number |
| FLG_CAPO |  | FLG_CAPO |  | CHAR | 1 | 0 | Recalculate standard values at order creation using CAPP |
| STLTY |  | STLTY |  | CHAR | 1 | 0 | BOM category |
| STLNR |  | STNUM |  | CHAR | 8 | 0 | Bill of material |
| STLAL |  | STLAL |  | CHAR | 2 | 0 | Alternative BOM |
| SLWBEZ |  | QSLWBEZ | TQ79 | CHAR | 3 | 0 | Identification for the Inspection Point Field Combination |
| PPKZTLZU |  | QPPKZTLZU |  | CHAR | 1 | 0 | Partial Lot Assignment in an Inspection During Production |
| CHRULE |  | R_CHRULE |  | CHAR | 1 | 0 | Change rule |
| CCOAA |  | CCOAA | TCC13 | NUMC | 3 | 0 | Change Type for Object |
| ST_ARBID |  | OBJEKTID |  | NUMC | 8 | 0 | Object ID |
| MEINH |  | VORME |  | UNIT | 3 | 0 | Unit of Measure for Activity/Operation |
| UMREZ |  | CP_UMREZ |  | DEC | 5 | 0 | Numerator for converting task list and oper. un. of measure |
| UMREN |  | CP_UMREN |  | DEC | 5 | 0 | Denominator for converting rtg and op units of measure |
| BMSCH |  | BMSCH |  | QUAN | 13 | 3 | Base Quantity |
| ADPSP |  | ADDCOMPARE_CORE |  | CHAR | 40 | 0 | Reference Element PM/PS |
| MS_FLAG |  | Q_MS_FLG |  | CHAR | 1 | 0 | Indicator: Multiple Specifications |
| TSTMP_BW |  | TSTMP_BW_EXT |  | DEC | 16 | 0 | Time Stamp for BI Delta Extraction |
| MES_ROUTINGID |  | CO_MES_INT_ROUTINGID |  | CHAR | 64 | 0 | Key of a Routing from an ME System |
| XHIERTL |  | XHIERTL |  | CHAR | 1 | 0 | Sign: Task List Contains Hierarchical Operations |
| TL_EXTID |  | TL_EXTID |  | CHAR | 40 | 0 | A&D: External ID of Task List |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| AENNR | PLKO | MANDT | AENR | MANDT |
| AENNR | PLKO | AENNR | AENR | AENNR |
| ANLZU | PLKO | MANDT | T357M | MANDT |
| ANLZU | PLKO | ANLZU | T357M | ANLZU |
| CCOAA | PLKO | MANDT | TCC13 | MANDT |
| CCOAA | PLKO | CCOAA | TCC13 | CCOAA |
| EXTNUM | PLKO | EXTNUM | TQ12 | EXTNUM |
| EXTNUM | PLKO | MANDT | TQ12 | MANDT |
| ISTRU | PLKO | ISTRU | MARA | MATNR |
| ISTRU | PLKO | MANDT | MARA | MANDT |
| KOKRS | PLKO | MANDT | TKA01 | MANDT |
| KOKRS | PLKO | KOKRS | TKA01 | KOKRS |
| MANDT | PLKO | MANDT | T000 | MANDT |
| NETID | PLKO | MANDT | CRID | MANDT |
| NETID | PLKO | ARBTY | CRID | OBJTY |
| NETID | PLKO | NETID | CRID | OBJID |
| PLNME | PLKO | MANDT | T006 | MANDT |
| PLNME | PLKO | PLNME | T006 | MSEHI |
| PLNTY | PLKO | MANDT | TCA01 | MANDT |
| PLNTY | PLKO | PLNTY | TCA01 | PLNTY |
| PROFIDNETZ | PLKO | MANDT | TCA41 | MANDT |
| PROFIDNETZ | TCA01 | PLNAW | TCA41 | PLNAW |
| PROFIDNETZ | PLKO | PROFIDNETZ | TCA41 | PROFIDNETZ |
| PSPNR | PLKO | MANDT | PRPSS | MANDT |
| PSPNR | PLKO | PSPNR | PRPSS | PSPNR |
| QDYNHEAD | PLKO | QDYNHEAD | TQ39A | DYNLEVEL |
| QDYNREGEL | PLKO | MANDT | QDDR | MANDT |
| QDYNREGEL | PLKO | QDYNREGEL | QDDR | DYNREGEL |
| QPRZIEHVER | PLKO | MANDT | QPRVK | MANDT |
| QPRZIEHVER | PLKO | QPRZIEHVER | QPRVK | PRZIEHVERF |
| QPRZIEHVER | '000001' |  | QPRVK | VERSION |
| QVEWERKS | PLKO | QVEWERKS | T001W | WERKS |
| QVEWERKS | PLKO | MANDT | T001W | MANDT |
| SLWBEZ | PLKO | MANDT | TQ79 | MANDT |
| SLWBEZ | PLKO | SLWBEZ | TQ79 | SLWBEZ |
| STATU | PLKO | STATU | T412 | PLNST |
| STATU | PLKO | MANDT | T412 | MANDT |
| STRAT | PLKO | MANDT | T351 | MANDT |
| STRAT | PLKO | STRAT | T351 | STRAT |
| TXTSP | PLKO | TXTSP | T002 | SPRAS |
| VAGRP | PLKO | MANDT | T024A | MANDT |
| VAGRP | PLKO | WERKS | T024A | WERKS |
| VAGRP | PLKO | VAGRP | T024A | FEVOR |
| VERWE | PLKO | MANDT | T411 | MANDT |
| VERWE | PLKO | VERWE | T411 | VERWE |
| WERKS | PLKO | MANDT | T001W | MANDT |
| WERKS | PLKO | WERKS | T001W | WERKS |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/plko.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
