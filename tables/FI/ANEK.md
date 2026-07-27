---
table_name: ANEK
module: FI
short_description: "Document Header Asset Posting"
source_url: https://leanx.eu/en/sap/table/anek.html
scraped_date: 2026-07-27
field_count: 51
key_field_count: 6
fk_relationship_count: 35
---

# ANEK — Document Header Asset Posting

## Overview
ANEK (Document Header Asset Posting) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link ANEK to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| BUKRS | Y | BUKRS | T001 | CHAR | 4 | 0 | Company Code |
| ANLN1 | Y | ANLN1 | ANLH | CHAR | 12 | 0 | Main Asset Number |
| ANLN2 | Y | ANLN2 | ANLA | CHAR | 4 | 0 | Asset Subnumber |
| GJAHR | Y | GJAHR |  | NUMC | 4 | 0 | Fiscal Year |
| LNRAN | Y | LNRAN |  | NUMC | 5 | 0 | Sequence number of asset line items in fiscal year |
| BLDAT |  | BLDAT |  | DATS | 8 | 0 | Document Date in Document |
| BUDAT |  | BUDAT |  | DATS | 8 | 0 | Posting Date in the Document |
| MONAT |  | MONAT |  | NUMC | 2 | 0 | Fiscal Period |
| CPUDT |  | CPUDT |  | DATS | 8 | 0 | Day On Which Accounting Document Was Entered |
| CPUTM |  | CPUTM |  | TIMS | 6 | 0 | Time of Entry |
| AEDAT |  | AEDAT_BKPF |  | DATS | 8 | 0 | Date of the Last Document Change by Transaction |
| UPDDT |  | UPDDT |  | DATS | 8 | 0 | Date of the Last Document Update |
| USNAM |  | USNAM |  | CHAR | 12 | 0 | User name |
| TCODE |  | TCODE | TSTC | CHAR | 20 | 0 | Transaction Code |
| BVORG |  | BVORG |  | CHAR | 16 | 0 | Number of Cross-Company Code Posting Transaction |
| XBLNR |  | XBLNR1 |  | CHAR | 16 | 0 | Reference Document Number |
| STBLG |  | STBLG |  | CHAR | 10 | 0 | Reverse Document Number |
| STJAH |  | STJAH |  | NUMC | 4 | 0 | Reverse document fiscal year |
| SGTXT |  | SGTXT |  | CHAR | 50 | 0 | Item Text |
| MENGE |  | MENGE_D |  | QUAN | 13 | 3 | Quantity |
| MEINS |  | MEINS | T006 | UNIT | 3 | 0 | Base Unit of Measure |
| ANLU1 |  | ANLU1 | ANLH | CHAR | 12 | 0 | Asset number acquiring/retiring asset in transfer |
| ANLU2 |  | ANLU2 | ANLA | CHAR | 4 | 0 | Subnumber of receiving/sending asset in transfer |
| ANUPD |  | ANUPD |  | CHAR | 1 | 0 | Indicator: Type of change to table |
| GLVOR |  | GLVOR |  | CHAR | 4 | 0 | Business Transaction |
| VBUND |  | RASSC | T880 | CHAR | 6 | 0 | Company ID of trading partner |
| PARGB |  | PARGB | TGSB | CHAR | 4 | 0 | Trading partner's business area |
| BUREG |  | BUREG |  | NUMC | 3 | 0 | Distribution rule group |
| AUGLZ |  | FILL03 |  | CHAR | 3 | 0 | Unused field length 3 |
| ABRBUP |  | ABRBUP |  | NUMC | 2 | 0 | Posting period of settlement |
| OBART |  | A_OBART |  | CHAR | 2 | 0 | Object type of forwarding object at settlement |
| OBJID |  | A_OBJID |  | CHAR | 20 | 0 | Forwarding object nr. |
| ZUONR |  | DZUONR |  | CHAR | 18 | 0 | Assignment Number |
| MWSKZ |  | MWSKZ | T007A | CHAR | 2 | 0 | Tax on sales/purchases code |
| EBELN |  | EBELN | EKKO | CHAR | 10 | 0 | Purchasing Document Number |
| EBELP |  | EBELP | EKPO | NUMC | 5 | 0 | Item Number of Purchasing Document |
| MATNR |  | MATNR | MARA | CHAR | 18 | 0 | Material Number |
| AUGLN |  | RSERV |  | CHAR | 5 | 0 | Reserve Field |
| BELNR |  | AWREF |  | CHAR | 10 | 0 | Reference Document Number |
| BUZEI |  | BUZEI |  | NUMC | 3 | 0 | Number of Line Item Within Accounting Document |
| BZDAT |  | BZDAT |  | DATS | 8 | 0 | Asset value date |
| XANTEI |  | XANTEI |  | NUMC | 1 | 0 | Ind: Post proportional values automatically |
| AWTYP |  | AWTYP |  | CHAR | 5 | 0 | Reference Transaction |
| AWORG |  | AWORG |  | CHAR | 10 | 0 | Reference Organizational Units |
| AWSYS |  | LOGSYSTEM | TBDLS | CHAR | 10 | 0 | Logical System |
| PBUKR |  | PBUKR |  | CHAR | 4 | 0 | Partner Company Code |
| VORGN |  | VORGN |  | CHAR | 4 | 0 | Transaction Type for General Ledger |
| LDGRP |  | FAGL_LDGRP |  | CHAR | 4 | 0 | Ledger Group |
| DOCUMENT_UUID |  | SYSUUID_X16 |  | RAW | 16 | 0 | 16 Byte UUID in 16 Bytes (Raw Format) |
| TRANSACTION_UUID |  | SYSUUID_X16 |  | RAW | 16 | 0 | 16 Byte UUID in 16 Bytes (Raw Format) |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| ANLN1 | ANEK | MANDT | ANLH | MANDT |
| ANLN1 | ANEK | BUKRS | ANLH | BUKRS |
| ANLN1 | ANEK | ANLN1 | ANLH | ANLN1 |
| ANLN2 | ANEK | MANDT | ANLA | MANDT |
| ANLN2 | ANEK | BUKRS | ANLA | BUKRS |
| ANLN2 | ANEK | ANLN1 | ANLA | ANLN1 |
| ANLN2 | ANEK | ANLN2 | ANLA | ANLN2 |
| ANLU1 | ANEK | MANDT | ANLH | MANDT |
| ANLU1 | ANEK | BUKRS | ANLH | BUKRS |
| ANLU1 | ANEK | ANLU1 | ANLH | ANLN1 |
| ANLU2 | ANEK | ANLU1 | ANLA | ANLN1 |
| ANLU2 | ANEK | ANLU2 | ANLA | ANLN2 |
| ANLU2 | ANEK | MANDT | ANLA | MANDT |
| ANLU2 | ANEK | BUKRS | ANLA | BUKRS |
| AWSYS | ANEK | AWSYS | TBDLS | LOGSYS |
| BUKRS | ANEK | MANDT | T001 | MANDT |
| BUKRS | ANEK | BUKRS | T001 | BUKRS |
| EBELN | ANEK | MANDT | EKKO | MANDT |
| EBELN | ANEK | EBELN | EKKO | EBELN |
| EBELP | ANEK | MANDT | EKPO | MANDT |
| EBELP | ANEK | EBELN | EKPO | EBELN |
| EBELP | ANEK | EBELP | EKPO | EBELP |
| MANDT | ANEK | MANDT | T000 | MANDT |
| MATNR | ANEK | MANDT | MARA | MANDT |
| MATNR | ANEK | MATNR | MARA | MATNR |
| MEINS | ANEK | MANDT | T006 | MANDT |
| MEINS | ANEK | MEINS | T006 | MSEHI |
| MWSKZ | T005 | KALSM | T007A | KALSM |
| MWSKZ | ANEK | MWSKZ | T007A | MWSKZ |
| MWSKZ | ANEK | MANDT | T007A | MANDT |
| PARGB | ANEK | MANDT | TGSB | MANDT |
| PARGB | ANEK | PARGB | TGSB | GSBER |
| TCODE | ANEK | TCODE | TSTC | TCODE |
| VBUND | ANEK | MANDT | T880 | MANDT |
| VBUND | ANEK | VBUND | T880 | RCOMP |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/anek.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
