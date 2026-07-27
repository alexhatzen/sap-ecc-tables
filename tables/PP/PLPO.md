---
table_name: PLPO
module: PP
short_description: "Task list - operation/activity"
source_url: https://leanx.eu/en/sap/table/plpo.html
scraped_date: 2026-07-27
field_count: 225
key_field_count: 5
fk_relationship_count: 190
---

# PLPO — Task list - operation/activity

## Overview
PLPO (Task list - operation/activity) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link PLPO to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| PLNTY | Y | PLNTY | TCA01 | CHAR | 1 | 0 | Task List Type |
| PLNNR | Y | PLNNR |  | CHAR | 8 | 0 | Key for Task List Group |
| PLNKN | Y | PLNKN |  | NUMC | 8 | 0 | Number of the task list node |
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
| SUMNR |  | SUMKNTNR |  | NUMC | 8 | 0 | Node number of the superior operation |
| VORNR |  | VORNR |  | CHAR | 4 | 0 | Operation/Activity Number |
| STEUS |  | STEUS | T430 | CHAR | 4 | 0 | Control key |
| ARBID |  | OBJEKTID |  | NUMC | 8 | 0 | Object ID |
| OBJTY |  | CR_OBJTY |  | CHAR | 2 | 0 | Object types of the CIM resource |
| WERKS |  | WERKS_D | T001W | CHAR | 4 | 0 | Plant |
| KTSCH |  | KTSCH | T435 | CHAR | 7 | 0 | Standard text key |
| LTXA1 |  | LTXA1 |  | CHAR | 40 | 0 | Operation short text |
| LTXA2 |  | LTXA2 |  | CHAR | 40 | 0 | Second line of the description |
| TXTSP |  | SPRAS | T002 | LANG | 1 | 0 | Language Key |
| VPLTY |  | VPLNTY |  | CHAR | 1 | 0 | Type of the referenced task list |
| VPLNR |  | VPLNNR |  | CHAR | 8 | 0 | Group of the referenced task list |
| VPLAL |  | VPLNAL |  | CHAR | 2 | 0 | Group counter of the referenced task list |
| VPLFL |  | VPLBFL |  | CHAR | 6 | 0 | Referenced sequence in routing |
| VINTV |  | VINTV |  | DEC | 3 | 0 | Increment between referenced operations |
| MEINH |  | VORME | T006 | UNIT | 3 | 0 | Unit of Measure for Activity/Operation |
| UMREN |  | CP_UMREN |  | DEC | 5 | 0 | Denominator for converting rtg and op units of measure |
| UMREZ |  | CP_UMREZ |  | DEC | 5 | 0 | Numerator for converting task list and oper. un. of measure |
| BMSCH |  | BMSCH |  | QUAN | 13 | 3 | Base Quantity |
| ZMERH |  | DZMERH |  | QUAN | 9 | 3 | Break |
| ZEIER |  | DZEIER | T006 | UNIT | 3 | 0 | Unit for the break time |
| LAR01 |  | LSTAR | CSLA | CHAR | 6 | 0 | Activity Type |
| VGE01 |  | VGWRTEH | T006 | UNIT | 3 | 0 | Unit of measure for the standard value |
| VGW01 |  | VGWRT |  | QUAN | 9 | 3 | Standard Value |
| LAR02 |  | LSTAR | CSLA | CHAR | 6 | 0 | Activity Type |
| VGE02 |  | VGWRTEH | T006 | UNIT | 3 | 0 | Unit of measure for the standard value |
| VGW02 |  | VGWRT |  | QUAN | 9 | 3 | Standard Value |
| LAR03 |  | LSTAR | CSLA | CHAR | 6 | 0 | Activity Type |
| VGE03 |  | VGWRTEH | T006 | UNIT | 3 | 0 | Unit of measure for the standard value |
| VGW03 |  | VGWRT |  | QUAN | 9 | 3 | Standard Value |
| LAR04 |  | LSTAR | CSLA | CHAR | 6 | 0 | Activity Type |
| VGE04 |  | VGWRTEH | T006 | UNIT | 3 | 0 | Unit of measure for the standard value |
| VGW04 |  | VGWRT |  | QUAN | 9 | 3 | Standard Value |
| LAR05 |  | LSTAR | CSLA | CHAR | 6 | 0 | Activity Type |
| VGE05 |  | VGWRTEH | T006 | UNIT | 3 | 0 | Unit of measure for the standard value |
| VGW05 |  | VGWRT |  | QUAN | 9 | 3 | Standard Value |
| LAR06 |  | LSTAR | CSLA | CHAR | 6 | 0 | Activity Type |
| VGE06 |  | VGWRTEH | T006 | UNIT | 3 | 0 | Unit of measure for the standard value |
| VGW06 |  | VGWRT |  | QUAN | 9 | 3 | Standard Value |
| ZERMA |  | DZERMA | T429 | CHAR | 5 | 0 | Type of standard value calculation |
| ZGDAT |  | DZGDAT |  | CHAR | 4 | 0 | Date when the standard value was calculated |
| ZCODE |  | DZCODE |  | CHAR | 6 | 0 | Reference number for standard value code |
| ZULNR |  | DZULNR |  | CHAR | 5 | 0 | Basis for standard value calculation |
| RSANZ |  | CR_RS_ANZ |  | NUMC | 3 | 0 | Number of confirmation slips |
| PDEST |  | CR_PDEST | TSP03 | CHAR | 4 | 0 | Printer for shop papers |
| LOANZ |  | LOHNANZ |  | DEC | 3 | 0 | Number of Time Tickets |
| LOART |  | LOHNART |  | CHAR | 4 | 0 | Wage Type |
| QUALF |  | QUALF | T423 | CHAR | 2 | 0 | Suitability |
| ANZMA |  | ANZMS |  | DEC | 5 | 2 | Number of employees |
| RFGRP |  | RUEFAGRP | T426 | CHAR | 10 | 0 | Setup group category |
| RFSCH |  | RUEFASCHLU | T425 | CHAR | 10 | 0 | Setup group key |
| RASCH |  | RUEARSCHLU | T428 | CHAR | 2 | 0 | Setup Type Key |
| AUFAK |  | AUSCHUFAK |  | DEC | 5 | 3 | Scrap factor |
| LOGRP |  | LOHNGRP | T421 | CHAR | 3 | 0 | Wage group |
| UEMUS |  | UEMUSKZ |  | CHAR | 1 | 0 | Required overlapping |
| UEKAN |  | UEKANKZ |  | CHAR | 1 | 0 | Optional overlapping |
| FLIES |  | FLIESSKZ |  | CHAR | 1 | 0 | Indicator: continuous flow production |
| ZEIMU |  | DZEIMU | T006 | UNIT | 3 | 0 | Unit for the minimum overlap time |
| ZMINU |  | DZMINU |  | QUAN | 9 | 3 | Minimum overlap time |
| MINWE |  | MINWEI |  | QUAN | 13 | 3 | Minimum Send-Ahead Quantity |
| SPMUS |  | SPLITTUNG |  | CHAR | 1 | 0 | Required splitting |
| SPLIM |  | SPLITTANZ |  | DEC | 3 | 0 | Maximum number of splits |
| ZEIMB |  | DZEIMB | T006 | UNIT | 3 | 0 | Unit for the minimum processing time |
| ZMINB |  | DZMINB |  | QUAN | 9 | 3 | Minimum processing time |
| ZEILM |  | DZEILM | T006 | UNIT | 3 | 0 | Unit for the maximum wait time |
| ZLMAX |  | DZLMAX |  | QUAN | 9 | 3 | Maximum wait time |
| ZEILP |  | DZEILP | T006 | UNIT | 3 | 0 | Unit for the required wait time |
| ZLPRO |  | DZLPRO |  | QUAN | 9 | 3 | Minimum wait time |
| ZEIWN |  | DZEIWN | T006 | UNIT | 3 | 0 | Unit for the standard queue time |
| ZWNOR |  | DZWNOR |  | QUAN | 9 | 3 | Standard queue time |
| ZEIWM |  | DZEIWM | T006 | UNIT | 3 | 0 | Unit for the minumum queue time |
| ZWMIN |  | DZWMIN |  | QUAN | 9 | 3 | Minimum queue time |
| ZEITN |  | DZEITN | T006 | UNIT | 3 | 0 | Unit for the standard move time |
| ZTNOR |  | DZTNOR |  | QUAN | 9 | 3 | Standard move time |
| ZEITM |  | DZEITM | T006 | UNIT | 3 | 0 | Unit for the minimum move time |
| ZTMIN |  | DZTMIN |  | QUAN | 9 | 3 | Minimum move time |
| ABLIPKZ |  | ABLIPKZ |  | CHAR | 1 | 0 | Indicator: simultaneous teardown and wait |
| RSTRA |  | RSTRA | T499Q | CHAR | 2 | 0 | Reduction strategy per operation/activity |
| BZOFFB |  | CP_OBZOFFB | TCA54 | CHAR | 2 | 0 | Reference date for start of sub-operation |
| OFFSTB |  | CP_OOFFSTB |  | QUAN | 5 | 0 | Offset to sub-operation start |
| EHOFFB |  | CP_OEHOFFB | T006 | UNIT | 3 | 0 | Unit for offset to start |
| BZOFFE |  | CP_OBZOFFE | TCA54 | CHAR | 2 | 0 | Reference date for finish of sub-operation |
| OFFSTE |  | CP_OOFFSTE |  | QUAN | 5 | 0 | Offset to sub-operation finish |
| EHOFFE |  | CP_OEHOFFE | T006 | UNIT | 3 | 0 | Unit for offset to finish |
| SORTL |  | SORTI |  | CHAR | 10 | 0 | Sort Term for Non-Stock Info Records |
| LIFNR |  | LIFNR | LFA1 | CHAR | 10 | 0 | Account Number of Vendor or Creditor |
| PLIFZ |  | PLIFZ |  | DEC | 3 | 0 | Planned Delivery Time in Days |
| PREIS |  | IPREI |  | CURR | 11 | 2 | Net Price in Purchasing Info Record |
| PEINH |  | EPEIN |  | DEC | 5 | 0 | Price Unit |
| SAKTO |  | KSTAR | CSKA | CHAR | 10 | 0 | Cost Element |
| WAERS |  | WAERS | TCURC | CUKY | 5 | 0 | Currency Key |
| INFNR |  | INFNR | EINA | CHAR | 10 | 0 | Number of Purchasing Info Record |
| ESOKZ |  | ESOKZ |  | CHAR | 1 | 0 | Purchasing info record category |
| EKORG |  | EKORG | T024E | CHAR | 4 | 0 | Purchasing Organization |
| EKGRP |  | VG_EKGRP | T024 | CHAR | 3 | 0 | Purchasing group for external processing |
| KZLGF |  | KZLGF |  | CHAR | 1 | 0 | Indicator: fixed lot external processing |
| MATKL |  | MATKL | T023 | CHAR | 9 | 0 | Material Group |
| DAUNO |  | DAUNOR |  | QUAN | 5 | 1 | Normal duration of the activity |
| DAUNE |  | DAUNORE | T006 | UNIT | 3 | 0 | Normal duration/unit |
| DAUMI |  | DAUMIN |  | QUAN | 5 | 1 | Minimum activity duration |
| DAUME |  | DAUMINE | T006 | UNIT | 3 | 0 | Unit for the minimum duration |
| DDEHN |  | DAUDEHN |  | CHAR | 1 | 0 | Indicator: flexible duration |
| EINSA |  | EINSCHRA |  | CHAR | 1 | 0 | Constraint on the basic start date for the activity |
| EINSE |  | EINSCHRE |  | CHAR | 1 | 0 | Constraint on the finish date of the activity |
| ARBEI |  | ARBEIT |  | QUAN | 7 | 1 | Work involved in the activity |
| ARBEH |  | ARBEITE | T006 | UNIT | 3 | 0 | Unit for work |
| ANZZL |  | ANZKAP |  | INT1 | 3 | 0 | Number of capacities required |
| PRZNT |  | APROZENT |  | INT1 | 3 | 0 | Work percentage |
| VERTL |  | VERTEILUNG | T498 | CHAR | 2 | 0 | Distribution function for capacity requirements |
| MLSTN |  | MILESTONE | T433 | CHAR | 5 | 0 | Usage |
| PPRIO |  | PRIORITAET |  | CHAR | 2 | 0 | Priority |
| BUKRS |  | BUKRS | T001 | CHAR | 4 | 0 | Company Code |
| SLWID |  | SLWID | TCN00 | CHAR | 7 | 0 | Key word ID for user-defined fields |
| USR00 |  | USRCHAR20 |  | CHAR | 20 | 0 | User field with 20 characters |
| USR01 |  | USRCHAR20 |  | CHAR | 20 | 0 | User field with 20 characters |
| USR02 |  | USRCHAR10 |  | CHAR | 10 | 0 | User field with 10 characters |
| USR03 |  | USRCHAR10 |  | CHAR | 10 | 0 | User field with 10 characters |
| USR04 |  | USRQUAN13 |  | QUAN | 13 | 3 | User field for quantity (length 10.3) |
| USE04 |  | USRUNIT | T006 | UNIT | 3 | 0 | User field: Unit for quantity fields |
| USR05 |  | USRQUAN13 |  | QUAN | 13 | 3 | User field for quantity (length 10.3) |
| USE05 |  | USRUNIT | T006 | UNIT | 3 | 0 | User field: Unit for quantity fields |
| USR06 |  | USRCURR13 |  | CURR | 13 | 3 | User-defined field for values (length 10,3) |
| USE06 |  | USRCUKY | TCURC | CUKY | 5 | 0 | User field: Unit for value fields |
| USR07 |  | USRCURR13 |  | CURR | 13 | 3 | User-defined field for values (length 10,3) |
| USE07 |  | USRCUKY | TCURC | CUKY | 5 | 0 | User field: Unit for value fields |
| USR08 |  | USRDATE |  | DATS | 8 | 0 | User field for date |
| USR09 |  | USRDATE |  | DATS | 8 | 0 | User field for date |
| USR10 |  | USRFLAG |  | CHAR | 1 | 0 | User-defined field: Indicator for reports |
| USR11 |  | USRFLAG |  | CHAR | 1 | 0 | User-defined field: Indicator for reports |
| ANFKO |  | ANFKO | CSKS | CHAR | 10 | 0 | Requesting cost center |
| ANFKOKRS |  | ANFKOKRS | TKA01 | CHAR | 4 | 0 | Controlling area of the requesting cost center |
| KAPAR |  | KAPART | TC26 | CHAR | 3 | 0 | Capacity category |
| INDET |  | INDET |  | CHAR | 1 | 0 | Key for calculation |
| LARNT |  | LSTAR | CSLA | CHAR | 6 | 0 | Activity Type |
| PRKST |  | PRKST |  | CURR | 11 | 2 | Costs in the activity |
| QRASTERMNG |  | QRASTERMNG |  | DEC | 5 | 2 | Quantity for Grid Point Definition |
| QRASTEREH |  | QRASTEREH | T006 | UNIT | 3 | 0 | Grid Unit of Measure |
| ANLZU |  | ANLZU | T357M | CHAR | 1 | 0 | Syst.Condition |
| ISTRU |  | ISTRU | MARA | CHAR | 18 | 0 | Assembly |
| ISTTY |  | STLTY |  | CHAR | 1 | 0 | BOM category |
| ISTNR |  | STNUM |  | CHAR | 8 | 0 | Bill of material |
| ISTKN |  | STLKN |  | NUMC | 8 | 0 | BOM item node number |
| ISTPO |  | CIM_COUNT |  | NUMC | 8 | 0 | Internal counter |
| IUPOZ |  | UPOSZ |  | CHAR | 4 | 0 | Subitem Number |
| EBORT |  | EBORT |  | CHAR | 20 | 0 | Installation Point for Subitem |
| KALID |  | WFCID | TFACD | CHAR | 2 | 0 | Factory Calendar |
| FRSP |  | FRSP |  | CHAR | 1 | 0 | Earliest possible activity / Latest possible activity |
| VERTN |  | CR_VERTN | TC29 | CHAR | 8 | 0 | Distr.cap.reqmts (plant maint.,process order, network) |
| ZGR01 |  | IDZEITGRAD | TC31 | CHAR | 3 | 0 | Key for performance efficiency rate |
| ZGR02 |  | IDZEITGRAD | TC31 | CHAR | 3 | 0 | Key for performance efficiency rate |
| ZGR03 |  | IDZEITGRAD | TC31 | CHAR | 3 | 0 | Key for performance efficiency rate |
| ZGR04 |  | IDZEITGRAD | TC31 | CHAR | 3 | 0 | Key for performance efficiency rate |
| ZGR05 |  | IDZEITGRAD | TC31 | CHAR | 3 | 0 | Key for performance efficiency rate |
| ZGR06 |  | IDZEITGRAD | TC31 | CHAR | 3 | 0 | Key for performance efficiency rate |
| MDLID |  | MDLID |  | CHAR | 4 | 0 | Model ID for charge calculation |
| RUZUS |  | RUZUS | TCERS | CHAR | 4 | 0 | Key: rounding and additional values |
| BMEIH |  | BMEIH | T006 | UNIT | 3 | 0 | Operation order quantity unit |
| BMVRG |  | BMVRG |  | QUAN | 13 | 3 | Purchase order quantity operation |
| CKSELKZ |  | CK_SELKZ | TCK08 | CHAR | 1 | 0 | Indicator for Relevancy to Costing |
| KALKZ |  | CK_KALKZ |  | CHAR | 1 | 0 | Cost |
| NPRIO |  | NW_PRIO | TCN07 | CHAR | 1 | 0 | Priority |
| PVZKN |  | PLNKN |  | NUMC | 8 | 0 | Number of the task list node |
| PHFLG |  | PHFLG |  | CHAR | 1 | 0 | Indicator: Phase |
| PHSEQ |  | PHSEQ | TC52 | CHAR | 2 | 0 | Control Recipe Destination |
| KNOBJ |  | KNOBJ |  | NUMC | 18 | 0 | Number of Object with Assigned Dependencies |
| ERFSICHT |  | QERFSICHT |  | CHAR | 2 | 0 | Recording View |
| PSPNR |  | PS_SPS_ELE | PRPSS | NUMC | 8 | 0 | Standard WBS element |
| QLOTYPE |  | OTYPE | T778O | CHAR | 2 | 0 | Object Type |
| QLOBJEKTID |  | OBJEKTID |  | NUMC | 8 | 0 | Object ID |
| QLKAPAR |  | KAPART | TC26 | CHAR | 3 | 0 | Capacity category |
| QKZPRZEIT |  | QKZPRZEIT |  | CHAR | 1 | 0 | Interval = Time (Time-Related) |
| QKZZTMG1 |  | QKZZTMG1 |  | CHAR | 1 | 0 | Quantity Confirmation for Each Partial Lot |
| QKZPRMENG |  | QKZPRMENG |  | CHAR | 1 | 0 | Creation Cycle = Quantity (Quantity-Reference) |
| QKZPRFREI |  | QKZPRFREI |  | CHAR | 1 | 0 | Interval Without Reference to Time or Quantity |
| QRASTZEHT |  | QRASTZEHT |  | UNIT | 3 | 0 | Time Unit |
| QRASTZFAK |  | QRASTZFAK |  | DEC | 5 | 2 | Time Factor |
| QRASTMENG |  | QRASTMENG |  | QUAN | 13 | 3 | Quantity Between Two Inspections |
| QPPKTABS |  | QPPKTABS |  | CHAR | 1 | 0 | Flow Variants for Inspection Point Completion |
| KRIT1 |  | PLOBJ |  | CHAR | 18 | 0 | Planning object |
| CLASSID |  | CLINT |  | NUMC | 10 | 0 | Internal Class Number |
| PACKNO |  | PACKNO |  | NUMC | 10 | 0 | Package number |
| EBELN |  | EBELN |  | CHAR | 10 | 0 | Purchasing Document Number |
| EBELP |  | EBELP | EKPO | NUMC | 5 | 0 | Item Number of Purchasing Document |
| CAPOC |  | CAPOC |  | NUMC | 1 | 0 | Type of CAPP calculation at order creation |
| FLG_CAPTXT |  | FLG_CAPTXT |  | CHAR | 1 | 0 | Ind: CAPP text exists |
| CN_WEIGHT |  | EV_WEIGHTD |  | DEC | 8 | 0 | Aggregation weight for POC (PS progress) |
| QKZTLSBEST |  | QKZTLSBEST |  | CHAR | 1 | 0 | Operation with Stock-Related Partial Lot Assignment |
| AUFKT |  | AFAKT |  | DEC | 3 | 0 | Execution Factor |
| DAFKT |  | DFAKT |  | DEC | 5 | 2 | Average execution factor |
| RWFAK |  | RWFAK |  | DEC | 5 | 3 | Rework factor (is not used yet) |
| AAUFG |  | AAUFG |  | CHAR | 1 | 0 | Indicator: Work center operation set |
| VERDART |  | VERDART |  | CHAR | 1 | 0 | Grouping Category |
| UAVO_AUFL |  | UAVO_AUFL |  | CHAR | 1 | 0 | Suboper. do not apply to order |
| FRDLB |  | CO_FRDLB |  | CHAR | 1 | 0 | Indicator: Externally processed op. with subcontracting |
| QPART |  | QPART |  | CHAR | 8 | 0 | Inspection Type |
| PRZ01 |  | CO_PRZNR |  | CHAR | 12 | 0 | Business Process |
| TAKT |  | LD_TAKT |  | NUMC | 4 | 0 | takt within a line segment |
| OPRID |  | CP_OPRID |  | CHAR | 8 | 0 | External operation ID |
| NVADD |  | LD_NVADD |  | CHAR | 1 | 0 | Indicator for non-value-added operations |
| EVGEW |  | EV_WEIGHTD |  | DEC | 8 | 0 | Aggregation weight for POC (PS progress) |
| RFPNT |  | CN_RFPNT | TCNRFP | CHAR | 20 | 0 | Reference point for BOM transfer |
| FLG_TSK_GROUP |  | FLG_TSK_GROUP_TYPE |  | CHAR | 1 | 0 | Group operation |
| ADPSP |  | ADDCOMPARE_CORE |  | CHAR | 40 | 0 | Reference Element PM/PS |
| TPLNR |  | TPLNR |  | CHAR | 30 | 0 | Functional Location |
| EQUNR |  | EQUNR |  | CHAR | 18 | 0 | Equipment Number |
| MES_OPERID |  | CO_MES_INT_OPERID |  | CHAR | 48 | 0 | Key of an Operation from an ME System |
| MES_STEPID |  | CO_MES_INT_STEPID |  | CHAR | 6 | 0 | Key of a Step in a Routing (SAP ME) |
| SUBPLNAL |  | SUBPLNAL |  | CHAR | 2 | 0 | Subordinate Task List Group Counter |
| SUBPLNNR |  | SUBPLNNR |  | CHAR | 8 | 0 | Key for Subordinate Task List Group |
| SUBPLNTY |  | SUBPLNTY |  | CHAR | 1 | 0 | Task List Type: Subordinate Task List |
| XEXCLTL |  | XEXCLTL |  | CHAR | 1 | 0 | Sign: Exclude Subordinate Task List (and in All Tree) |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| AENNR | PLPO | MANDT | AENR | MANDT |
| AENNR | PLPO | AENNR | AENR | AENNR |
| ANFKO | PLPO | ANFKOKRS | CSKS | KOKRS |
| ANFKO | PLPO | ANFKO | CSKS | KOSTL |
| ANFKO | PLPO | AEDAT | CSKS | DATBI |
| ANFKO | PLPO | MANDT | CSKS | MANDT |
| ANFKOKRS | PLPO | MANDT | TKA01 | MANDT |
| ANFKOKRS | PLPO | ANFKOKRS | TKA01 | KOKRS |
| ANLZU | PLPO | MANDT | T357M | MANDT |
| ANLZU | PLPO | ANLZU | T357M | ANLZU |
| ARBEH | PLPO | MANDT | T006 | MANDT |
| ARBEH | PLPO | ARBEH | T006 | MSEHI |
| BMEIH | PLPO | MANDT | T006 | MANDT |
| BMEIH | PLPO | BMEIH | T006 | MSEHI |
| BUKRS | PLPO | MANDT | T001 | MANDT |
| BUKRS | PLPO | BUKRS | T001 | BUKRS |
| BZOFFB | PLPO | BZOFFB | TCA54 | BZOFF |
| BZOFFE | PLPO | BZOFFE | TCA54 | BZOFF |
| CKSELKZ | PLPO | MANDT | TCK08 | MANDT |
| CKSELKZ | PLPO | CKSELKZ | TCK08 | SELKZ |
| DAUME | PLPO | DAUME | T006 | MSEHI |
| DAUME | PLPO | MANDT | T006 | MANDT |
| DAUNE | PLPO | MANDT | T006 | MANDT |
| DAUNE | PLPO | DAUNE | T006 | MSEHI |
| EBELP | PLPO | MANDT | EKPO | MANDT |
| EBELP | PLPO | EBELN | EKPO | EBELN |
| EBELP | PLPO | EBELP | EKPO | EBELP |
| EHOFFB | PLPO | MANDT | T006 | MANDT |
| EHOFFB | PLPO | EHOFFB | T006 | MSEHI |
| EHOFFE | PLPO | MANDT | T006 | MANDT |
| EHOFFE | PLPO | EHOFFE | T006 | MSEHI |
| EKGRP | PLPO | EKGRP | T024 | EKGRP |
| EKGRP | PLPO | MANDT | T024 | MANDT |
| EKORG | PLPO | MANDT | T024E | MANDT |
| EKORG | PLPO | EKORG | T024E | EKORG |
| INFNR | PLPO | INFNR | EINA | INFNR |
| INFNR | PLPO | MANDT | EINA | MANDT |
| ISTRU | PLPO | MANDT | MARA | MANDT |
| ISTRU | PLPO | ISTRU | MARA | MATNR |
| KALID | PLPO | KALID | TFACD | IDENT |
| KAPAR | PLPO | MANDT | TC26 | MANDT |
| KAPAR | PLPO | KAPAR | TC26 | KAPAR |
| KTSCH | PLPO | MANDT | T435 | MANDT |
| KTSCH | PLPO | KTSCH | T435 | VLSCH |
| LAR01 | PLPO | LAR01 | CSLA | LSTAR |
| LAR01 | PLPO | AEDAT | CSLA | DATBI |
| LAR01 | PLPO | MANDT | CSLA | MANDT |
| LAR01 | PLPO | ANFKOKRS | CSLA | KOKRS |
| LAR02 | PLPO | AEDAT | CSLA | DATBI |
| LAR02 | PLPO | MANDT | CSLA | MANDT |
| LAR02 | PLPO | ANFKOKRS | CSLA | KOKRS |
| LAR02 | PLPO | LAR02 | CSLA | LSTAR |
| LAR03 | PLPO | MANDT | CSLA | MANDT |
| LAR03 | PLPO | ANFKOKRS | CSLA | KOKRS |
| LAR03 | PLPO | LAR03 | CSLA | LSTAR |
| LAR03 | PLPO | AEDAT | CSLA | DATBI |
| LAR04 | PLPO | ANFKOKRS | CSLA | KOKRS |
| LAR04 | PLPO | LAR04 | CSLA | LSTAR |
| LAR04 | PLPO | AEDAT | CSLA | DATBI |
| LAR04 | PLPO | MANDT | CSLA | MANDT |
| LAR05 | PLPO | LAR05 | CSLA | LSTAR |
| LAR05 | PLPO | AEDAT | CSLA | DATBI |
| LAR05 | PLPO | MANDT | CSLA | MANDT |
| LAR05 | PLPO | ANFKOKRS | CSLA | KOKRS |
| LAR06 | PLPO | AEDAT | CSLA | DATBI |
| LAR06 | PLPO | MANDT | CSLA | MANDT |
| LAR06 | PLPO | ANFKOKRS | CSLA | KOKRS |
| LAR06 | PLPO | LAR06 | CSLA | LSTAR |
| LARNT | PLPO | MANDT | CSLA | MANDT |
| LARNT | PLPO | ANFKOKRS | CSLA | KOKRS |
| LARNT | PLPO | LARNT | CSLA | LSTAR |
| LARNT | PLPO | AEDAT | CSLA | DATBI |
| LIFNR | PLPO | LIFNR | LFA1 | LIFNR |
| LIFNR | PLPO | MANDT | LFA1 | MANDT |
| LOGRP | PLPO | MANDT | T421 | MANDT |
| LOGRP | PLPO | WERKS | T421 | WERKS |
| LOGRP | PLPO | LOGRP | T421 | LOGRP |
| MANDT | PLPO | MANDT | T000 | MANDT |
| MATKL | PLPO | MANDT | T023 | MANDT |
| MATKL | PLPO | MATKL | T023 | MATKL |
| MEINH | PLPO | MANDT | T006 | MANDT |
| MEINH | PLPO | MEINH | T006 | MSEHI |
| MLSTN | PLPO | MANDT | T433 | MANDT |
| MLSTN | PLPO | MLSTN | T433 | MLSTN |
| NPRIO | PLPO | MANDT | TCN07 | MANDT |
| NPRIO | PLPO | NPRIO | TCN07 | NPRIO |
| PDEST | PLPO | PDEST | TSP03 | PADEST |
| PHSEQ | PLPO | MANDT | TC52 | MANDT |
| PHSEQ | PLPO | WERKS | TC52 | WERKS |
| PHSEQ | PLPO | PHSEQ | TC52 | PHSEQ |
| PLNTY | PLPO | MANDT | TCA01 | MANDT |
| PLNTY | PLPO | PLNTY | TCA01 | PLNTY |
| PSPNR | PLPO | MANDT | PRPSS | MANDT |
| PSPNR | PLPO | PSPNR | PRPSS | PSPNR |
| QLKAPAR | PLPO | MANDT | TC26 | MANDT |
| QLKAPAR | PLPO | QLKAPAR | TC26 | KAPAR |
| QLOTYPE | PLPO | QLOTYPE | T778O | OTYPE |
| QLOTYPE | PLPO | MANDT | T778O | MANDT |
| QRASTEREH | PLPO | MANDT | T006 | MANDT |
| QRASTEREH | PLPO | QRASTEREH | T006 | MSEHI |
| QUALF | PLPO | MANDT | T423 | MANDT |
| QUALF | PLPO | WERKS | T423 | WERKS |
| QUALF | PLPO | QUALF | T423 | QUALF |
| RASCH | PLPO | MANDT | T428 | MANDT |
| RASCH | PLPO | WERKS | T428 | WERKS |
| RASCH | PLPO | RASCH | T428 | RASCH |
| RFGRP | PLPO | WERKS | T426 | WERKS |
| RFGRP | PLPO | RFGRP | T426 | RFGRP |
| RFGRP | PLPO | MANDT | T426 | MANDT |
| RFPNT | PLPO | MANDT | TCNRFP | MANDT |
| RFPNT | PLPO | RFPNT | TCNRFP | RFPNT |
| RFSCH | PLPO | MANDT | T425 | MANDT |
| RFSCH | PLPO | WERKS | T425 | WERKS |
| RFSCH | PLPO | RFGRP | T425 | RFGRP |
| RFSCH | PLPO | RFSCH | T425 | RFSCH |
| RSTRA | PLPO | MANDT | T499Q | MANDT |
| RSTRA | PLPO | WERKS | T499Q | WERKS |
| RSTRA | PLPO | RSTRA | T499Q | RSTRA |
| RUZUS | PLPO | RUZUS | TCERS | RUZUS |
| RUZUS | PLPO | MANDT | TCERS | MANDT |
| SAKTO | PLPO | MANDT | CSKA | MANDT |
| SAKTO | CSKA | KTOPL | CSKA | KTOPL |
| SAKTO | PLPO | SAKTO | CSKA | KSTAR |
| SLWID | PLPO | MANDT | TCN00 | MANDT |
| SLWID | PLPO | SLWID | TCN00 | SLWID |
| STEUS | PLPO | MANDT | T430 | MANDT |
| STEUS | T430D | PLNAW | T430 | PLNAW |
| STEUS | PLPO | STEUS | T430 | STEUS |
| TXTSP | PLPO | TXTSP | T002 | SPRAS |
| USE04 | PLPO | MANDT | T006 | MANDT |
| USE04 | PLPO | USE04 | T006 | MSEHI |
| USE05 | PLPO | MANDT | T006 | MANDT |
| USE05 | PLPO | USE05 | T006 | MSEHI |
| USE06 | PLPO | MANDT | TCURC | MANDT |
| USE06 | PLPO | USE06 | TCURC | WAERS |
| USE07 | PLPO | MANDT | TCURC | MANDT |
| USE07 | PLPO | USE07 | TCURC | WAERS |
| VERTL | PLPO | VERTL | T498 | VERTL |
| VERTL | PLPO | MANDT | T498 | MANDT |
| VERTN | PLPO | VERTN | TC29 | VERTL |
| VERTN | PLPO | MANDT | TC29 | MANDT |
| VGE01 | PLPO | VGE01 | T006 | MSEHI |
| VGE01 | PLPO | MANDT | T006 | MANDT |
| VGE02 | PLPO | MANDT | T006 | MANDT |
| VGE02 | PLPO | VGE02 | T006 | MSEHI |
| VGE03 | PLPO | MANDT | T006 | MANDT |
| VGE03 | PLPO | VGE03 | T006 | MSEHI |
| VGE04 | PLPO | MANDT | T006 | MANDT |
| VGE04 | PLPO | VGE04 | T006 | MSEHI |
| VGE05 | PLPO | MANDT | T006 | MANDT |
| VGE05 | PLPO | VGE05 | T006 | MSEHI |
| VGE06 | PLPO | MANDT | T006 | MANDT |
| VGE06 | PLPO | VGE06 | T006 | MSEHI |
| WAERS | PLPO | MANDT | TCURC | MANDT |
| WAERS | PLPO | WAERS | TCURC | WAERS |
| WERKS | PLPO | MANDT | T001W | MANDT |
| WERKS | PLPO | WERKS | T001W | WERKS |
| ZEIER | PLPO | MANDT | T006 | MANDT |
| ZEIER | PLPO | ZEIER | T006 | MSEHI |
| ZEILM | PLPO | MANDT | T006 | MANDT |
| ZEILM | PLPO | ZEILM | T006 | MSEHI |
| ZEILP | PLPO | ZEILP | T006 | MSEHI |
| ZEILP | PLPO | MANDT | T006 | MANDT |
| ZEIMB | PLPO | MANDT | T006 | MANDT |
| ZEIMB | PLPO | ZEIMB | T006 | MSEHI |
| ZEIMU | PLPO | MANDT | T006 | MANDT |
| ZEIMU | PLPO | ZEIMU | T006 | MSEHI |
| ZEITM | PLPO | MANDT | T006 | MANDT |
| ZEITM | PLPO | ZEITM | T006 | MSEHI |
| ZEITN | PLPO | MANDT | T006 | MANDT |
| ZEITN | PLPO | ZEITN | T006 | MSEHI |
| ZEIWM | PLPO | MANDT | T006 | MANDT |
| ZEIWM | PLPO | ZEIWM | T006 | MSEHI |
| ZEIWN | PLPO | MANDT | T006 | MANDT |
| ZEIWN | PLPO | ZEIWN | T006 | MSEHI |
| ZERMA | PLPO | MANDT | T429 | MANDT |
| ZERMA | PLPO | WERKS | T429 | WERKS |
| ZERMA | PLPO | ZERMA | T429 | ZERMA |
| ZGR01 | PLPO | MANDT | TC31 | MANDT |
| ZGR01 | PLPO | ZGR01 | TC31 | ID |
| ZGR02 | PLPO | MANDT | TC31 | MANDT |
| ZGR02 | PLPO | ZGR02 | TC31 | ID |
| ZGR03 | PLPO | MANDT | TC31 | MANDT |
| ZGR03 | PLPO | ZGR03 | TC31 | ID |
| ZGR04 | PLPO | MANDT | TC31 | MANDT |
| ZGR04 | PLPO | ZGR04 | TC31 | ID |
| ZGR05 | PLPO | ZGR05 | TC31 | ID |
| ZGR05 | PLPO | MANDT | TC31 | MANDT |
| ZGR06 | PLPO | MANDT | TC31 | MANDT |
| ZGR06 | PLPO | ZGR06 | TC31 | ID |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/plpo.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
