---
table_name: STKO
module: PP
short_description: "BOM Header"
source_url: https://leanx.eu/en/sap/table/stko.html
scraped_date: 2026-07-27
field_count: 34
key_field_count: 5
fk_relationship_count: 12
---

# STKO — BOM Header

## Overview
STKO (BOM Header) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link STKO to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| STLTY | Y | STLTY |  | CHAR | 1 | 0 | BOM category |
| STLNR | Y | STNUM |  | CHAR | 8 | 0 | Bill of material |
| STLAL | Y | STALT |  | CHAR | 2 | 0 | Alternative BOM |
| STKOZ | Y | CIM_COUNT |  | NUMC | 8 | 0 | Internal counter |
| DATUV |  | DATUV |  | DATS | 8 | 0 | Valid-From Date |
| TECHV |  | TECHV |  | CHAR | 12 | 0 | Technical status from |
| AENNR |  | AENNR | AENR | CHAR | 12 | 0 | Change Number |
| LKENZ |  | LKENZ |  | CHAR | 1 | 0 | Deletion Indicator |
| LOEKZ |  | LOKNZ |  | CHAR | 1 | 0 | Deletion flag for BOMs |
| VGKZL |  | VGKZL |  | NUMC | 8 | 0 | Previous header counter |
| ANDAT |  | ANDAT |  | DATS | 8 | 0 | Date record created on |
| ANNAM |  | ANNAM |  | CHAR | 12 | 0 | User who created record |
| AEDAT |  | AEDAT |  | DATS | 8 | 0 | Changed On |
| AENAM |  | AENAM |  | CHAR | 12 | 0 | Name of Person Who Changed Object |
| BMEIN |  | BASME | T006 | UNIT | 3 | 0 | Base unit of measure for BOM |
| BMENG |  | BASMN |  | QUAN | 13 | 3 | Base quantity |
| CADKZ |  | CADKZ |  | CHAR | 1 | 0 | CAD Indicator |
| LABOR |  | LABOR | T024L | CHAR | 3 | 0 | Laboratory/design office |
| LTXSP |  | LTXSP_CP | T002 | LANG | 1 | 0 | Long Text Language, for Creation of a Change Document |
| STKTX |  | STKTX |  | CHAR | 40 | 0 | Alternative BOM Text |
| STLST |  | STLST | T415S | NUMC | 2 | 0 | BOM status |
| WRKAN |  | WRKAN | T001W | CHAR | 4 | 0 | Plant where BOM or alternative/variant created |
| DVDAT |  | DVDAT |  | DATS | 8 | 0 | Date of last date shift |
| DVNAM |  | DVNAM |  | CHAR | 12 | 0 | Name of the user who carried out the date shift |
| AEHLP |  | CC_AEHLP |  | NUMC | 2 | 0 | Date Shift Hierarchy Indicator |
| ALEKZ |  | CS_ALEKZ |  | CHAR | 1 | 0 | ALE indicator |
| GUIDX |  | CS_GUIDB |  | RAW | 16 | 0 | Global identification of a BOM header change status |
| YY_OWNING_SYSTEM |  | Y_OWNING_SYSTEM |  | NUMC | 2 | 0 | Owning System |
| YY_MAINTAINED_BY |  | Y_MAINTAINED_BY |  | CHAR | 12 | 0 | Maintained By |
| YY_MBOMBYTECH |  | Y_MBOMBYTECH |  | CHAR | 12 | 0 | Technology R&D Approver |
| YY_MBOMBYPE |  | Y_MBOMBYPE |  | CHAR | 12 | 0 | Production Engineering |
| YY_PDMLINKID_H |  | Y_PDMLINKID_H |  | CHAR | 36 | 0 | PDMLink Header ID |
| YY_COMMONID |  | Y_COMMONID |  | CHAR | 36 | 0 | BOMCommonID |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| AENNR | STKO | MANDT | AENR | MANDT |
| AENNR | STKO | AENNR | AENR | AENNR |
| BMEIN | STKO | MANDT | T006 | MANDT |
| BMEIN | STKO | BMEIN | T006 | MSEHI |
| LABOR | STKO | MANDT | T024L | MANDT |
| LABOR | STKO | LABOR | T024L | LABOR |
| LTXSP | STKO | LTXSP | T002 | SPRAS |
| MANDT | STKO | MANDT | T000 | MANDT |
| STLST | STKO | STLST | T415S | STLST |
| STLST | STKO | MANDT | T415S | MANDT |
| WRKAN | STKO | MANDT | T001W | MANDT |
| WRKAN | STKO | WRKAN | T001W | WERKS |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/stko.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
