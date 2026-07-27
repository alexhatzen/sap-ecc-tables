---
table_name: VIQMFE
module: PM
short_description: "Generierte Tabelle zu einem View"
source_url: https://leanx.eu/en/sap/table/viqmfe.html
scraped_date: 2026-07-27
field_count: 57
key_field_count: 3
fk_relationship_count: 57
---

# VIQMFE — Generierte Tabelle zu einem View

## Overview
VIQMFE (Generierte Tabelle zu einem View) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link VIQMFE to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| QMNUM | Y | QMNUM | QMEL | CHAR | 12 | 0 | Notification No |
| FENUM | Y | FELFD |  | NUMC | 4 | 0 | Item Number in Item Record |
| ERNAM |  | ERNAM |  | CHAR | 12 | 0 | Name of Person who Created the Object |
| ERDAT |  | ERDAT |  | DATS | 8 | 0 | Date on Which Record Was Created |
| AENAM |  | AENAM |  | CHAR | 12 | 0 | Name of Person Who Changed Object |
| AEDAT |  | AEDAT |  | DATS | 8 | 0 | Changed On |
| FETXT |  | FETXT |  | CHAR | 40 | 0 | Notification Item Short Text |
| FEKAT |  | FEKAT | TQ15 | CHAR | 1 | 0 | Catalog Type - Problems/Defects |
| FEGRP |  | FEGRP | QPGR | CHAR | 8 | 0 | Code Group - Problem |
| FECOD |  | FECOD |  | CHAR | 4 | 0 | Problem or Damage Code |
| FEVER |  | QVERSNR |  | CHAR | 6 | 0 | Version Number |
| OTKAT |  | OTKAT | TQ15 | CHAR | 1 | 0 | Catalog Type - Object Parts |
| OTGRP |  | OTGRP | QPGR | CHAR | 8 | 0 | Code Group - Object Parts |
| OTEIL |  | OTEIL |  | CHAR | 4 | 0 | Part of Object |
| OTVER |  | QVERSNR |  | CHAR | 6 | 0 | Version Number |
| BAUTL |  | BAUTL | MARA | CHAR | 18 | 0 | Assembly |
| EBORT |  | EBORT |  | CHAR | 20 | 0 | Installation Point for Subitem |
| INDTX |  | INDLTX |  | CHAR | 1 | 0 | Object Long Text Available |
| KZMLA |  | KZMLA |  | CHAR | 1 | 0 | Primary language indicator for text segment |
| ERZEIT |  | ERZEIT |  | TIMS | 6 | 0 | Time, at Which Record Was Added |
| AEZEIT |  | AEZEIT |  | TIMS | 6 | 0 | Time of Change |
| KZORG |  | KZORG |  | CHAR | 1 | 0 | Originating Defect |
| WDFEH |  | WDFEH |  | CHAR | 1 | 0 | Repetitive Defect |
| FEQKLAS |  | QFEHLKLAS | TQ17 | CHAR | 2 | 0 | Defect Class |
| FCOAUFNR |  | QCOAUFNR | AUFK | CHAR | 12 | 0 | Order Number (CO Order) for Item |
| FMGFRD |  | QMGFRD |  | QUAN | 13 | 3 | Defective Quantity for Item (External) |
| FMGEIG |  | QMGEIG |  | QUAN | 13 | 3 | Defective Quantity for Item (Internal) |
| FMGEIN |  | QMGEIN | T006 | UNIT | 3 | 0 | Unit of Measure for Item |
| ANZFEHLER |  | QANZFEHL4 |  | INT4 | 10 | 0 | Number of Defects Found |
| FEHLBEW |  | QFEHLBEW |  | FLTP | 16 | 16 | Defect Valuation |
| UNITFLBEW |  | QUNITFLBEW | T006 | UNIT | 3 | 0 | Unit for Defect Valuation |
| FEART |  | QFEART | TQ86 | CHAR | 8 | 0 | Report Type for Defects Recording |
| PNLKN |  | QLFNKN |  | NUMC | 8 | 0 | Current Node Number from Order Counter APLZL |
| MERKNR |  | QMERKNRP |  | NUMC | 4 | 0 | Inspection Characteristic Number |
| PROBENR |  | QPROBENR | QASV | NUMC | 6 | 0 | Sample Number |
| PHYNR |  | QPHYSPRNR | QPRS | CHAR | 12 | 0 | Physical Sample Number |
| PRUEFLINR |  | QPRUEFLINR |  | CHAR | 18 | 0 | Single-Unit Number for the Unit to Be Inspected |
| CROBJTY |  | CR_OBJTY |  | CHAR | 2 | 0 | Object types of the CIM resource |
| ARBPL |  | LGWID | CRID | NUMC | 8 | 0 | Object ID of the Work Center |
| ARBPLWERK |  | QARBPWERKS | T001W | CHAR | 4 | 0 | Plant for Work Center |
| FENUMORG |  | QFENUMORG |  | NUMC | 4 | 0 | Number of Original Item to Which Reference Is Made |
| KZSYSFE |  | QKZSYSFE |  | CHAR | 1 | 0 | Systematic Defect |
| KZLOESCH |  | KZLOESCH |  | CHAR | 1 | 0 | Delete Data Record |
| POSNR |  | QLFDPOS |  | NUMC | 4 | 0 | Sort Number for Item |
| HERPOS |  | QMFEHERK |  | CHAR | 1 | 0 | Origin of Item Record |
| AUTKZ |  | QAUTKZ |  | CHAR | 1 | 0 | Data Record Created with Function 'Create with Copy Model' |
| MATNR |  | MATNR | MARA | CHAR | 18 | 0 | Material Number |
| WERKS |  | WERKS_D | T001W | CHAR | 4 | 0 | Plant |
| EKORG |  | EKORG | T024E | CHAR | 4 | 0 | Purchasing Organization |
| INFNR |  | INFNR | EINA | CHAR | 10 | 0 | Number of Purchasing Info Record |
| KOSTL |  | KOSTL | CSKS | CHAR | 10 | 0 | Cost Center |
| LSTAR |  | LSTAR | CSLA | CHAR | 6 | 0 | Activity Type |
| PRZNR |  | CO_PRZNR | CBPR | CHAR | 12 | 0 | Business Process |
| MENGE |  | QMGPOS |  | QUAN | 13 | 3 | Defective Quantity for Item (Internal) |
| EQUNR |  | EQUNR |  | CHAR | 18 | 0 | Equipment Number |
| TPLNR |  | TPLNR |  | CHAR | 30 | 0 | Functional Location |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| ARBPL | VIQMFE | MANDT | CRID | MANDT |
| ARBPL | VIQMFE | CROBJTY | CRID | OBJTY |
| ARBPL | VIQMFE | ARBPL | CRID | OBJID |
| ARBPLWERK | VIQMFE | MANDT | T001W | MANDT |
| ARBPLWERK | VIQMFE | ARBPLWERK | T001W | WERKS |
| BAUTL | VIQMFE | MANDT | MARA | MANDT |
| BAUTL | VIQMFE | BAUTL | MARA | MATNR |
| EKORG | VIQMFE | EKORG | T024E | EKORG |
| EKORG | VIQMFE | MANDT | T024E | MANDT |
| FCOAUFNR | VIQMFE | MANDT | AUFK | MANDT |
| FCOAUFNR | VIQMFE | FCOAUFNR | AUFK | AUFNR |
| FEART | VIQMFE | MANDT | TQ86 | MANDT |
| FEART | VIQMFE | FEART | TQ86 | FEART |
| FEGRP | VIQMFE | FEGRP | QPGR | CODEGRUPPE |
| FEGRP | VIQMFE | MANDT | QPGR | MANDT |
| FEGRP | VIQMFE | FEKAT | QPGR | KATALOGART |
| FEKAT | VIQMFE | MANDT | TQ15 | MANDT |
| FEKAT | VIQMFE | FEKAT | TQ15 | KATALOGART |
| FEQKLAS | VIQMFE | FEQKLAS | TQ17 | FEHLKLASSE |
| FEQKLAS | VIQMFE | MANDT | TQ17 | MANDT |
| FMGEIN | VIQMFE | MANDT | T006 | MANDT |
| FMGEIN | VIQMFE | FMGEIN | T006 | MSEHI |
| INFNR | VIQMFE | MANDT | EINA | MANDT |
| INFNR | VIQMFE | INFNR | EINA | INFNR |
| KOSTL | VIQMFE | KOSTL | CSKS | KOSTL |
| KOSTL | * |  | CSKS | DATBI |
| KOSTL | VIQMFE | MANDT | CSKS | MANDT |
| KOSTL | ILOA | KOKRS | CSKS | KOKRS |
| LSTAR | * |  | CSLA | DATBI |
| LSTAR | VIQMFE | MANDT | CSLA | MANDT |
| LSTAR | ILOA | KOKRS | CSLA | KOKRS |
| LSTAR | VIQMFE | LSTAR | CSLA | LSTAR |
| MANDT | VIQMFE | MANDT | T000 | MANDT |
| MATNR | VIQMFE | MATNR | MARA | MATNR |
| MATNR | VIQMFE | MANDT | MARA | MANDT |
| OTGRP | VIQMFE | MANDT | QPGR | MANDT |
| OTGRP | VIQMFE | OTKAT | QPGR | KATALOGART |
| OTGRP | VIQMFE | OTGRP | QPGR | CODEGRUPPE |
| OTKAT | VIQMFE | MANDT | TQ15 | MANDT |
| OTKAT | VIQMFE | OTKAT | TQ15 | KATALOGART |
| PHYNR | VIQMFE | MANDT | QPRS | MANDT |
| PHYNR | VIQMFE | PHYNR | QPRS | PHYNR |
| PROBENR | VIQMFE | PROBENR | QASV | PROBENR |
| PROBENR | VIQMFE | MANDT | QASV | MANDANT |
| PROBENR | QMEL | PRUEFLOS | QASV | PRUEFLOS |
| PROBENR | QMEL | VORGLFNR | QASV | VORGLFNR |
| PROBENR | VIQMFE | MERKNR | QASV | MERKNR |
| PRZNR | VIQMFE | MANDT | CBPR | MANDT |
| PRZNR | ILOA | KOKRS | CBPR | KOKRS |
| PRZNR | VIQMFE | PRZNR | CBPR | PRZNR |
| PRZNR | * |  | CBPR | DATBI |
| QMNUM | VIQMFE | MANDT | QMEL | MANDT |
| QMNUM | VIQMFE | QMNUM | QMEL | QMNUM |
| UNITFLBEW | VIQMFE | MANDT | T006 | MANDT |
| UNITFLBEW | VIQMFE | UNITFLBEW | T006 | MSEHI |
| WERKS | VIQMFE | MANDT | T001W | MANDT |
| WERKS | VIQMFE | WERKS | T001W | WERKS |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/viqmfe.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
