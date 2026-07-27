---
table_name: QAMR
module: QM
short_description: "Characteristic results during inspection processing"
source_url: https://leanx.eu/en/sap/table/qamr.html
scraped_date: 2026-07-27
field_count: 85
key_field_count: 4
fk_relationship_count: 19
---

# QAMR — Characteristic results during inspection processing

## Overview
QAMR (Characteristic results during inspection processing) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link QAMR to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDANT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| PRUEFLOS | Y | QPLOS | QALS | NUMC | 12 | 0 | Inspection Lot Number |
| VORGLFNR | Y | QLFNKN |  | NUMC | 8 | 0 | Current Node Number from Order Counter APLZL |
| MERKNR | Y | QMERKNRP |  | NUMC | 4 | 0 | Inspection Characteristic Number |
| SATZSTATUS |  | QBEASTATUS | TQ76 | CHAR | 1 | 0 | Results Record Status |
| ATTRIBUT |  | QATTRIBUT |  | CHAR | 1 | 0 | Attribute of the Results Record (Valid, Invalid,...) |
| QERGDATH |  | QERGDATH | TQ73 | CHAR | 2 | 0 | Origin of Results Data |
| ERSTELLER |  | QERSTELLER |  | CHAR | 12 | 0 | Name of User Who Created the Data Record |
| ERSTELLDAT |  | QDATUMERST |  | DATS | 8 | 0 | Date on Which the Data Record Was Created |
| AENDERER |  | QAENDERER |  | CHAR | 12 | 0 | Name of User who Most Recently Changed the Data Record |
| AENDERDAT |  | QDATUMAEND |  | DATS | 8 | 0 | Date on Which Data Record Was Changed |
| DBEWERTG |  | QDBEWERTG |  | CHAR | 1 | 0 | Valuation of the Characteristic for Dynamic Modification |
| MBEWERTG |  | QMBEWERTG |  | CHAR | 1 | 0 | Inspection Result Valuation |
| PRUEFER |  | QPRUEFER |  | CHAR | 12 | 0 | Name of the Inspector |
| PRUEFDATUV |  | QPRUEFDATV |  | DATS | 8 | 0 | Inspection Start Date |
| PRUEFDATUB |  | QPRUEFDATB |  | DATS | 8 | 0 | End Date of the Inspection |
| PRUEFZEITV |  | QPRUEFZTV |  | TIMS | 6 | 0 | Starting Time of the Inspection |
| PRUEFZEITB |  | QPRUEFZTB |  | TIMS | 6 | 0 | End Time of the Inspection |
| PRUEFBEMKT |  | QKURZTEXT |  | CHAR | 40 | 0 | Short Text |
| PRLTEXTKZ |  | QLTEXTKZ |  | CHAR | 1 | 0 | Inspection Characteristic Long Text Exists |
| LTEXTSPR |  | SPRAS | T002 | LANG | 1 | 0 | Language Key |
| ISTSTPANZ |  | QANZSTIPRO |  | INT2 | 5 | 0 | Number of Partial Samples for the Characteristic |
| ISTSTPUMF |  | QISTSTPUMF |  | INT4 | 10 | 0 | Number of Recorded Sample Units |
| ANZFEHLEH |  | QANZFEHEH4 |  | INT4 | 10 | 0 | Number of Nonconforming Sample Units |
| ANTEILNI |  | QNIANTEIL |  | CHAR | 1 | 0 | Not Initialized for Fraction |
| ANTEIL |  | QANTEIL |  | FLTP | 16 | 16 | Estimated Fraction of Nonconforming Sample Units |
| ANZFEHLER |  | QANZFEHL4 |  | INT4 | 10 | 0 | Number of Defects Found |
| ANZWERTO |  | QANZWERTO4 |  | INT4 | 10 | 0 | Number of Measured Values Above the Tolerance Range |
| ANZWERTU |  | QANZWERTU4 |  | INT4 | 10 | 0 | Number of Measured Values Below the Tolerance Range |
| ANZWERTG |  | QANZWERTG4 |  | INT4 | 10 | 0 | Number of Inspected Sample Units |
| MAXWERTNI |  | QNINITIAL |  | CHAR | 1 | 0 | Value Not Initial if Set |
| MEDIANNI |  | QNINITIAL |  | CHAR | 1 | 0 | Value Not Initial if Set |
| MINWERTNI |  | QNINITIAL |  | CHAR | 1 | 0 | Value Not Initial if Set |
| MITTELWNI |  | QNINITIAL |  | CHAR | 1 | 0 | Value Not Initial if Set |
| VARIANZNI |  | QNINITIAL |  | CHAR | 1 | 0 | Value Not Initial if Set |
| MOMENT3NI |  | QNINITIAL |  | CHAR | 1 | 0 | Value Not Initial if Set |
| MOMENT4NI |  | QNINITIAL |  | CHAR | 1 | 0 | Value Not Initial if Set |
| ANTEILONI |  | QNINITIAL |  | CHAR | 1 | 0 | Value Not Initial if Set |
| ANTEILUNI |  | QNINITIAL |  | CHAR | 1 | 0 | Value Not Initial if Set |
| MAXWERT |  | QMAXWERT |  | FLTP | 16 | 16 | Maximum Value of the Valid Measured Values |
| MEDIANWERT |  | QMEDIANWRT |  | FLTP | 16 | 16 | Median of Valid Measured Values |
| MINWERT |  | QMINWERT |  | FLTP | 16 | 16 | Minimum Value of the Valid Measured Values |
| MITTELWERT |  | QMITTELWRT |  | FLTP | 16 | 16 | Arithmetic Mean of Valid Measured Values |
| VARIANZ |  | QVARIANZ |  | FLTP | 16 | 16 | Dispersion (Variance) of Valid Measured Values |
| MOMENT3 |  | QMOMENT3 |  | FLTP | 16 | 16 | Third Central Moment of Valid Measured Values |
| MOMENT4 |  | QMOMENT4 |  | FLTP | 16 | 16 | Fourth Central Moment of Valid Measured Values |
| ANTEILO |  | QANTEILO |  | FLTP | 16 | 16 | Estimated Fraction Above the Tolerance Range |
| ANTEILU |  | QANTEILU |  | FLTP | 16 | 16 | Estimated Fraction Below the Tolerance Range |
| GUELSTPANZ |  | QGUELSTPAN |  | INT2 | 5 | 0 | Number of Valid Partial Samples |
| IVARIANZNI |  | QNINITIAL |  | CHAR | 1 | 0 | Value Not Initial if Set |
| IVARIANZ |  | QIVARIANZ |  | FLTP | 16 | 16 | Internal Dispersion of Valid Measured Values |
| KATALGART1 |  | QKATAUSW | TQ15 | CHAR | 1 | 0 | Catalog Type of Assigned Code Group or Selected Set |
| GRUPPE1 |  | QCODEGRP |  | CHAR | 8 | 0 | Code Group |
| CODE1 |  | QCODE |  | CHAR | 4 | 0 | Code |
| VERSION1 |  | QVERSNR |  | CHAR | 6 | 0 | Version Number |
| KATALGART2 |  | QKATAUSW | TQ15 | CHAR | 1 | 0 | Catalog Type of Assigned Code Group or Selected Set |
| GRUPPE2 |  | QCODEGRP |  | CHAR | 8 | 0 | Code Group |
| CODE2 |  | QCODE |  | CHAR | 4 | 0 | Code |
| VERSION2 |  | QVERSNR |  | CHAR | 6 | 0 | Version Number |
| KATALGART3 |  | QKATAUSW | TQ15 | CHAR | 1 | 0 | Catalog Type of Assigned Code Group or Selected Set |
| GRUPPE3 |  | QCODEGRP |  | CHAR | 8 | 0 | Code Group |
| CODE3 |  | QCODE |  | CHAR | 4 | 0 | Code |
| VERSION3 |  | QVERSNR |  | CHAR | 6 | 0 | Version Number |
| KATALGART4 |  | QKATAUSW | TQ15 | CHAR | 1 | 0 | Catalog Type of Assigned Code Group or Selected Set |
| GRUPPE4 |  | QCODEGRP |  | CHAR | 8 | 0 | Code Group |
| CODE4 |  | QCODE |  | CHAR | 4 | 0 | Code |
| VERSION4 |  | QVERSNR |  | CHAR | 6 | 0 | Version Number |
| KATALGART5 |  | QKATAUSW | TQ15 | CHAR | 1 | 0 | Catalog Type of Assigned Code Group or Selected Set |
| GRUPPE5 |  | QCODEGRP |  | CHAR | 8 | 0 | Code Group |
| CODE5 |  | QCODE |  | CHAR | 4 | 0 | Code |
| VERSION5 |  | QVERSNR |  | CHAR | 6 | 0 | Version Number |
| FEHLKLAS |  | QFEHLKLAS | TQ17 | CHAR | 2 | 0 | Defect Class |
| SENDEFLAG |  | QSENDEFLAG |  | CHAR | 1 | 0 | Characteristic Result Confirmation from Control Station |
| MASCHINE |  | QMASCHINE |  | CHAR | 18 | 0 | General Information |
| POSITION |  | QPRPOS |  | NUMC | 4 | 0 | Test Position |
| AENDBELEG |  | QKZAENBEL |  | CHAR | 1 | 0 | Create Change Documents During Results Recording |
| KZBEWERTG |  | QKZBEWERTG |  | CHAR | 1 | 0 | Valuation Copied or Forced |
| ZEITERSTL |  | QZEITERSTL |  | TIMS | 6 | 0 | Time at which data record was created |
| ZEITAEND |  | QZEITAEND |  | TIMS | 6 | 0 | Time at which data record was last changed |
| KZVERDICHT |  | QVERDICHTG |  | CHAR | 1 | 0 | Reduced No. of Samples for Characteristic Summarization |
| ORIGINAL_INPUT |  | QORIGINAL_INPUT |  | CHAR | 25 | 0 | Original Value Before Input Processing |
| DIFF_DEC_PLACES |  | QDIFF_DEC_PLACES |  | INT2 | 5 | 0 | Different Number of Decimal Places |
| INPPROC_READY |  | QINPPROC_READY |  | CHAR | 1 | 0 | Input Processing Successfully Completed |
| SIGN_ID |  | SIGN_GUID_22_CHG |  | CHAR | 22 | 0 | Digital Signature for Process |
| SIGN_STATE |  | SIGN_STATE |  | CHAR | 1 | 0 | Status of Signature Process |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| FEHLKLAS | QAMR | MANDANT | TQ17 | MANDT |
| FEHLKLAS | QAMR | FEHLKLAS | TQ17 | FEHLKLASSE |
| KATALGART1 | QAMR | MANDANT | TQ15 | MANDT |
| KATALGART1 | QAMR | KATALGART1 | TQ15 | KATALOGART |
| KATALGART2 | QAMR | MANDANT | TQ15 | MANDT |
| KATALGART2 | QAMR | KATALGART2 | TQ15 | KATALOGART |
| KATALGART3 | QAMR | MANDANT | TQ15 | MANDT |
| KATALGART3 | QAMR | KATALGART3 | TQ15 | KATALOGART |
| KATALGART4 | QAMR | KATALGART4 | TQ15 | KATALOGART |
| KATALGART4 | QAMR | MANDANT | TQ15 | MANDT |
| KATALGART5 | QAMR | MANDANT | TQ15 | MANDT |
| KATALGART5 | QAMR | KATALGART5 | TQ15 | KATALOGART |
| LTEXTSPR | QAMR | LTEXTSPR | T002 | SPRAS |
| MANDANT | QAMR | MANDANT | T000 | MANDT |
| PRUEFLOS | QAMR | MANDANT | QALS | MANDANT |
| PRUEFLOS | QAMR | PRUEFLOS | QALS | PRUEFLOS |
| QERGDATH | QAMR | MANDANT | TQ73 | MANDT |
| QERGDATH | QAMR | QERGDATH | TQ73 | QERGDATH |
| SATZSTATUS | QAMR | SATZSTATUS | TQ76 | STATUS |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/qamr.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
