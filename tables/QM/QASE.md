---
table_name: QASE
module: QM
short_description: "Results table for the sample unit"
source_url: https://leanx.eu/en/sap/table/qase.html
scraped_date: 2026-07-27
field_count: 55
key_field_count: 5
fk_relationship_count: 24
---

# QASE — Results table for the sample unit

## Overview
QASE (Results table for the sample unit) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link QASE to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDANT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| PRUEFLOS | Y | QPLOS | QALS | NUMC | 12 | 0 | Inspection Lot Number |
| VORGLFNR | Y | QLFNKN |  | NUMC | 8 | 0 | Current Node Number from Order Counter APLZL |
| MERKNR | Y | QMERKNRP |  | NUMC | 4 | 0 | Inspection Characteristic Number |
| DETAILERG | Y | QDETAILERG |  | NUMC | 8 | 0 | Number of the Individual Result |
| ATTRIBUT |  | QATTRIBUT |  | CHAR | 1 | 0 | Attribute of the Results Record (Valid, Invalid,...) |
| ERSTELLER |  | QERSTELLER |  | CHAR | 12 | 0 | Name of User Who Created the Data Record |
| ERSTELLDAT |  | QDATUMERST |  | DATS | 8 | 0 | Date on Which the Data Record Was Created |
| AENDERER |  | QAENDERER |  | CHAR | 12 | 0 | Name of User who Most Recently Changed the Data Record |
| AENDERDAT |  | QDATUMAEND |  | DATS | 8 | 0 | Date on Which Data Record Was Changed |
| PROBENR |  | QPROBENR | QASV | NUMC | 6 | 0 | Sample Number |
| STUECKNR |  | QSTUECKNR |  | NUMC | 4 | 0 | Counter for Inspection Unit Number |
| PRUEFER |  | QPRUEFER |  | CHAR | 12 | 0 | Name of the Inspector |
| PRUEFDATUV |  | QPRUEFDATV |  | DATS | 8 | 0 | Inspection Start Date |
| PRUEFDATUB |  | QPRUEFDATB |  | DATS | 8 | 0 | End Date of the Inspection |
| PRUEFZEITV |  | QPRUEFZTV |  | TIMS | 6 | 0 | Starting Time of the Inspection |
| PRUEFZEITB |  | QPRUEFZTB |  | TIMS | 6 | 0 | End Time of the Inspection |
| PRUEFBEMKT |  | QKURZTEXT |  | CHAR | 40 | 0 | Short Text |
| PRLTEXTKZ |  | QLTEXTKZ |  | CHAR | 1 | 0 | Inspection Characteristic Long Text Exists |
| LTEXTSPR |  | SPRAS | T002 | LANG | 1 | 0 | Language Key |
| MESSWERTNI |  | QMESSWRTNI |  | CHAR | 1 | 0 | Measured Value is Not Initial |
| MESSWERT |  | QMESSWERT |  | FLTP | 16 | 16 | Measured Value for a Sample Unit |
| KATALGART1 |  | QKATART | TQ15 | CHAR | 1 | 0 | Catalog |
| GRUPPE1 |  | QCODEGRP |  | CHAR | 8 | 0 | Code Group |
| CODE1 |  | QCODE |  | CHAR | 4 | 0 | Code |
| VERSION1 |  | QVERSNR |  | CHAR | 6 | 0 | Version Number |
| KATALGART2 |  | QKATART | TQ15 | CHAR | 1 | 0 | Catalog |
| GRUPPE2 |  | QCODEGRP |  | CHAR | 8 | 0 | Code Group |
| CODE2 |  | QCODE |  | CHAR | 4 | 0 | Code |
| VERSION2 |  | QVERSNR |  | CHAR | 6 | 0 | Version Number |
| KATALGART3 |  | QKATART | TQ15 | CHAR | 1 | 0 | Catalog |
| GRUPPE3 |  | QCODEGRP |  | CHAR | 8 | 0 | Code Group |
| CODE3 |  | QCODE |  | CHAR | 4 | 0 | Code |
| VERSION3 |  | QVERSNR |  | CHAR | 6 | 0 | Version Number |
| KATALGART4 |  | QKATART | TQ15 | CHAR | 1 | 0 | Catalog |
| GRUPPE4 |  | QCODEGRP |  | CHAR | 8 | 0 | Code Group |
| CODE4 |  | QCODE |  | CHAR | 4 | 0 | Code |
| VERSION4 |  | QVERSNR |  | CHAR | 6 | 0 | Version Number |
| KATALGART5 |  | QKATART | TQ15 | CHAR | 1 | 0 | Catalog |
| GRUPVERS5 |  | QVERSNR |  | CHAR | 6 | 0 | Version Number |
| GRUPPE5 |  | QCODEGRP |  | CHAR | 8 | 0 | Code Group |
| CODE5 |  | QCODE |  | CHAR | 4 | 0 | Code |
| VERSION5 |  | QVERSNR |  | CHAR | 6 | 0 | Version Number |
| ANZFEHLER |  | QANZFEHL1 |  | INT1 | 3 | 0 | Number of Defects Found |
| FEHLKLAS |  | QFEHLKLAS | TQ17 | CHAR | 2 | 0 | Defect Class |
| MBEWERTG |  | QMBEWERTG |  | CHAR | 1 | 0 | Inspection Result Valuation |
| ESTUECKNR |  | QESTUECKNR | QAES | NUMC | 4 | 0 | Number of the Single Unit in the Inspection Lot |
| SERIALNR |  | QSERIALNR |  | CHAR | 18 | 0 | Single-Unit Number for the Unit to Be Inspected |
| MASCHINE |  | QMASCHINE |  | CHAR | 18 | 0 | General Information |
| POSITION |  | QPRPOS |  | NUMC | 4 | 0 | Test Position |
| ZEITERSTL |  | QZEITERSTL |  | TIMS | 6 | 0 | Time at which data record was created |
| ZEITAEND |  | QZEITAEND |  | TIMS | 6 | 0 | Time at which data record was last changed |
| ORIGINAL_INPUT |  | QORIGINAL_INPUT |  | CHAR | 25 | 0 | Original Value Before Input Processing |
| DIFF_DEC_PLACES |  | QDIFF_DEC_PLACES |  | INT2 | 5 | 0 | Different Number of Decimal Places |
| INPPROC_READY |  | QINPPROC_READY |  | CHAR | 1 | 0 | Input Processing Successfully Completed |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| ESTUECKNR | QASE | MANDANT | QAES | MANDANT |
| ESTUECKNR | QASE | PRUEFLOS | QAES | PRUEFLOS |
| ESTUECKNR | QASE | ESTUECKNR | QAES | ESTUECKNR |
| FEHLKLAS | QASE | MANDANT | TQ17 | MANDT |
| FEHLKLAS | QASE | FEHLKLAS | TQ17 | FEHLKLASSE |
| KATALGART1 | QASE | MANDANT | TQ15 | MANDT |
| KATALGART1 | QASE | KATALGART1 | TQ15 | KATALOGART |
| KATALGART2 | QASE | MANDANT | TQ15 | MANDT |
| KATALGART2 | QASE | KATALGART2 | TQ15 | KATALOGART |
| KATALGART3 | QASE | MANDANT | TQ15 | MANDT |
| KATALGART3 | QASE | KATALGART3 | TQ15 | KATALOGART |
| KATALGART4 | QASE | MANDANT | TQ15 | MANDT |
| KATALGART4 | QASE | KATALGART4 | TQ15 | KATALOGART |
| KATALGART5 | QASE | MANDANT | TQ15 | MANDT |
| KATALGART5 | QASE | KATALGART5 | TQ15 | KATALOGART |
| LTEXTSPR | QASE | LTEXTSPR | T002 | SPRAS |
| MANDANT | QASE | MANDANT | T000 | MANDT |
| PROBENR | QASE | PRUEFLOS | QASV | PRUEFLOS |
| PROBENR | QASE | VORGLFNR | QASV | VORGLFNR |
| PROBENR | QASE | MERKNR | QASV | MERKNR |
| PROBENR | QASE | PROBENR | QASV | PROBENR |
| PROBENR | QASE | MANDANT | QASV | MANDANT |
| PRUEFLOS | QASE | MANDANT | QALS | MANDANT |
| PRUEFLOS | QASE | PRUEFLOS | QALS | PRUEFLOS |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/qase.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
