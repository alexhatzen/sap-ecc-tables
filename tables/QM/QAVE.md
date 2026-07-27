---
table_name: QAVE
module: QM
short_description: "Inspection processing: Usage decision"
source_url: https://leanx.eu/en/sap/table/qave.html
scraped_date: 2026-07-27
field_count: 25
key_field_count: 4
fk_relationship_count: 26
---

# QAVE — Inspection processing: Usage decision

## Overview
QAVE (Inspection processing: Usage decision) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link QAVE to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDANT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| PRUEFLOS | Y | QPLOS | QALS | NUMC | 12 | 0 | Inspection Lot Number |
| KZART | Y | QKZART |  | CHAR | 1 | 0 | Inspection Lot, Partial Lot, Single Unit, Interval |
| ZAEHLER | Y | QVEZAEHLER |  | CHAR | 6 | 0 | Counter for Usage Decision |
| VKATART |  | QKATART | TQ15 | CHAR | 1 | 0 | Catalog |
| VWERKS |  | WERKS_D | T001W | CHAR | 4 | 0 | Plant |
| VAUSWAHLMG |  | QVMENGE | QPAM | CHAR | 8 | 0 | Selected Set of the Usage Decision |
| VCODEGRP |  | QVGRUPPE | QPGR | CHAR | 8 | 0 | Code Group of the Usage Decision |
| VCODE |  | QVCODE | QPCD | CHAR | 4 | 0 | Usage Decision Code |
| VERSIONAM |  | QVERSVE |  | CHAR | 6 | 0 | Version Number of the Selected Set Record |
| VERSIONCD |  | QVERSNRCD |  | CHAR | 6 | 0 | Version Number of the Code Record |
| VBEWERTUNG |  | QBEWERTUNG |  | CHAR | 1 | 0 | Code Valuation |
| DBEWERTUNG |  | QDBEWERT |  | CHAR | 1 | 0 | Dynamic Modif. Valuation According to Worst Case Principle |
| VFOLGEAKTI |  | QFOLGEAKTI | TQ07 | CHAR | 8 | 0 | Follow-Up Action |
| QKENNZAHL |  | QKENNZAHL |  | DEC | 3 | 0 | Quality Score |
| LTEXTKZ |  | QLTEXTAVE |  | CHAR | 1 | 0 | Long Text for Usage Decision |
| VNAME |  | QVNAME |  | CHAR | 12 | 0 | Person who Made the Usage Decision |
| VDATUM |  | QVEDATUM |  | DATS | 8 | 0 | Date of Code Used for Usage Decision |
| VEZEITERF |  | QVEZEITERF |  | TIMS | 6 | 0 | Time when Usage Decision Was Recorded |
| VAENAME |  | QVAENAME |  | CHAR | 12 | 0 | Person who Changed the Usage Decision |
| VAEDATUM |  | QVAEDATUM |  | DATS | 8 | 0 | Change Date of Usage Decision |
| VEZEITAEN |  | QVEZEITAEN |  | TIMS | 6 | 0 | Time when Usage Decision Changed |
| STAFO |  | STAFO | TMCB | CHAR | 6 | 0 | Update group for statistics update |
| TEILLOS |  | QTLOS | QALT | NUMC | 6 | 0 | Partial lot number |
| VORGLFNR |  | QLFNKN |  | NUMC | 8 | 0 | Current Node Number from Order Counter APLZL |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| MANDANT | QAVE | MANDANT | T000 | MANDT |
| PRUEFLOS | QAVE | MANDANT | QALS | MANDANT |
| PRUEFLOS | QAVE | PRUEFLOS | QALS | PRUEFLOS |
| STAFO | QAVE | MANDANT | TMCB | MANDT |
| STAFO | QAVE | STAFO | TMCB | STAFO |
| TEILLOS | QAVE | MANDANT | QALT | MANDANT |
| TEILLOS | QAVE | PRUEFLOS | QALT | PRUEFLOS |
| TEILLOS | QAVE | TEILLOS | QALT | TEILLOS |
| VAUSWAHLMG | QAVE | VWERKS | QPAM | WERKS |
| VAUSWAHLMG | QAVE | VKATART | QPAM | KATALOGART |
| VAUSWAHLMG | QAVE | VAUSWAHLMG | QPAM | AUSWAHLMGE |
| VAUSWAHLMG | QAVE | MANDANT | QPAM | MANDT |
| VCODE | QAVE | VCODEGRP | QPCD | CODEGRUPPE |
| VCODE | QAVE | VCODE | QPCD | CODE |
| VCODE | QAVE | VERSIONCD | QPCD | VERSION |
| VCODE | QAVE | MANDANT | QPCD | MANDT |
| VCODE | QAVE | VKATART | QPCD | KATALOGART |
| VCODEGRP | QAVE | VCODEGRP | QPGR | CODEGRUPPE |
| VCODEGRP | QAVE | MANDANT | QPGR | MANDT |
| VCODEGRP | QAVE | VKATART | QPGR | KATALOGART |
| VFOLGEAKTI | QAVE | MANDANT | TQ07 | MANDT |
| VFOLGEAKTI | QAVE | VFOLGEAKTI | TQ07 | FOLGEAKTI |
| VKATART | QAVE | MANDANT | TQ15 | MANDT |
| VKATART | QAVE | VKATART | TQ15 | KATALOGART |
| VWERKS | QAVE | MANDANT | T001W | MANDT |
| VWERKS | QAVE | VWERKS | T001W | WERKS |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/qave.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
