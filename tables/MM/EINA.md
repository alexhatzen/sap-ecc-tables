---
table_name: EINA
module: MM
short_description: "Purchasing Info Record: General Data"
source_url: https://leanx.eu/en/sap/table/eina.html
scraped_date: 2026-07-27
field_count: 38
key_field_count: 2
fk_relationship_count: 27
---

# EINA — Purchasing Info Record: General Data

## Overview
EINA (Purchasing Info Record: General Data) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link EINA to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| INFNR | Y | INFNR |  | CHAR | 10 | 0 | Number of Purchasing Info Record |
| MATNR |  | MATNR | MARA | CHAR | 18 | 0 | Material Number |
| MATKL |  | MATKL | T023 | CHAR | 9 | 0 | Material Group |
| LIFNR |  | ELIFN | LFA1 | CHAR | 10 | 0 | Vendor Account Number |
| LOEKZ |  | ILOEA |  | CHAR | 1 | 0 | Purchasing info: General data flagged for deletion |
| ERDAT |  | ERDAT |  | DATS | 8 | 0 | Date on Which Record Was Created |
| ERNAM |  | ERNAM |  | CHAR | 12 | 0 | Name of Person who Created the Object |
| TXZ01 |  | EINATX |  | CHAR | 40 | 0 | Short Text for Purchasing Info Record |
| SORTL |  | SORTI |  | CHAR | 10 | 0 | Sort Term for Non-Stock Info Records |
| MEINS |  | BSTME | T006 | UNIT | 3 | 0 | Purchase Order Unit of Measure |
| UMREZ |  | UMBSZ |  | DEC | 5 | 0 | Numerator for Conversion of Order Unit to Base Unit |
| UMREN |  | UMBSN |  | DEC | 5 | 0 | Denominator for Conversion of Order Unit to Base Unit |
| IDNLF |  | IDNLF |  | CHAR | 35 | 0 | Material Number Used by Vendor |
| VERKF |  | VERKF |  | CHAR | 30 | 0 | Salesperson Responsible in the Event of Queries |
| TELF1 |  | TELF0 |  | CHAR | 16 | 0 | Vendor's Telephone Number |
| MAHN1 |  | MAHN1 |  | DEC | 3 | 0 | Number of Days for First Reminder/Expediter |
| MAHN2 |  | MAHN2 |  | DEC | 3 | 0 | Number of Days for Second Reminder/Expediter |
| MAHN3 |  | MAHN3 |  | DEC | 3 | 0 | Number of Days for Third Reminder/Expediter |
| URZNR |  | URZNR |  | CHAR | 10 | 0 | Certificate Number |
| URZDT |  | URZDT |  | DATS | 8 | 0 | Certificate of Origin Valid Until |
| URZLA |  | ULAND | T005 | CHAR | 3 | 0 | Country of Issue of Certificate of Origin |
| URZTP |  | URZTP | T069 | CHAR | 1 | 0 | Certificate Category |
| URZZT |  | URZZT |  | CHAR | 16 | 0 | Number |
| LMEIN |  | MEINS | T006 | UNIT | 3 | 0 | Base Unit of Measure |
| REGIO |  | REGIO | T005S | CHAR | 3 | 0 | Region (State, Province, County) |
| VABME |  | VABME |  | CHAR | 1 | 0 | Variable Purchase Order Unit Active |
| LTSNR |  | LTSNR | WYT1 | CHAR | 6 | 0 | Vendor Subrange |
| LTSSF |  | LTSSF |  | NUMC | 5 | 0 | Sort Sequence Number |
| WGLIF |  | WGLIF |  | CHAR | 18 | 0 | Vendor Material Group |
| RUECK |  | W_RUECKNV | TWRV | CHAR | 2 | 0 | Return Agreement |
| LIFAB |  | LIFAB |  | DATS | 8 | 0 | Available (Deliverable) From |
| LIFBI |  | LIFBI |  | DATS | 8 | 0 | Available (Deliverable) Until |
| KOLIF |  | KOLIF | LFA1 | CHAR | 10 | 0 | Prior Vendor |
| ANZPU |  | ANZPU |  | QUAN | 13 | 3 | Number of Points |
| PUNEI |  | PUNEI | T006 | UNIT | 3 | 0 | Points unit |
| RELIF |  | RELIF |  | CHAR | 1 | 0 | Regular Vendor |
| MFRNR |  | MFRNR1 |  | CHAR | 10 | 0 | Manufacturer |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| KOLIF | EINA | MANDT | LFA1 | MANDT |
| KOLIF | EINA | KOLIF | LFA1 | LIFNR |
| LIFNR | EINA | MANDT | LFA1 | MANDT |
| LIFNR | EINA | LIFNR | LFA1 | LIFNR |
| LMEIN | EINA | MANDT | T006 | MANDT |
| LMEIN | EINA | LMEIN | T006 | MSEHI |
| LTSNR | EINA | MANDT | WYT1 | MANDT |
| LTSNR | EINA | LIFNR | WYT1 | LIFNR |
| LTSNR | EINA | LTSNR | WYT1 | LTSNR |
| MANDT | EINA | MANDT | T000 | MANDT |
| MATKL | EINA | MANDT | T023 | MANDT |
| MATKL | EINA | MATKL | T023 | MATKL |
| MATNR | EINA | MANDT | MARA | MANDT |
| MATNR | EINA | MATNR | MARA | MATNR |
| MEINS | EINA | MANDT | T006 | MANDT |
| MEINS | EINA | MEINS | T006 | MSEHI |
| PUNEI | EINA | MANDT | T006 | MANDT |
| PUNEI | EINA | PUNEI | T006 | MSEHI |
| REGIO | EINA | REGIO | T005S | BLAND |
| REGIO | EINA | MANDT | T005S | MANDT |
| REGIO | EINA | URZLA | T005S | LAND1 |
| RUECK | EINA | MANDT | TWRV | MANDT |
| RUECK | EINA | RUECK | TWRV | RUECV |
| URZLA | EINA | MANDT | T005 | MANDT |
| URZLA | EINA | URZLA | T005 | LAND1 |
| URZTP | EINA | MANDT | T069 | MANDT |
| URZTP | EINA | URZTP | T069 | URZTP |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/eina.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
