---
table_name: KNC1
module: FI
short_description: "Customer master (transaction figures)"
source_url: https://leanx.eu/en/sap/table/knc1.html
scraped_date: 2026-07-27
field_count: 59
key_field_count: 4
fk_relationship_count: 6
---

# KNC1 — Customer master (transaction figures)

## Overview
KNC1 (Customer master (transaction figures)) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link KNC1 to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| KUNNR | Y | KUNNR | KNA1 | CHAR | 10 | 0 | Customer Number |
| BUKRS | Y | BUKRS | KNB1 | CHAR | 4 | 0 | Company Code |
| GJAHR | Y | GJAHR |  | NUMC | 4 | 0 | Fiscal Year |
| ERDAT |  | ERDAT |  | DATS | 8 | 0 | Date on Which Record Was Created |
| USNAM |  | USNAM |  | CHAR | 12 | 0 | User name |
| UMSAV |  | UMSAV |  | CURR | 15 | 2 | Balance Carried Forward in Local Currency |
| UM01S |  | UMXXS |  | CURR | 15 | 2 | Total of the Debit Postings for the Month |
| UM01H |  | UMXXH |  | CURR | 15 | 2 | Total of the Credit Postings for the Month |
| UM01U |  | UMXXU |  | CURR | 15 | 2 | Sales in the Posting Period |
| UM02S |  | UMXXS |  | CURR | 15 | 2 | Total of the Debit Postings for the Month |
| UM02H |  | UMXXH |  | CURR | 15 | 2 | Total of the Credit Postings for the Month |
| UM02U |  | UMXXU |  | CURR | 15 | 2 | Sales in the Posting Period |
| UM03S |  | UMXXS |  | CURR | 15 | 2 | Total of the Debit Postings for the Month |
| UM03H |  | UMXXH |  | CURR | 15 | 2 | Total of the Credit Postings for the Month |
| UM03U |  | UMXXU |  | CURR | 15 | 2 | Sales in the Posting Period |
| UM04S |  | UMXXS |  | CURR | 15 | 2 | Total of the Debit Postings for the Month |
| UM04H |  | UMXXH |  | CURR | 15 | 2 | Total of the Credit Postings for the Month |
| UM04U |  | UMXXU |  | CURR | 15 | 2 | Sales in the Posting Period |
| UM05S |  | UMXXS |  | CURR | 15 | 2 | Total of the Debit Postings for the Month |
| UM05H |  | UMXXH |  | CURR | 15 | 2 | Total of the Credit Postings for the Month |
| UM05U |  | UMXXU |  | CURR | 15 | 2 | Sales in the Posting Period |
| UM06S |  | UMXXS |  | CURR | 15 | 2 | Total of the Debit Postings for the Month |
| UM06H |  | UMXXH |  | CURR | 15 | 2 | Total of the Credit Postings for the Month |
| UM06U |  | UMXXU |  | CURR | 15 | 2 | Sales in the Posting Period |
| UM07S |  | UMXXS |  | CURR | 15 | 2 | Total of the Debit Postings for the Month |
| UM07H |  | UMXXH |  | CURR | 15 | 2 | Total of the Credit Postings for the Month |
| UM07U |  | UMXXU |  | CURR | 15 | 2 | Sales in the Posting Period |
| UM08S |  | UMXXS |  | CURR | 15 | 2 | Total of the Debit Postings for the Month |
| UM08H |  | UMXXH |  | CURR | 15 | 2 | Total of the Credit Postings for the Month |
| UM08U |  | UMXXU |  | CURR | 15 | 2 | Sales in the Posting Period |
| UM09S |  | UMXXS |  | CURR | 15 | 2 | Total of the Debit Postings for the Month |
| UM09H |  | UMXXH |  | CURR | 15 | 2 | Total of the Credit Postings for the Month |
| UM09U |  | UMXXU |  | CURR | 15 | 2 | Sales in the Posting Period |
| UM10S |  | UMXXS |  | CURR | 15 | 2 | Total of the Debit Postings for the Month |
| UM10H |  | UMXXH |  | CURR | 15 | 2 | Total of the Credit Postings for the Month |
| UM10U |  | UMXXU |  | CURR | 15 | 2 | Sales in the Posting Period |
| UM11S |  | UMXXS |  | CURR | 15 | 2 | Total of the Debit Postings for the Month |
| UM11H |  | UMXXH |  | CURR | 15 | 2 | Total of the Credit Postings for the Month |
| UM11U |  | UMXXU |  | CURR | 15 | 2 | Sales in the Posting Period |
| UM12S |  | UMXXS |  | CURR | 15 | 2 | Total of the Debit Postings for the Month |
| UM12H |  | UMXXH |  | CURR | 15 | 2 | Total of the Credit Postings for the Month |
| UM12U |  | UMXXU |  | CURR | 15 | 2 | Sales in the Posting Period |
| UM13S |  | UMXXS |  | CURR | 15 | 2 | Total of the Debit Postings for the Month |
| UM13H |  | UMXXH |  | CURR | 15 | 2 | Total of the Credit Postings for the Month |
| UM13U |  | UMXXU |  | CURR | 15 | 2 | Sales in the Posting Period |
| UM14S |  | UMXXS |  | CURR | 15 | 2 | Total of the Debit Postings for the Month |
| UM14H |  | UMXXH |  | CURR | 15 | 2 | Total of the Credit Postings for the Month |
| UM14U |  | UMXXU |  | CURR | 15 | 2 | Sales in the Posting Period |
| UM15S |  | UMXXS |  | CURR | 15 | 2 | Total of the Debit Postings for the Month |
| UM15H |  | UMXXH |  | CURR | 15 | 2 | Total of the Credit Postings for the Month |
| UM15U |  | UMXXU |  | CURR | 15 | 2 | Sales in the Posting Period |
| UM16S |  | UMXXS |  | CURR | 15 | 2 | Total of the Debit Postings for the Month |
| UM16H |  | UMXXH |  | CURR | 15 | 2 | Total of the Credit Postings for the Month |
| UM16U |  | UMXXU |  | CURR | 15 | 2 | Sales in the Posting Period |
| BABZG |  | BABZG |  | CURR | 15 | 2 | Authorized deductions (in local currency) |
| UABZG |  | UABZG |  | CURR | 15 | 2 | Accepted deductions taken after end of discount period |
| KZINS |  | KZINS |  | CURR | 15 | 2 | Acc.int.calc.numerator for payment arrears in fiscal year |
| KUMAG |  | KUMAG |  | CURR | 15 | 2 | Accumulated clearing amount in the fiscal year |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| BUKRS | KNC1 | MANDT | KNB1 | MANDT |
| BUKRS | KNC1 | KUNNR | KNB1 | KUNNR |
| BUKRS | KNC1 | BUKRS | KNB1 | BUKRS |
| KUNNR | KNC1 | MANDT | KNA1 | MANDT |
| KUNNR | KNC1 | KUNNR | KNA1 | KUNNR |
| MANDT | KNC1 | MANDT | T000 | MANDT |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/knc1.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
