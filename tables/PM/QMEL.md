---
table_name: QMEL
module: PM
short_description: "Quality Notification"
source_url: https://leanx.eu/en/sap/table/qmel.html
scraped_date: 2026-07-27
field_count: 149
key_field_count: 2
fk_relationship_count: 141
---

# QMEL — Quality Notification

## Overview
QMEL (Quality Notification) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link QMEL to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| QMNUM | Y | QMNUM |  | CHAR | 12 | 0 | Notification No |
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
| UII |  | UII_CHAR72 |  | CHAR | 72 | 0 | Unique Item Identifier |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| /SAPSMOSS/ADDID | * |  | /SAPSMOSS/ADDID | MANDT |
| /SAPSMOSS/ADDID | QMEL | /SAPSMOSS/ADDID | /SAPSMOSS/ADDID | R3ADDID |
| /SAPSMOSS/ADDREL | * |  | /SAPSMOSS/ADDRL | MANDT |
| /SAPSMOSS/ADDREL | QMEL | /SAPSMOSS/ADDREL | /SAPSMOSS/ADDRL | R3ADDREL |
| /SAPSMOSS/DBSYS | SYST | MANDT | /SAPSMOSS/DBSY | MANDT |
| /SAPSMOSS/DBSYS | QMEL | /SAPSMOSS/DBSYS | /SAPSMOSS/DBSY | DBSYS |
| /SAPSMOSS/FRONT | SYST | MANDT | /SAPSMOSS/FRNT | MANDT |
| /SAPSMOSS/FRONT | QMEL | /SAPSMOSS/FRONT | /SAPSMOSS/FRNT | FRONTEND |
| /SAPSMOSS/INSTN | SYST | MANDT | /SAPSMOSS/INSTN | MANDT |
| /SAPSMOSS/INSTN | QMEL | /SAPSMOSS/INSTN | /SAPSMOSS/INSTN | R3INSTN |
| /SAPSMOSS/OSSYS | QMEL | /SAPSMOSS/OSSYS | /SAPSMOSS/OSYS | OSSYS |
| /SAPSMOSS/OSSYS | SYST | MANDT | /SAPSMOSS/OSYS | MANDT |
| /SAPSMOSS/REL | SYST | MANDT | /SAPSMOSS/REL | MANDT |
| /SAPSMOSS/REL | QMEL | /SAPSMOSS/REL | /SAPSMOSS/REL | R3REL |
| /SAPSMOSS/STATUS | QMEL | /SAPSMOSS/STATUS | /SAPSMOSS/STAT | STATUS |
| /SAPSMOSS/SYSTYP | QMEL | /SAPSMOSS/SYSTYP | /SAPSMOSS/SYST | R3SYSTYPE |
| /SAPSMOSS/SYSTYP | SYST | MANDT | /SAPSMOSS/SYST | MANDT |
| ARBPL | QMEL | MANDT | CRID | MANDT |
| ARBPL | QMEL | CROBJTY | CRID | OBJTY |
| ARBPL | QMEL | ARBPL | CRID | OBJID |
| ARBPLWERK | QMEL | MANDT | T001W | MANDT |
| ARBPLWERK | QMEL | ARBPLWERK | T001W | WERKS |
| ARTPR | QMEL | MANDT | T356A | MANDT |
| ARTPR | QMEL | ARTPR | T356A | ARTPR |
| AUFNR | QMEL | MANDT | AUFK | MANDT |
| AUFNR | QMEL | AUFNR | AUFK | AUFNR |
| AUSWIRK | QMEL | MANDT | TQ81 | MANDT |
| AUSWIRK | QMEL | AUSWIRK | TQ81 | AUSWIRK |
| BKGRP | QMEL | MANDT | T024 | MANDT |
| BKGRP | QMEL | BKGRP | T024 | EKGRP |
| CHARG | QMEL | CHARG | MCH1 | CHARG |
| CHARG | QMEL | MANDT | MCH1 | MANDT |
| CHARG | QMEL | MATNR | MCH1 | MATNR |
| COAUFNR | QMEL | MANDT | AUFK | MANDT |
| COAUFNR | QMEL | COAUFNR | AUFK | AUFNR |
| EBELN | QMEL | EBELN | EKKO | EBELN |
| EBELN | QMEL | MANDT | EKKO | MANDT |
| EBELP | QMEL | MANDT | EKPO | MANDT |
| EBELP | QMEL | EBELN | EKPO | EBELN |
| EBELP | QMEL | EBELP | EKPO | EBELP |
| EKORG | QMEL | MANDT | T024E | MANDT |
| EKORG | QMEL | EKORG | T024E | EKORG |
| EMATNR | QMEL | EMATNR | MARA | MATNR |
| EMATNR | QMEL | MANDT | MARA | MANDT |
| FEART | QMEL | MANDT | TQ86 | MANDT |
| FEART | QMEL | FEART | TQ86 | FEART |
| FERTAUFNR | QMEL | FERTAUFNR | AUFK | AUFNR |
| FERTAUFNR | QMEL | MANDT | AUFK | MANDT |
| HERSTELLER | QMEL | MANDT | LFA1 | MANDT |
| HERSTELLER | QMEL | HERSTELLER | LFA1 | LIFNR |
| KUNUM | QMEL | KUNUM | KNA1 | KUNNR |
| KUNUM | QMEL | MANDT | KNA1 | MANDT |
| LGORTCHARG | QMEL | MANDT | T001L | MANDT |
| LGORTCHARG | QMEL | MAWERK | T001L | WERKS |
| LGORTCHARG | QMEL | LGORTCHARG | T001L | LGORT |
| LGORTVORG | QMEL | MANDT | T001L | MANDT |
| LGORTVORG | QMEL | MAWERK | T001L | WERKS |
| LGORTVORG | QMEL | LGORTVORG | T001L | LGORT |
| LIFNUM | QMEL | MANDT | LFA1 | MANDT |
| LIFNUM | QMEL | LIFNUM | LFA1 | LIFNR |
| LS_KDAUF | QMEL | MANDT | VBUK | MANDT |
| LS_KDAUF | QMEL | LS_KDAUF | VBUK | VBELN |
| LS_KDPOS | QMEL | MANDT | VBUP | MANDT |
| LS_KDPOS | QMEL | LS_KDAUF | VBUP | VBELN |
| LS_KDPOS | QMEL | LS_KDPOS | VBUP | POSNR |
| LS_POSNR | QMEL | LS_VBELN | VBUP | VBELN |
| LS_POSNR | QMEL | LS_POSNR | VBUP | POSNR |
| LS_POSNR | QMEL | MANDT | VBUP | MANDT |
| LS_VBELN | QMEL | MANDT | VBUK | MANDT |
| LS_VBELN | QMEL | LS_VBELN | VBUK | VBELN |
| MANDT | QMEL | MANDT | T000 | MANDT |
| MATKL | QMEL | MANDT | T023 | MANDT |
| MATKL | QMEL | MATKL | T023 | MATKL |
| MATNR | QMEL | MANDT | MARA | MANDT |
| MATNR | QMEL | MATNR | MARA | MATNR |
| MAWERK | QMEL | MANDT | T001W | MANDT |
| MAWERK | QMEL | MAWERK | T001W | WERKS |
| MGEIN | QMEL | MANDT | T006 | MANDT |
| MGEIN | QMEL | MGEIN | T006 | MSEHI |
| OBJNR | QMEL | MANDT | ONR00 | MANDT |
| OBJNR | QMEL | OBJNR | ONR00 | OBJNR |
| OBJNR_REAL | QMEL | OBJNR_REAL | ONR00 | OBJNR |
| OBJNR_REAL | QMEL | MANDT | ONR00 | MANDT |
| OBJNR_STAT | QMEL | MANDT | ONR00 | MANDT |
| OBJNR_STAT | QMEL | OBJNR_STAT | ONR00 | OBJNR |
| PRDHA | QMEL | PRDHA | T179 | PRODH |
| PRDHA | QMEL | MANDT | T179 | MANDT |
| PRIOK | QMEL | PRIOK | T356 | PRIOK |
| PRIOK | QMEL | MANDT | T356 | MANDT |
| PRIOK | QMEL | ARTPR | T356 | ARTPR |
| PRUEFLOS | QMEL | MANDT | QALS | MANDANT |
| PRUEFLOS | QMEL | PRUEFLOS | QALS | PRUEFLOS |
| QMART | QMEL | MANDT | TQ80 | MANDT |
| QMART | QMEL | QMART | TQ80 | QMART |
| QMGRP | QMEL | MANDT | QPGR | MANDT |
| QMGRP | QMEL | QMKAT | QPGR | KATALOGART |
| QMGRP | QMEL | QMGRP | QPGR | CODEGRUPPE |
| QMKAT | QMEL | QMKAT | TQ15 | KATALOGART |
| QMKAT | QMEL | MANDT | TQ15 | MANDT |
| QWRNUM | QMEL | MANDT | QMEL | MANDT |
| QWRNUM | QMEL | QWRNUM | QMEL | QMNUM |
| RBNR | QMEL | MANDT | T352B | MANDT |
| RBNR | QMEL | RBNR | T352B | RBNR |
| RM_MATNR | QMEL | MANDT | MKAL | MANDT |
| RM_MATNR | QMEL | RM_MATNR | MKAL | MATNR |
| RM_MATNR | QMEL | RM_WERKS | MKAL | WERKS |
| RM_MATNR | QMEL | VERID | MKAL | VERID |
| RM_WERKS | QMEL | MANDT | MKAL | MANDT |
| RM_WERKS | QMEL | RM_MATNR | MKAL | MATNR |
| RM_WERKS | QMEL | RM_WERKS | MKAL | WERKS |
| RM_WERKS | QMEL | VERID | MKAL | VERID |
| SA_AUFNR | QMEL | SA_AUFNR | SAFK | AUFNR |
| SA_AUFNR | QMEL | MANDT | SAFK | MANDT |
| SPART | QMEL | SPART | TSPA | SPART |
| SPART | QMEL | MANDT | TSPA | MANDT |
| TEILEV | QMEL | MANDT | TQ81V | MANDT |
| TEILEV | QMEL | TEILEV | TQ81V | TEILEV |
| TSEGTP | QMEL | MANDT | TTSEGTPLH | CLIENT |
| TSEGTP | QMEL | TSEGTP | TTSEGTPLH | TEPL |
| TZONSO | QMEL | MANDT | TTZZ | CLIENT |
| TZONSO | QMEL | TZONSO | TTZZ | TZONE |
| VBELN | QMEL | VBELN | VBUK | VBELN |
| VBELN | QMEL | MANDT | VBUK | MANDT |
| VERID | QMEL | RM_WERKS | MKAL | WERKS |
| VERID | QMEL | VERID | MKAL | VERID |
| VERID | QMEL | MANDT | MKAL | MANDT |
| VERID | QMEL | RM_MATNR | MKAL | MATNR |
| VKBUR | QMEL | SPART | TVKBZ | SPART |
| VKBUR | QMEL | VKBUR | TVKBZ | VKBUR |
| VKBUR | QMEL | MANDT | TVKBZ | MANDT |
| VKBUR | QMEL | VKORG | TVKBZ | VKORG |
| VKBUR | QMEL | VTWEG | TVKBZ | VTWEG |
| VKGRP | QMEL | VKBUR | TVBVK | VKBUR |
| VKGRP | QMEL | VKGRP | TVBVK | VKGRP |
| VKGRP | QMEL | MANDT | TVBVK | MANDT |
| VKORG | QMEL | MANDT | TVKO | MANDT |
| VKORG | QMEL | VKORG | TVKO | VKORG |
| VTWEG | QMEL | VTWEG | TVTW | VTWEG |
| VTWEG | QMEL | MANDT | TVTW | MANDT |
| WAERS | QMEL | MANDT | TCURC | MANDT |
| WAERS | QMEL | WAERS | TCURC | WAERS |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/qmel.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
