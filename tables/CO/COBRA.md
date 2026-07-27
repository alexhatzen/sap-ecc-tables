---
table_name: COBRA
module: CO
short_description: "Settlement Rule for Order Settlement"
source_url: https://leanx.eu/en/sap/table/cobra.html
scraped_date: 2026-07-27
field_count: 25
key_field_count: 2
fk_relationship_count: 19
---

# COBRA — Settlement Rule for Order Settlement

## Overview
COBRA (Settlement Rule for Order Settlement) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link COBRA to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| OBJNR | Y | J_OBJNR | ONR00 | CHAR | 22 | 0 | Object number |
| ERNAM |  | BRGERNAM |  | CHAR | 12 | 0 | Entered by |
| ERDAT |  | BRGERDAT |  | DATS | 8 | 0 | Created on |
| AENAM |  | BRGAENAM |  | CHAR | 12 | 0 | Last changed by |
| AEDAT |  | BRGAEDAT |  | DATS | 8 | 0 | Changed on |
| KTEXT |  | BRGKTEXT |  | CHAR | 40 | 0 | Description of settlement rule |
| ABSCH |  | BRGABSCH | TKB5A | CHAR | 2 | 0 | Allocation Structure for Settlement/Assessment |
| KSTAR |  | ABRKSTAR | CSKA | CHAR | 10 | 0 | Settlement cost element for receiver |
| URSCH |  | URSCH | TSC0A | CHAR | 2 | 0 | Source structure |
| GMENG |  | BRGGMENG |  | QUAN | 15 | 3 | Total quantity |
| GEINH |  | GEINH | T006 | UNIT | 3 | 0 | Unit of measure of total quantity |
| ANALG |  | ANALG |  | CHAR | 1 | 0 | Identifier for "proportional settlement" |
| ERSAV |  | ERSAV |  | CHAR | 1 | 0 | Identifier for "incorrect update" |
| APROF |  | APROF | TKB1A | CHAR | 6 | 0 | Settlement profile |
| ABRNR |  | ABRNR |  | INT2 | 5 | 0 | Sequential settlement number |
| BZDAT |  | BZDAT |  | DATS | 8 | 0 | Asset value date |
| ERSCH |  | ERSCH | TKB9A | CHAR | 2 | 0 | PA transfer structure |
| LETJA |  | LETJA |  | NUMC | 4 | 0 | Year last used |
| LETPE |  | LETPE |  | NUMC | 3 | 0 | Period of last use |
| HIENR |  | BRGHIENR |  | NUMC | 3 | 0 | Hierarchy number for settlement |
| SORT |  | SETTLESORT |  | CHAR | 22 | 0 | Settlement rule sort field |
| TIMESTMP |  | RKE_HZSTMP |  | DEC | 16 | 0 | Time created (Greenwich Meantime) |
| LYOPR |  | LYOPR |  | NUMC | 4 | 0 | Final Year with Old Plan Settlement Method |
| SRSLIST |  | SR_SLIST | TKB10SLA | CHAR | 6 | 0 | Strategy sequences for automatic generation of SETC |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| ABSCH | COBRA | MANDT | TKB5A | MANDT |
| ABSCH | COBRA | ABSCH | TKB5A | ABSCH |
| APROF | COBRA | APROF | TKB1A | APROF |
| APROF | COBRA | MANDT | TKB1A | MANDT |
| ERSCH | COBRA | MANDT | TKB9A | MANDT |
| ERSCH | COBRA | ERSCH | TKB9A | ERSCH |
| GEINH | COBRA | MANDT | T006 | MANDT |
| GEINH | COBRA | GEINH | T006 | MSEHI |
| KSTAR | COBRA | MANDT | CSKA | MANDT |
| KSTAR | T001 | KTOPL | CSKA | KTOPL |
| KSTAR | COBRA | KSTAR | CSKA | KSTAR |
| MANDT | COBRA | MANDT | T000 | MANDT |
| OBJNR | COBRA | MANDT | ONR00 | MANDT |
| OBJNR | COBRA | OBJNR | ONR00 | OBJNR |
| SRSLIST | COBRA | MANDT | TKB10SLA | MANDT |
| SRSLIST | COBRA | SRSLIST | TKB10SLA | SLIST |
| URSCH | COBRA | MANDT | TSC0A | MANDT |
| URSCH | 'U' |  | TSC0A | SCTYP |
| URSCH | COBRA | URSCH | TSC0A | SCNAM |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/cobra.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
