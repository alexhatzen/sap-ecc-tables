---
table_name: QMFE
module: PM
short_description: "Quality notification - items"
source_url: https://leanx.eu/en/sap/table/qmfe.html
scraped_date: 2026-07-27
field_count: 57
key_field_count: 3
fk_relationship_count: 57
---

# QMFE — Quality notification - items

## Overview
QMFE (Quality notification - items) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link QMFE to other SAP tables.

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
| ARBPL | QMFE | MANDT | CRID | MANDT |
| ARBPL | QMFE | CROBJTY | CRID | OBJTY |
| ARBPL | QMFE | ARBPL | CRID | OBJID |
| ARBPLWERK | QMFE | MANDT | T001W | MANDT |
| ARBPLWERK | QMFE | ARBPLWERK | T001W | WERKS |
| BAUTL | QMFE | MANDT | MARA | MANDT |
| BAUTL | QMFE | BAUTL | MARA | MATNR |
| EKORG | QMFE | EKORG | T024E | EKORG |
| EKORG | QMFE | MANDT | T024E | MANDT |
| FCOAUFNR | QMFE | MANDT | AUFK | MANDT |
| FCOAUFNR | QMFE | FCOAUFNR | AUFK | AUFNR |
| FEART | QMFE | MANDT | TQ86 | MANDT |
| FEART | QMFE | FEART | TQ86 | FEART |
| FEGRP | QMFE | FEGRP | QPGR | CODEGRUPPE |
| FEGRP | QMFE | MANDT | QPGR | MANDT |
| FEGRP | QMFE | FEKAT | QPGR | KATALOGART |
| FEKAT | QMFE | MANDT | TQ15 | MANDT |
| FEKAT | QMFE | FEKAT | TQ15 | KATALOGART |
| FEQKLAS | QMFE | FEQKLAS | TQ17 | FEHLKLASSE |
| FEQKLAS | QMFE | MANDT | TQ17 | MANDT |
| FMGEIN | QMFE | MANDT | T006 | MANDT |
| FMGEIN | QMFE | FMGEIN | T006 | MSEHI |
| INFNR | QMFE | MANDT | EINA | MANDT |
| INFNR | QMFE | INFNR | EINA | INFNR |
| KOSTL | QMFE | KOSTL | CSKS | KOSTL |
| KOSTL | * |  | CSKS | DATBI |
| KOSTL | QMFE | MANDT | CSKS | MANDT |
| KOSTL | ILOA | KOKRS | CSKS | KOKRS |
| LSTAR | * |  | CSLA | DATBI |
| LSTAR | QMFE | MANDT | CSLA | MANDT |
| LSTAR | ILOA | KOKRS | CSLA | KOKRS |
| LSTAR | QMFE | LSTAR | CSLA | LSTAR |
| MANDT | QMFE | MANDT | T000 | MANDT |
| MATNR | QMFE | MATNR | MARA | MATNR |
| MATNR | QMFE | MANDT | MARA | MANDT |
| OTGRP | QMFE | MANDT | QPGR | MANDT |
| OTGRP | QMFE | OTKAT | QPGR | KATALOGART |
| OTGRP | QMFE | OTGRP | QPGR | CODEGRUPPE |
| OTKAT | QMFE | MANDT | TQ15 | MANDT |
| OTKAT | QMFE | OTKAT | TQ15 | KATALOGART |
| PHYNR | QMFE | MANDT | QPRS | MANDT |
| PHYNR | QMFE | PHYNR | QPRS | PHYNR |
| PROBENR | QMFE | PROBENR | QASV | PROBENR |
| PROBENR | QMFE | MANDT | QASV | MANDANT |
| PROBENR | QMEL | PRUEFLOS | QASV | PRUEFLOS |
| PROBENR | QMEL | VORGLFNR | QASV | VORGLFNR |
| PROBENR | QMFE | MERKNR | QASV | MERKNR |
| PRZNR | QMFE | MANDT | CBPR | MANDT |
| PRZNR | ILOA | KOKRS | CBPR | KOKRS |
| PRZNR | QMFE | PRZNR | CBPR | PRZNR |
| PRZNR | * |  | CBPR | DATBI |
| QMNUM | QMFE | MANDT | QMEL | MANDT |
| QMNUM | QMFE | QMNUM | QMEL | QMNUM |
| UNITFLBEW | QMFE | MANDT | T006 | MANDT |
| UNITFLBEW | QMFE | UNITFLBEW | T006 | MSEHI |
| WERKS | QMFE | MANDT | T001W | MANDT |
| WERKS | QMFE | WERKS | T001W | WERKS |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/qmfe.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
