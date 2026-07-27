---
table_name: CRCO
module: CO
short_description: "Assignment of Work Center to Cost Center"
source_url: https://leanx.eu/en/sap/table/crco.html
scraped_date: 2026-07-27
field_count: 20
key_field_count: 6
fk_relationship_count: 16
---

# CRCO — Assignment of Work Center to Cost Center

## Overview
CRCO (Assignment of Work Center to Cost Center) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link CRCO to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| OBJTY | Y | CR_OBJTY |  | CHAR | 2 | 0 | Object types of the CIM resource |
| OBJID | Y | CR_OBJID | CRID | NUMC | 8 | 0 | Object ID of the resource |
| LASET | Y | CR_LASET |  | CHAR | 6 | 0 | Activity type set |
| ENDDA | Y | ENDDATUM |  | DATS | 8 | 0 | End Date |
| LANUM | Y | CR_LANUM |  | NUMC | 4 | 0 | Activity type number within a set |
| BEGDA |  | BEGDATUM |  | DATS | 8 | 0 | Start Date |
| AEDAT_KOST |  | AEDTM |  | DATS | 8 | 0 | Changed on |
| AENAM_KOST |  | USRNAME |  | CHAR | 12 | 0 | User Name |
| KOKRS |  | KOKRS | TKA01 | CHAR | 4 | 0 | Controlling Area |
| KOSTL |  | KOSTL | CSKS | CHAR | 10 | 0 | Cost Center |
| LSTAR |  | LSTAR | CSLA | CHAR | 6 | 0 | Activity Type |
| LSTAR_REF |  | AP_KZREF |  | CHAR | 1 | 0 | Field is referenced |
| FORML |  | AP_FORM_C1 | TC25 | CHAR | 6 | 0 | Formula key for costing |
| PRZ |  | CO_PRZNR |  | CHAR | 12 | 0 | Business Process |
| ACTXY |  | ACTXY |  | CHAR | 1 | 0 | Activity description type |
| ACTXK |  | ACTXK |  | CHAR | 4 | 0 | Key for alternative activity description |
| LEINH |  | LEINH |  | UNIT | 3 | 0 | Activity Unit |
| BDE |  | BDENR |  | CHAR | 1 | 0 | Transfer activity types to incentive wages |
| SAKL |  | SA_KLASSE |  | NUMC | 1 | 0 | Record type group |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| FORML | CRCO | MANDT | TC25 | MANDT |
| FORML | CRCO | FORML | TC25 | IDENT |
| KOKRS | CRCO | MANDT | TKA01 | MANDT |
| KOKRS | CRCO | KOKRS | TKA01 | KOKRS |
| KOSTL | CRCO | ENDDA | CSKS | DATBI |
| KOSTL | CRCO | MANDT | CSKS | MANDT |
| KOSTL | CRCO | KOKRS | CSKS | KOKRS |
| KOSTL | CRCO | KOSTL | CSKS | KOSTL |
| LSTAR | CRCO | MANDT | CSLA | MANDT |
| LSTAR | CRCO | KOKRS | CSLA | KOKRS |
| LSTAR | CRCO | LSTAR | CSLA | LSTAR |
| LSTAR | CRCO | ENDDA | CSLA | DATBI |
| MANDT | CRCO | MANDT | T000 | MANDT |
| OBJID | CRCO | MANDT | CRID | MANDT |
| OBJID | CRCO | OBJTY | CRID | OBJTY |
| OBJID | CRCO | OBJID | CRID | OBJID |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/crco.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
