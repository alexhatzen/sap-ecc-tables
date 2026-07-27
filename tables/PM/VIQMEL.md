---
table_name: VIQMEL
module: PM
short_description: "Generated Table for View"
source_url: https://leanx.eu/en/sap/table/viqmel.html
scraped_date: 2026-07-27
field_count: 235
key_field_count: 2
fk_relationship_count: 226
---

# VIQMEL — Generated Table for View

## Overview
VIQMEL (Generated Table for View) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link VIQMEL to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| QMNUM | Y | QMNUM | QMEL | CHAR | 12 | 0 | Notification No |
| IWERK |  | IWERK | T399I | CHAR | 4 | 0 | Maintenance Planning Plant |
| ILOAN |  | ILOAN | ILOA | CHAR | 12 | 0 | Location and account assignment for technical object |
| ILOAI |  | ILOAI |  | CHAR | 1 | 0 | ILOA Individual |
| EQUNR |  | EQUNR | EQUI | CHAR | 18 | 0 | Equipment Number |
| BAUTL |  | BAUTL | MARA | CHAR | 18 | 0 | Assembly |
| EBORT |  | EBORT |  | CHAR | 20 | 0 | Installation Point for Subitem |
| MSAUS |  | MSAUS |  | CHAR | 1 | 0 | Breakdown Indicator |
| AUSVN |  | AUSVN |  | DATS | 8 | 0 | Start of Malfunction (Date) |
| AUSBS |  | AUSBS |  | DATS | 8 | 0 | End of Malfunction (Date) |
| AUZTV |  | AUZTV |  | TIMS | 6 | 0 | Start of Malfunction (Time) |
| AUZTB |  | AUZTB |  | TIMS | 6 | 0 | End of Malfunction (Time) |
| AUSZT |  | AUSZT |  | FLTP | 16 | 16 | Breakdown Duration |
| MAUEH |  | MAUEH | T006 | UNIT | 3 | 0 | Unit for Breakdown Duration |
| BTPLN |  | BTPLN | IFLOT | CHAR | 30 | 0 | Functional Location Affected |
| BEQUI |  | BEQUI | EQUI | CHAR | 18 | 0 | Equipment Affected |
| AUSWK |  | AUSWK | T357A | CHAR | 1 | 0 | Effect on Operation |
| VERFV |  | VERFV |  | NUMC | 3 | 0 | Availability Before Malfunction |
| VERFN |  | VERFN |  | NUMC | 3 | 0 | Availability After Malfunction |
| VERFM |  | VERFM |  | NUMC | 3 | 0 | Availability After Completion of Task |
| ANLZV |  | ANLZV | T357Z | CHAR | 1 | 0 | System Condition Before Malfunction |
| ANLZN |  | ANLZN | T357Z | CHAR | 1 | 0 | System Condition After Malfunction |
| ANLZE |  | ANLZE | T357Z | CHAR | 1 | 0 | System Condition After Completion of Task |
| INSPK |  | INSPK |  | CHAR | 12 | 0 | Name of Person Responsible for Technical Inspection |
| DATAN |  | DATAN |  | DATS | 8 | 0 | Date of Technical Inspection |
| INGRP |  | INGRP | T024I | CHAR | 3 | 0 | Planner Group for Customer Service and Plant Maintenance |
| WARPL |  | WARPL | MPLA | CHAR | 12 | 0 | Maintenance Plan |
| ABNUM |  | ABNUM |  | INT4 | 10 | 0 | Maintenance Plan Call Number |
| WAPOS |  | WAPOS |  | CHAR | 16 | 0 | Maintenance item |
| SCREENTY |  | SCRTP |  | CHAR | 4 | 0 | Scenario or Subscreen Category |
| REVNR |  | REVNI |  | CHAR | 8 | 0 | Revision for Plant Maintenance and Customer Service |
| QMART |  | QMART | TQ80 | CHAR | 2 | 0 | Notification Type |
| QMTXT |  | QMTXT |  | CHAR | 40 | 0 | Short Text |
| ARTPR |  | ARTPR | T356A | CHAR | 2 | 0 | Priority Type |
| PRIOK |  | PRIOK | T356 | CHAR | 1 | 0 | Priority |
| ERNAM |  | ERNAM |  | CHAR | 12 | 0 | Name of Person who Created the Object |
| ERDAT |  | ERDAT |  | DATS | 8 | 0 | Date on Which Record Was Created |
| AENAM |  | AENAM |  | CHAR | 12 | 0 | Name of Person Who Changed Object |
| AEDAT |  | AEDAT |  | DATS | 8 | 0 | Changed On |
| MZEIT |  | MZEIT |  | TIMS | 6 | 0 | Time of Notification |
| QMDAT |  | QMDAT |  | DATS | 8 | 0 | Date of Notification |
| QMNAM |  | QMNAM |  | CHAR | 12 | 0 | Name of Person Reporting Notification |
| STRMN |  | STRMN |  | DATS | 8 | 0 | Required start date |
| STRUR |  | STRUR |  | TIMS | 6 | 0 | Required Start Time |
| LTRMN |  | LTRMN |  | DATS | 8 | 0 | Required End Date |
| LTRUR |  | LTRUR |  | TIMS | 6 | 0 | Requested End Time |
| WAERS |  | WAERS | TCURC | CUKY | 5 | 0 | Currency Key |
| AUFNR |  | AUFNR | AUFK | CHAR | 12 | 0 | Order Number |
| VERID |  | VERID | MKAL | CHAR | 4 | 0 | Production Version |
| RM_MATNR |  | RM_MATNR | MKAL | CHAR | 18 | 0 | Material number of the production version |
| RM_WERKS |  | RM_WERKS | MKAL | CHAR | 4 | 0 | Plant of production version |
| SA_AUFNR |  | SA_AUFNR | SAFK | CHAR | 12 | 0 | Run schedule header number |
| MATNR |  | MATNR | MARA | CHAR | 18 | 0 | Material Number |
| REVLV |  | REVLV |  | CHAR | 2 | 0 | Revision Level |
| MATKL |  | MATKL | T023 | CHAR | 9 | 0 | Material Group |
| PRDHA |  | PRODH_D | T179 | CHAR | 18 | 0 | Product hierarchy |
| KZKRI |  | KZKRI |  | CHAR | 1 | 0 | Indicator: Critical part |
| KZDKZ |  | KZDKZ |  | CHAR | 1 | 0 | Documentation required indicator |
| KUNUM |  | QKUNUM | KNA1 | CHAR | 10 | 0 | Account Number of Customer |
| FEKNZ |  | FEKNZ |  | CHAR | 1 | 0 | Error Records Exist |
| MAKNZ |  | MAKNZ |  | CHAR | 1 | 0 | Task Records Exist |
| OBJNR |  | QMOBJNR | ONR00 | CHAR | 22 | 0 | Object Number for Status Management |
| QMDAB |  | QMDAB |  | DATS | 8 | 0 | Date for Notification Completion |
| QMZAB |  | QMZAB |  | TIMS | 6 | 0 | Completion Time of Notification |
| RBNR |  | RBNR | T352B | CHAR | 9 | 0 | Catalog Profile |
| RBNRI |  | RBNRI |  | CHAR | 1 | 0 | Origin of Notifications Catalog Profile |
| INDTX |  | INDLTX |  | CHAR | 1 | 0 | Object Long Text Available |
| KZMLA |  | KZMLA |  | CHAR | 1 | 0 | Primary language indicator for text segment |
| HERKZ |  | HERKZ |  | CHAR | 2 | 0 | Origin of Notification |
| BEZDT |  | BEZDT |  | DATS | 8 | 0 | Notification Reference Date |
| BEZUR |  | BEZUR_D |  | TIMS | 6 | 0 | Notification Reference Time |
| LIFNUM |  | LIFNUM | LFA1 | CHAR | 10 | 0 | Vendor Account Number |
| BUNAME |  | BUNAME |  | CHAR | 12 | 0 | Author of a Q/PM Notification |
| VBELN |  | KDAUF | VBUK | CHAR | 10 | 0 | Sales Order Number |
| BSTNK |  | BSTKD |  | CHAR | 35 | 0 | Customer purchase order number |
| BSTDK |  | BSTDK |  | DATS | 8 | 0 | Customer purchase order date |
| SPART |  | SPART | TSPA | CHAR | 2 | 0 | Division |
| VKORG |  | VKORG | TVKO | CHAR | 4 | 0 | Sales Organization |
| VTWEG |  | VTWEG | TVTW | CHAR | 2 | 0 | Distribution Channel |
| ADRNR |  | CADNR |  | CHAR | 10 | 0 | Addresses: Address Number |
| AEZEIT |  | AEZEIT |  | TIMS | 6 | 0 | Time of Change |
| ERZEIT |  | ERZEIT |  | TIMS | 6 | 0 | Time, at Which Record Was Added |
| MAWERK |  | QMAWERKS | T001W | CHAR | 4 | 0 | Plant for Material |
| QMKAT |  | QMKAT | TQ15 | CHAR | 1 | 0 | Catalog Type - Coding |
| QMGRP |  | QMGRP | QPGR | CHAR | 8 | 0 | Code Group - Coding |
| QMCOD |  | QMCOD |  | CHAR | 4 | 0 | Coding |
| AUSWIRK |  | QSCENARIO | TQ81 | CHAR | 4 | 0 | Key for a Scenario |
| TEILEV |  | QTEILEV | TQ81V | CHAR | 4 | 0 | Usage of Parts |
| PRUEFLOS |  | QPLOS | QALS | NUMC | 12 | 0 | Inspection Lot Number |
| CHARG |  | CHARG_D | MCH1 | CHAR | 10 | 0 | Batch Number |
| LGORTCHARG |  | QLGORTCHAR | T001L | CHAR | 4 | 0 | Storage Location of Batch |
| LICHN |  | LICHN |  | CHAR | 15 | 0 | Vendor Batch Number |
| HERSTELLER |  | QLIFNR | LFA1 | CHAR | 10 | 0 | Number of Manufacturer |
| EMATNR |  | EMATN | MARA | CHAR | 18 | 0 | Material Number Corresponding to Manufacturer Part Number |
| EKORG |  | EKORG | T024E | CHAR | 4 | 0 | Purchasing Organization |
| BKGRP |  | BKGRP | T024 | CHAR | 3 | 0 | Purchasing Group |
| LGORTVORG |  | QLGORTVORG | T001L | CHAR | 4 | 0 | Storage Location for Inspection Lot Stock |
| FERTAUFNR |  | FERTAUFNR | AUFK | CHAR | 12 | 0 | Order Number (Production Order) |
| FERTAUFPL |  | FERTAUFPL |  | NUMC | 10 | 0 | Plan Number for Operations in Order (Production Order) |
| EBELN |  | EBELN | EKKO | CHAR | 10 | 0 | Purchasing Document Number |
| EBELP |  | QEBELP | EKPO | NUMC | 5 | 0 | Item Number of Purchasing Document |
| MJAHR |  | MJAHR |  | NUMC | 4 | 0 | Material Document Year |
| MBLNR |  | MBLNR |  | CHAR | 10 | 0 | Number of Material Document |
| MBLPO |  | QMBLPO |  | NUMC | 4 | 0 | Item in Material Document |
| LS_KDAUF |  | KDAUF | VBUK | CHAR | 10 | 0 | Sales Order Number |
| LS_KDPOS |  | POSNR | VBUP | NUMC | 6 | 0 | Item number of the SD document |
| LS_VBELN |  | VBELN_VL | VBUK | CHAR | 10 | 0 | Delivery |
| LS_POSNR |  | QPOSNR_VL | VBUP | NUMC | 6 | 0 | Delivery Item |
| CROBJTY |  | CR_OBJTY |  | CHAR | 2 | 0 | Object types of the CIM resource |
| ARBPL |  | LGWID | CRID | NUMC | 8 | 0 | Object ID of the Work Center |
| ARBPLWERK |  | QARBPWERKS | T001W | CHAR | 4 | 0 | Plant for Work Center |
| FEART |  | QFEART | TQ86 | CHAR | 8 | 0 | Report Type for Defects Recording |
| PNLKN |  | QLFNKN |  | NUMC | 8 | 0 | Current Node Number from Order Counter APLZL |
| MGEIG |  | MGEIG |  | QUAN | 13 | 3 | Defective Quantity (Internal) |
| MGFRD |  | MGFRD |  | QUAN | 13 | 3 | Defective Quantity (External) |
| MGEIN |  | MGEIN | T006 | UNIT | 3 | 0 | Unit of Measure |
| BZMNG |  | QBZMNG |  | QUAN | 13 | 3 | General Reference Quantity |
| RKMNG |  | RKMNG |  | QUAN | 13 | 3 | Complaint Quantity |
| RGMNG |  | RGMNG |  | QUAN | 13 | 3 | Return Delivery Quantity |
| RKDAT |  | RKDAT |  | DATS | 8 | 0 | Date of Return Delivery |
| COAUFNR |  | COAUFNR | AUFK | CHAR | 12 | 0 | Order Number (QM Order) |
| QWRNUM |  | QWRNUM | QMEL | CHAR | 12 | 0 | Reference Notification Number |
| REFNUM |  | QMEXTNR |  | CHAR | 20 | 0 | External Reference Number |
| KDMAT |  | MATNR_KU |  | CHAR | 35 | 0 | Material Number Used by Customer |
| IDNLF |  | IDNLF |  | CHAR | 35 | 0 | Material Number Used by Vendor |
| SERIALNR |  | GERNR |  | CHAR | 18 | 0 | Serial Number |
| KZLOESCH |  | KZLOESCH |  | CHAR | 1 | 0 | Delete Data Record |
| PRODDAT |  | QPRODDAT |  | DATS | 8 | 0 | Production Date |
| DEVICEID |  | DEVICEID |  | CHAR | 40 | 0 | Additional Device Data |
| VKBUR |  | VKBUR | TVKBZ | CHAR | 4 | 0 | Sales Office |
| VKGRP |  | VKGRP | TVBVK | CHAR | 3 | 0 | Sales Group |
| AUTKZ |  | QAUTKZ |  | CHAR | 1 | 0 | Data Record Created with Function 'Create with Copy Model' |
| BEDID |  | BEDID |  | NUMC | 12 | 0 | ID of the capacity requirements record |
| BEDZL |  | CIM_COUNT |  | NUMC | 8 | 0 | Internal counter |
| PROFIL_TYP |  | OTYPE |  | CHAR | 2 | 0 | Object Type |
| PROFIL_ID |  | OBJEKTID |  | NUMC | 8 | 0 | Object ID |
| HANDLE |  | TSEGGUID |  | CHAR | 22 | 0 | Globally unique identifier (linked to time segment, etc) |
| TSEGFL |  | TSEGEXISTS |  | CHAR | 1 | 0 | Time segment exists |
| TSEGTP |  | TSEGTEMPLA | TTSEGTPLH | CHAR | 10 | 0 | Template |
| TZONSO |  | TZONSO | TTZZ | CHAR | 6 | 0 | Time Zone for Notification |
| TZONID |  | TZONSMID |  | CHAR | 1 | 0 | Origin of Time Zone in Notification |
| FUNKTION |  | QNFUNKTION |  | CHAR | 4 | 0 | Keys for Function in Action Box |
| /SAPSMOSS/INSTN |  | /SAPSMOSS/R3INSTN | /SAPSMOSS/INSTN | CHAR | 10 | 0 | Installation number |
| /SAPSMOSS/MNUMM |  | /SAPSMOSS/MNUMM |  | NUMC | 24 | 0 | SAPNet notification number |
| /SAPSMOSS/OSSYS |  | /SAPSMOSS/OSSYS | /SAPSMOSS/OSYS | CHAR | 10 | 0 | Operating system and version |
| /SAPSMOSS/DBSYS |  | /SAPSMOSS/DBSYS | /SAPSMOSS/DBSY | CHAR | 10 | 0 | Database system |
| /SAPSMOSS/REL |  | /SAPSMOSS/R3REL | /SAPSMOSS/REL | CHAR | 10 | 0 | R/3 Release |
| /SAPSMOSS/COMP |  | /SAPSMOSS/R3COMP |  | CHAR | 20 | 0 | Area |
| /SAPSMOSS/FRONT |  | /SAPSMOSS/FRONTEND | /SAPSMOSS/FRNT | CHAR | 10 | 0 | Frontend |
| /SAPSMOSS/SYSTYP |  | /SAPSMOSS/R3SYSTYPE | /SAPSMOSS/SYST | CHAR | 1 | 0 | R/3 System type |
| /SAPSMOSS/ADDID |  | /SAPSMOSS/R3ADDID | /SAPSMOSS/ADDID | CHAR | 10 | 0 | Add-on ID |
| /SAPSMOSS/ADDREL |  | /SAPSMOSS/R3ADDREL | /SAPSMOSS/ADDRL | CHAR | 10 | 0 | Add-On Release |
| /SAPSMOSS/TSTMP |  | /SAPSMOSS/NSTSTMP |  | NUMC | 14 | 0 | SAPNet time stamp |
| /SAPSMOSS/STATUS |  | /SAPSMOSS/STATUS | /SAPSMOSS/STAT | CHAR | 1 | 0 | Status of R/3 notification in SAPNet |
| /SAPSMOSS/ERDAT |  | /SAPSMOSS/ERDAT |  | DATS | 8 | 0 | Date on which notification was completed at SAP |
| /SAPSMOSS/ERZEIT |  | /SAPSMOSS/ERZEIT |  | TIMS | 6 | 0 | Time when notification was completed at SAP |
| /SAPSMOSS/SYSID |  | SYSYSID |  | CHAR | 8 | 0 | Name of SAP System |
| /SAPSMOSS/MANDT |  | SYMANDT |  | CLNT | 3 | 0 | Client ID |
| PSP_NR |  | PS_POSNR |  | NUMC | 8 | 0 | WBS Element |
| ESTIMATED_COSTS |  | PS_COSTS |  | CURR | 13 | 2 | Estimated Costs for a Claim |
| CLAIMED_COSTS |  | COSTS_CLAIM |  | CURR | 13 | 2 | Costs Claimed |
| RESULT_COSTS |  | COSTS_RESULT |  | CURR | 13 | 2 | Costs Accepted |
| CHANCE |  | PS_CHANCE |  | NUMC | 2 | 0 | Chance of Completing a Claim |
| OPPONENT |  | PS_OPPONENT |  | CHAR | 2 | 0 | Partner Type |
| KALNR |  | CK_KALNR |  | NUMC | 12 | 0 | Cost Estimate Number for Cost Est. w/o Qty Structure |
| KALVAR |  | CK_KALVAR |  | CHAR | 4 | 0 | Costing Variant for Postprocessing with Unit Costing |
| OBJNR_REAL |  | J_OBJNR_REAL | ONR00 | CHAR | 22 | 0 | Object number of real CO account assignment |
| OBJNR_STAT |  | OBJNR_N1 | ONR00 | CHAR | 22 | 0 | Auxiliary account assignment 1 |
| PHASE |  | QM_PHASE |  | CHAR | 1 | 0 | Notification Processing Phase |
| /ISDFPS/OBJNR |  | J_OBJNR |  | CHAR | 22 | 0 | Object number |
| LOGSYSTEM |  | LOGSYSTEM |  | CHAR | 10 | 0 | Logical System |
| /ISDFPS/MEQUI |  | /ISDFPS/MEQUI |  | CHAR | 18 | 0 | Master Equipment |
| SHN_OBJTY |  | CR_OBJTY |  | CHAR | 2 | 0 | Object types of the CIM resource |
| SHN_OBJID |  | CR_OBJID |  | NUMC | 8 | 0 | Object ID of the resource |
| SHN_FUNCT_LOC |  | TPLNR |  | CHAR | 30 | 0 | Functional Location |
| SHN_EQUIPMENT |  | EQUNR |  | CHAR | 18 | 0 | Equipment Number |
| SHN_ORIGIN |  | COCF_SRN_ORIGIN |  | NUMC | 2 | 0 | Origin or Use of Shift Note or Report |
| TPLNR |  | TPLNR | IFLOT | CHAR | 30 | 0 | Functional Location |
| ABCKZ |  | ABCKZ | T370C | CHAR | 1 | 0 | ABC indicator for technical object |
| EQFNR |  | EQFNR |  | CHAR | 30 | 0 | Sort field |
| SWERK |  | SWERK | T001W | CHAR | 4 | 0 | Maintenance plant |
| STORT |  | PMLOC | T499S | CHAR | 10 | 0 | Location of maintenance object |
| MSGRP |  | RAUMNR |  | CHAR | 8 | 0 | Room |
| BEBER |  | BEBER | T357 | CHAR | 3 | 0 | Plant section |
| PPSID |  | PPSID | CRID | NUMC | 8 | 0 | Object ID of PP work center |
| GSBER |  | GSBER | TGSB | CHAR | 4 | 0 | Business Area |
| KOKRS |  | KOKRS | TKA01 | CHAR | 4 | 0 | Controlling Area |
| KOSTL |  | KOSTL | CSKS | CHAR | 10 | 0 | Cost Center |
| PROID |  | PS_PSP_PNR | PRPS | NUMC | 8 | 0 | Work Breakdown Structure Element (WBS Element) |
| ANLNR |  | ANLN1 | ANLH | CHAR | 12 | 0 | Main Asset Number |
| ANLUN |  | ANLN2 | ANLA | CHAR | 4 | 0 | Asset Subnumber |
| DAUFN |  | DAUFN | AUFK | CHAR | 12 | 0 | Standing order number |
| KAUFN |  | ILOM_ORDST | AUFK | CHAR | 12 | 0 | Settlement order |
| BUKRS |  | BUKRS | T001 | CHAR | 4 | 0 | Company Code |
| ABCKZI |  | INH_ABCKZI |  | CHAR | 1 | 0 | Data origin for ABC indicator field |
| EQFNRI |  | INH_EQFNRI |  | CHAR | 1 | 0 | Data origin for sort field |
| SWERKI |  | INH_SWERKI |  | CHAR | 1 | 0 | Data origin for maintenance plant field |
| STORTI |  | INH_STORTI |  | CHAR | 1 | 0 | Data origin for location field |
| MSGRPI |  | INH_MSGRPI |  | CHAR | 1 | 0 | Data origin for room number field |
| BEBERI |  | INH_BEBERI |  | CHAR | 1 | 0 | Data origin for plant section field |
| CR_OBJTY |  | CR_OBJTY |  | CHAR | 2 | 0 | Object types of the CIM resource |
| PPSIDI |  | INH_PPSIDI |  | CHAR | 1 | 0 | Data origin for PP work center field |
| GSBERI |  | INH_GSBERI |  | CHAR | 1 | 0 | Data origin for business area field |
| KOKRSI |  | INH_KOKRSI |  | CHAR | 1 | 0 | Data origin for controlling area field |
| KOSTLI |  | INH_KOSTLI |  | CHAR | 1 | 0 | Data origin for cost center field |
| PROIDI |  | INH_PROIDI |  | CHAR | 1 | 0 | Data origin for WBS element field |
| BUKRSI |  | INH_BUKRSI |  | CHAR | 1 | 0 | Data origin for company code field |
| ANLNRI |  | INH_ANLNRI |  | CHAR | 1 | 0 | Data origin for asset main no./sub-no. fields |
| ANLUNI |  | INHER |  | CHAR | 1 | 0 | Data origin indicator |
| DAUFNI |  | INH_DAUFNI |  | CHAR | 1 | 0 | Data origin of standing order number field |
| AUFNRI |  | INH_AUFNRI |  | CHAR | 1 | 0 | Data origin for settlement order field |
| SPART_ILOA |  | SPART | TVTA | CHAR | 2 | 0 | Division |
| VTWEG_ILOA |  | VTWEG | TVKOV | CHAR | 2 | 0 | Distribution Channel |
| SPARTI |  | INH_SPARTI |  | CHAR | 1 | 0 | Data origin for division field |
| VTWEGI |  | INH_VTWEGI |  | CHAR | 1 | 0 | Data origin of distribution channel field |
| VKORGI |  | INH_VKORGI |  | CHAR | 1 | 0 | Data origin for sales organization field |
| VKORG_ILOA |  | VKORG | TVKO | CHAR | 4 | 0 | Sales Organization |
| ADRNR_ILOA |  | AD_ADDRNUM | ADRC | CHAR | 10 | 0 | Address number |
| OWNER |  | ILOM_OWNER |  | CHAR | 1 | 0 | Object reference indicator |
| KDAUF |  | VBELN_VA | VBUK | CHAR | 10 | 0 | Sales Document |
| KDPOS |  | POSNR_VA | VBUP | NUMC | 6 | 0 | Sales Document Item |
| PLNTY |  | PLNTY |  | CHAR | 1 | 0 | Task List Type |
| PLNNR |  | PLNNR |  | CHAR | 8 | 0 | Key for Task List Group |
| PLNAL |  | PLNAL |  | CHAR | 2 | 0 | Group Counter |
| UII |  | UII_CHAR72 |  | CHAR | 72 | 0 | Unique Item Identifier |
| PAMS_PTSTF |  | PAMS_PTSTF |  | DEC | 15 | 0 | Planned Time Stamp (from) |
| PAMS_PTSTT |  | PAMS_PTSTT |  | DEC | 15 | 0 | Planned Time Stamp (to) |
| PAMS_ATSTF |  | PAMS_ATSTF |  | DEC | 15 | 0 | Actual Start Time |
| PAMS_ATSTT |  | PAMS_ATSTT |  | DEC | 15 | 0 | Actual End Time |
| PAMS_POOL |  | PAMS_POOL |  | CHAR | 8 | 0 | PAM Pool |
| PAMS_KOSTL |  | KOSTL |  | CHAR | 10 | 0 | Cost Center |
| PAMS_AUFNR |  | AUFNR |  | CHAR | 12 | 0 | Order Number |
| PAMS_PROID |  | PS_PSP_PNR |  | NUMC | 8 | 0 | Work Breakdown Structure Element (WBS Element) |
| PAMS_KOKRS |  | KOKRS |  | CHAR | 4 | 0 | Controlling Area |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| /SAPSMOSS/ADDID | * |  | /SAPSMOSS/ADDID | MANDT |
| /SAPSMOSS/ADDID | VIQMEL | /SAPSMOSS/ADDID | /SAPSMOSS/ADDID | R3ADDID |
| /SAPSMOSS/ADDREL | * |  | /SAPSMOSS/ADDRL | MANDT |
| /SAPSMOSS/ADDREL | VIQMEL | /SAPSMOSS/ADDREL | /SAPSMOSS/ADDRL | R3ADDREL |
| /SAPSMOSS/DBSYS | SYST | MANDT | /SAPSMOSS/DBSY | MANDT |
| /SAPSMOSS/DBSYS | VIQMEL | /SAPSMOSS/DBSYS | /SAPSMOSS/DBSY | DBSYS |
| /SAPSMOSS/FRONT | SYST | MANDT | /SAPSMOSS/FRNT | MANDT |
| /SAPSMOSS/FRONT | VIQMEL | /SAPSMOSS/FRONT | /SAPSMOSS/FRNT | FRONTEND |
| /SAPSMOSS/INSTN | SYST | MANDT | /SAPSMOSS/INSTN | MANDT |
| /SAPSMOSS/INSTN | VIQMEL | /SAPSMOSS/INSTN | /SAPSMOSS/INSTN | R3INSTN |
| /SAPSMOSS/OSSYS | VIQMEL | /SAPSMOSS/OSSYS | /SAPSMOSS/OSYS | OSSYS |
| /SAPSMOSS/OSSYS | SYST | MANDT | /SAPSMOSS/OSYS | MANDT |
| /SAPSMOSS/REL | SYST | MANDT | /SAPSMOSS/REL | MANDT |
| /SAPSMOSS/REL | VIQMEL | /SAPSMOSS/REL | /SAPSMOSS/REL | R3REL |
| /SAPSMOSS/STATUS | VIQMEL | /SAPSMOSS/STATUS | /SAPSMOSS/STAT | STATUS |
| /SAPSMOSS/SYSTYP | VIQMEL | /SAPSMOSS/SYSTYP | /SAPSMOSS/SYST | R3SYSTYPE |
| /SAPSMOSS/SYSTYP | SYST | MANDT | /SAPSMOSS/SYST | MANDT |
| ABCKZ | VIQMEL | ABCKZ | T370C | ABCKZ |
| ABCKZ | VIQMEL | MANDT | T370C | MANDT |
| ADRNR_ILOA | VIQMEL | MANDT | ADRC | CLIENT |
| ADRNR_ILOA | VIQMEL | ADRNR_ILOA | ADRC | ADDRNUMBER |
| ADRNR_ILOA | * |  | ADRC | DATE_FROM |
| ADRNR_ILOA | * |  | ADRC | NATION |
| ANLNR | VIQMEL | ANLNR | ANLH | ANLN1 |
| ANLNR | VIQMEL | MANDT | ANLH | MANDT |
| ANLNR | VIQMEL | BUKRS | ANLH | BUKRS |
| ANLUN | VIQMEL | BUKRS | ANLA | BUKRS |
| ANLUN | VIQMEL | ANLNR | ANLA | ANLN1 |
| ANLUN | VIQMEL | ANLUN | ANLA | ANLN2 |
| ANLUN | VIQMEL | MANDT | ANLA | MANDT |
| ANLZE | VIQMEL | MANDT | T357Z | MANDT |
| ANLZE | VIQMEL | ANLZE | T357Z | ANLAZ |
| ANLZN | VIQMEL | MANDT | T357Z | MANDT |
| ANLZN | VIQMEL | ANLZN | T357Z | ANLAZ |
| ANLZV | VIQMEL | MANDT | T357Z | MANDT |
| ANLZV | VIQMEL | ANLZV | T357Z | ANLAZ |
| ARBPL | VIQMEL | MANDT | CRID | MANDT |
| ARBPL | VIQMEL | CROBJTY | CRID | OBJTY |
| ARBPL | VIQMEL | ARBPL | CRID | OBJID |
| ARBPLWERK | VIQMEL | MANDT | T001W | MANDT |
| ARBPLWERK | VIQMEL | ARBPLWERK | T001W | WERKS |
| ARTPR | VIQMEL | MANDT | T356A | MANDT |
| ARTPR | VIQMEL | ARTPR | T356A | ARTPR |
| AUFNR | VIQMEL | MANDT | AUFK | MANDT |
| AUFNR | VIQMEL | AUFNR | AUFK | AUFNR |
| AUSWIRK | VIQMEL | MANDT | TQ81 | MANDT |
| AUSWIRK | VIQMEL | AUSWIRK | TQ81 | AUSWIRK |
| AUSWK | VIQMEL | MANDT | T357A | MANDT |
| AUSWK | VIQMEL | AUSWK | T357A | AUSWK |
| BAUTL | VIQMEL | BAUTL | MARA | MATNR |
| BAUTL | VIQMEL | MANDT | MARA | MANDT |
| BEBER | VIQMEL | BEBER | T357 | BEBER |
| BEBER | VIQMEL | MANDT | T357 | MANDT |
| BEBER | VIQMEL | SWERK | T357 | WERKS |
| BEQUI | VIQMEL | BEQUI | EQUI | EQUNR |
| BEQUI | VIQMEL | MANDT | EQUI | MANDT |
| BKGRP | VIQMEL | MANDT | T024 | MANDT |
| BKGRP | VIQMEL | BKGRP | T024 | EKGRP |
| BTPLN | VIQMEL | MANDT | IFLOT | MANDT |
| BTPLN | VIQMEL | BTPLN | IFLOT | TPLNR |
| BUKRS | VIQMEL | MANDT | T001 | MANDT |
| BUKRS | VIQMEL | BUKRS | T001 | BUKRS |
| CHARG | VIQMEL | MANDT | MCH1 | MANDT |
| CHARG | VIQMEL | MATNR | MCH1 | MATNR |
| CHARG | VIQMEL | CHARG | MCH1 | CHARG |
| COAUFNR | VIQMEL | MANDT | AUFK | MANDT |
| COAUFNR | VIQMEL | COAUFNR | AUFK | AUFNR |
| DAUFN | VIQMEL | MANDT | AUFK | MANDT |
| DAUFN | VIQMEL | DAUFN | AUFK | AUFNR |
| EBELN | VIQMEL | MANDT | EKKO | MANDT |
| EBELN | VIQMEL | EBELN | EKKO | EBELN |
| EBELP | VIQMEL | MANDT | EKPO | MANDT |
| EBELP | VIQMEL | EBELN | EKPO | EBELN |
| EBELP | VIQMEL | EBELP | EKPO | EBELP |
| EKORG | VIQMEL | MANDT | T024E | MANDT |
| EKORG | VIQMEL | EKORG | T024E | EKORG |
| EMATNR | VIQMEL | MANDT | MARA | MANDT |
| EMATNR | VIQMEL | EMATNR | MARA | MATNR |
| EQUNR | VIQMEL | MANDT | EQUI | MANDT |
| EQUNR | VIQMEL | EQUNR | EQUI | EQUNR |
| FEART | VIQMEL | MANDT | TQ86 | MANDT |
| FEART | VIQMEL | FEART | TQ86 | FEART |
| FERTAUFNR | VIQMEL | MANDT | AUFK | MANDT |
| FERTAUFNR | VIQMEL | FERTAUFNR | AUFK | AUFNR |
| GSBER | VIQMEL | MANDT | TGSB | MANDT |
| GSBER | VIQMEL | GSBER | TGSB | GSBER |
| HERSTELLER | VIQMEL | MANDT | LFA1 | MANDT |
| HERSTELLER | VIQMEL | HERSTELLER | LFA1 | LIFNR |
| ILOAN | VIQMEL | MANDT | ILOA | MANDT |
| ILOAN | VIQMEL | ILOAN | ILOA | ILOAN |
| INGRP | VIQMEL | MANDT | T024I | MANDT |
| INGRP | VIQMEL | IWERK | T024I | IWERK |
| INGRP | VIQMEL | INGRP | T024I | INGRP |
| IWERK | VIQMEL | MANDT | T399I | MANDT |
| IWERK | VIQMEL | IWERK | T399I | IWERK |
| KAUFN | VIQMEL | MANDT | AUFK | MANDT |
| KAUFN | VIQMEL | KAUFN | AUFK | AUFNR |
| KDAUF | VIQMEL | MANDT | VBUK | MANDT |
| KDAUF | VIQMEL | KDAUF | VBUK | VBELN |
| KDPOS | VIQMEL | KDPOS | VBUP | POSNR |
| KDPOS | VIQMEL | MANDT | VBUP | MANDT |
| KDPOS | VIQMEL | KDAUF | VBUP | VBELN |
| KOKRS | VIQMEL | KOKRS | TKA01 | KOKRS |
| KOKRS | VIQMEL | MANDT | TKA01 | MANDT |
| KOSTL | VIQMEL | MANDT | CSKS | MANDT |
| KOSTL | VIQMEL | KOKRS | CSKS | KOKRS |
| KOSTL | VIQMEL | KOSTL | CSKS | KOSTL |
| KOSTL | SYST | DATUM | CSKS | DATBI |
| KUNUM | VIQMEL | KUNUM | KNA1 | KUNNR |
| KUNUM | VIQMEL | MANDT | KNA1 | MANDT |
| LGORTCHARG | VIQMEL | MANDT | T001L | MANDT |
| LGORTCHARG | VIQMEL | MAWERK | T001L | WERKS |
| LGORTCHARG | VIQMEL | LGORTCHARG | T001L | LGORT |
| LGORTVORG | VIQMEL | MAWERK | T001L | WERKS |
| LGORTVORG | VIQMEL | LGORTVORG | T001L | LGORT |
| LGORTVORG | VIQMEL | MANDT | T001L | MANDT |
| LIFNUM | VIQMEL | MANDT | LFA1 | MANDT |
| LIFNUM | VIQMEL | LIFNUM | LFA1 | LIFNR |
| LS_KDAUF | VIQMEL | MANDT | VBUK | MANDT |
| LS_KDAUF | VIQMEL | LS_KDAUF | VBUK | VBELN |
| LS_KDPOS | VIQMEL | MANDT | VBUP | MANDT |
| LS_KDPOS | VIQMEL | LS_KDAUF | VBUP | VBELN |
| LS_KDPOS | VIQMEL | LS_KDPOS | VBUP | POSNR |
| LS_POSNR | VIQMEL | LS_VBELN | VBUP | VBELN |
| LS_POSNR | VIQMEL | LS_POSNR | VBUP | POSNR |
| LS_POSNR | VIQMEL | MANDT | VBUP | MANDT |
| LS_VBELN | VIQMEL | LS_VBELN | VBUK | VBELN |
| LS_VBELN | VIQMEL | MANDT | VBUK | MANDT |
| MANDT | VIQMEL | MANDT | T000 | MANDT |
| MATKL | VIQMEL | MANDT | T023 | MANDT |
| MATKL | VIQMEL | MATKL | T023 | MATKL |
| MATNR | VIQMEL | MANDT | MARA | MANDT |
| MATNR | VIQMEL | MATNR | MARA | MATNR |
| MAUEH | VIQMEL | MANDT | T006 | MANDT |
| MAUEH | VIQMEL | MAUEH | T006 | MSEHI |
| MAWERK | VIQMEL | MAWERK | T001W | WERKS |
| MAWERK | VIQMEL | MANDT | T001W | MANDT |
| MGEIN | VIQMEL | MANDT | T006 | MANDT |
| MGEIN | VIQMEL | MGEIN | T006 | MSEHI |
| OBJNR | VIQMEL | MANDT | ONR00 | MANDT |
| OBJNR | VIQMEL | OBJNR | ONR00 | OBJNR |
| OBJNR_REAL | VIQMEL | MANDT | ONR00 | MANDT |
| OBJNR_REAL | VIQMEL | OBJNR_REAL | ONR00 | OBJNR |
| OBJNR_STAT | VIQMEL | MANDT | ONR00 | MANDT |
| OBJNR_STAT | VIQMEL | OBJNR_STAT | ONR00 | OBJNR |
| PPSID | VIQMEL | PPSID | CRID | OBJID |
| PPSID | VIQMEL | MANDT | CRID | MANDT |
| PPSID | VIQMEL | CR_OBJTY | CRID | OBJTY |
| PRDHA | VIQMEL | MANDT | T179 | MANDT |
| PRDHA | VIQMEL | PRDHA | T179 | PRODH |
| PRIOK | VIQMEL | ARTPR | T356 | ARTPR |
| PRIOK | VIQMEL | PRIOK | T356 | PRIOK |
| PRIOK | VIQMEL | MANDT | T356 | MANDT |
| PROID | VIQMEL | MANDT | PRPS | MANDT |
| PROID | VIQMEL | PROID | PRPS | PSPNR |
| PRUEFLOS | VIQMEL | MANDT | QALS | MANDANT |
| PRUEFLOS | VIQMEL | PRUEFLOS | QALS | PRUEFLOS |
| QMART | VIQMEL | MANDT | TQ80 | MANDT |
| QMART | VIQMEL | QMART | TQ80 | QMART |
| QMGRP | VIQMEL | QMKAT | QPGR | KATALOGART |
| QMGRP | VIQMEL | QMGRP | QPGR | CODEGRUPPE |
| QMGRP | VIQMEL | MANDT | QPGR | MANDT |
| QMKAT | VIQMEL | MANDT | TQ15 | MANDT |
| QMKAT | VIQMEL | QMKAT | TQ15 | KATALOGART |
| QMNUM | VIQMEL | MANDT | QMEL | MANDT |
| QMNUM | VIQMEL | QMNUM | QMEL | QMNUM |
| QWRNUM | VIQMEL | MANDT | QMEL | MANDT |
| QWRNUM | VIQMEL | QWRNUM | QMEL | QMNUM |
| RBNR | VIQMEL | MANDT | T352B | MANDT |
| RBNR | VIQMEL | RBNR | T352B | RBNR |
| RM_MATNR | VIQMEL | RM_WERKS | MKAL | WERKS |
| RM_MATNR | VIQMEL | VERID | MKAL | VERID |
| RM_MATNR | VIQMEL | MANDT | MKAL | MANDT |
| RM_MATNR | VIQMEL | RM_MATNR | MKAL | MATNR |
| RM_WERKS | VIQMEL | MANDT | MKAL | MANDT |
| RM_WERKS | VIQMEL | RM_MATNR | MKAL | MATNR |
| RM_WERKS | VIQMEL | RM_WERKS | MKAL | WERKS |
| RM_WERKS | VIQMEL | VERID | MKAL | VERID |
| SA_AUFNR | VIQMEL | MANDT | SAFK | MANDT |
| SA_AUFNR | VIQMEL | SA_AUFNR | SAFK | AUFNR |
| SPART | VIQMEL | MANDT | TSPA | MANDT |
| SPART | VIQMEL | SPART | TSPA | SPART |
| SPART_ILOA | VIQMEL | MANDT | TVTA | MANDT |
| SPART_ILOA | VIQMEL | VKORG_ILOA | TVTA | VKORG |
| SPART_ILOA | VIQMEL | VTWEG_ILOA | TVTA | VTWEG |
| SPART_ILOA | VIQMEL | SPART_ILOA | TVTA | SPART |
| STORT | VIQMEL | MANDT | T499S | MANDT |
| STORT | VIQMEL | SWERK | T499S | WERKS |
| STORT | VIQMEL | STORT | T499S | STAND |
| SWERK | VIQMEL | MANDT | T001W | MANDT |
| SWERK | VIQMEL | SWERK | T001W | WERKS |
| TEILEV | VIQMEL | MANDT | TQ81V | MANDT |
| TEILEV | VIQMEL | TEILEV | TQ81V | TEILEV |
| TPLNR | VIQMEL | MANDT | IFLOT | MANDT |
| TPLNR | VIQMEL | TPLNR | IFLOT | TPLNR |
| TSEGTP | VIQMEL | MANDT | TTSEGTPLH | CLIENT |
| TSEGTP | VIQMEL | TSEGTP | TTSEGTPLH | TEPL |
| TZONSO | VIQMEL | TZONSO | TTZZ | TZONE |
| TZONSO | VIQMEL | MANDT | TTZZ | CLIENT |
| VBELN | VIQMEL | MANDT | VBUK | MANDT |
| VBELN | VIQMEL | VBELN | VBUK | VBELN |
| VERID | VIQMEL | MANDT | MKAL | MANDT |
| VERID | VIQMEL | RM_MATNR | MKAL | MATNR |
| VERID | VIQMEL | RM_WERKS | MKAL | WERKS |
| VERID | VIQMEL | VERID | MKAL | VERID |
| VKBUR | VIQMEL | VKORG | TVKBZ | VKORG |
| VKBUR | VIQMEL | VTWEG | TVKBZ | VTWEG |
| VKBUR | VIQMEL | SPART | TVKBZ | SPART |
| VKBUR | VIQMEL | VKBUR | TVKBZ | VKBUR |
| VKBUR | VIQMEL | MANDT | TVKBZ | MANDT |
| VKGRP | VIQMEL | MANDT | TVBVK | MANDT |
| VKGRP | VIQMEL | VKBUR | TVBVK | VKBUR |
| VKGRP | VIQMEL | VKGRP | TVBVK | VKGRP |
| VKORG | VIQMEL | MANDT | TVKO | MANDT |
| VKORG | VIQMEL | VKORG | TVKO | VKORG |
| VKORG_ILOA | VIQMEL | MANDT | TVKO | MANDT |
| VKORG_ILOA | VIQMEL | VKORG_ILOA | TVKO | VKORG |
| VTWEG | VIQMEL | VTWEG | TVTW | VTWEG |
| VTWEG | VIQMEL | MANDT | TVTW | MANDT |
| VTWEG_ILOA | VIQMEL | MANDT | TVKOV | MANDT |
| VTWEG_ILOA | VIQMEL | VKORG_ILOA | TVKOV | VKORG |
| VTWEG_ILOA | VIQMEL | VTWEG_ILOA | TVKOV | VTWEG |
| WAERS | VIQMEL | MANDT | TCURC | MANDT |
| WAERS | VIQMEL | WAERS | TCURC | WAERS |
| WARPL | VIQMEL | WARPL | MPLA | WARPL |
| WARPL | VIQMEL | MANDT | MPLA | MANDT |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/viqmel.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
