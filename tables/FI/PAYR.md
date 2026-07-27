---
table_name: PAYR
module: FI
short_description: "Payment Medium File"
source_url: https://leanx.eu/en/sap/table/payr.html
scraped_date: 2026-07-27
field_count: 63
key_field_count: 6
fk_relationship_count: 35
---

# PAYR — Payment Medium File

## Overview
PAYR (Payment Medium File) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link PAYR to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| ZBUKR | Y | DZBUKR | T001 | CHAR | 4 | 0 | Paying company code |
| HBKID | Y | HBKID | T012 | CHAR | 5 | 0 | Short Key for a House Bank |
| HKTID | Y | HKTID | T012K | CHAR | 5 | 0 | ID for account details |
| RZAWE | Y | DZLSCH | T042Z | CHAR | 1 | 0 | Payment Method |
| CHECT | Y | CHECT |  | CHAR | 13 | 0 | Check number |
| CHECF |  | CHECF |  | CHAR | 13 | 0 | Check Number From |
| LAUFD |  | LAUFD |  | DATS | 8 | 0 | Date on Which the Program Is to Be Run |
| LAUFI |  | LAUFI |  | CHAR | 6 | 0 | Additional Identification |
| LIFNR |  | LIFNR |  | CHAR | 10 | 0 | Account Number of Vendor or Creditor |
| KUNNR |  | KUNNR |  | CHAR | 10 | 0 | Customer Number |
| EMPFG |  | EMPFG |  | CHAR | 16 | 0 | Payee code |
| UBHKT |  | UBHKT |  | CHAR | 10 | 0 | G/L Account Number for Our Bank Account / Bank Sub-Account |
| VBLNR |  | VBLNR |  | CHAR | 10 | 0 | Document Number of the Payment Document |
| GJAHR |  | GJAHR |  | NUMC | 4 | 0 | Fiscal Year |
| ZALDT |  | DZALDT |  | DATS | 8 | 0 | Probable Payment Date (Cash Discount 1 Due) |
| WAERS |  | WAERS | TCURC | CUKY | 5 | 0 | Currency Key |
| RWBTR |  | RWBTR |  | CURR | 13 | 2 | Amount Paid in the Payment Currency |
| STRGB |  | GSBER | TGSB | CHAR | 4 | 0 | Business Area |
| PRIDT |  | PRIDT |  | DATS | 8 | 0 | Print Date |
| PRITI |  | PRITI |  | TIMS | 6 | 0 | Print Time |
| PRIUS |  | PRIUS |  | CHAR | 12 | 0 | Print User |
| XMANU |  | XMANU |  | CHAR | 1 | 0 | X - Manual check |
| XBANC |  | XBANC |  | CHAR | 1 | 0 | X - Paid Check |
| BANCD |  | BANCD |  | DATS | 8 | 0 | Check encashment date |
| EXTRD |  | EXTRD |  | DATS | 8 | 0 | Date of Extract Creation |
| EXTRT |  | EXTRT |  | TIMS | 6 | 0 | Time of Extract Creation |
| XBUKR |  | XBUKR |  | CHAR | 1 | 0 | X - Intercompany Payment |
| ZANRE |  | DZANRE |  | CHAR | 15 | 0 | Title of the payee |
| ZNME1 |  | DZNME1 |  | CHAR | 35 | 0 | Name of the payee |
| ZNME2 |  | DZNME1 |  | CHAR | 35 | 0 | Name of the payee |
| ZNME3 |  | DZNME1 |  | CHAR | 35 | 0 | Name of the payee |
| ZNME4 |  | DZNME1 |  | CHAR | 35 | 0 | Name of the payee |
| ZPSTL |  | DZPSTL |  | CHAR | 10 | 0 | Postal code of the payee |
| ZORT1 |  | DZORT1 |  | CHAR | 35 | 0 | City of the payee |
| ZSTRA |  | DZSTRA |  | CHAR | 35 | 0 | Street and house number of the payee |
| ZPFAC |  | DZPFAC |  | CHAR | 10 | 0 | P.O. box of the payee |
| ZLAND |  | DZLAND | T005 | CHAR | 3 | 0 | Country Key |
| ZREGI |  | DZREGI | T005S | CHAR | 3 | 0 | Regional code of the payee |
| ZBNKS |  | DZBNKS | T005 | CHAR | 3 | 0 | Country Key |
| ZBNKN |  | DZBNKN |  | CHAR | 18 | 0 | Bank account number of the payee |
| ZBNKL |  | DZBNKL |  | CHAR | 15 | 0 | Bank number of the payee's bank |
| ZBKON |  | DZBKON |  | CHAR | 2 | 0 | Bank Control Key of the Payee's Bank |
| ZSWIF |  | SWIFT |  | CHAR | 11 | 0 | SWIFT/BIC for International Payments |
| ZIBAN |  | DZIBAN |  | CHAR | 34 | 0 | IBAN of the Payee |
| VOIDR |  | VOIDR | TVOID | NUMC | 2 | 0 | Check void reason code |
| VOIDD |  | VOIDD |  | DATS | 8 | 0 | Voided Check Date |
| VOIDU |  | VOIDU |  | CHAR | 12 | 0 | Voided check user |
| CHECV |  | CHECV |  | CHAR | 13 | 0 | Replacement check number |
| HBKIV |  | HBKIV | T012 | CHAR | 5 | 0 | Replacement check bank |
| HKTIV |  | HKTIV | T012K | CHAR | 5 | 0 | Replacement check account |
| ZPST2 |  | DZPST2 |  | CHAR | 10 | 0 | P.O. box postal code of the payee |
| XRAGL |  | XRAGL |  | CHAR | 1 | 0 | Indicator: Clearing was Reversed |
| PERNR |  | PERNR_D |  | NUMC | 8 | 0 | Personnel Number |
| SEQNR |  | SEQC5 |  | CHAR | 5 | 0 | Sequence Number |
| BTZNR |  | BTZNR |  | RAW | 1 | 0 | Assignment of Transfers |
| REC_BELNR |  | BELNR_D |  | CHAR | 10 | 0 | Accounting Document Number |
| REC_GJAHR |  | GJAHR |  | NUMC | 4 | 0 | Fiscal Year |
| ZPFOR |  | PFORT_Z |  | CHAR | 35 | 0 | City of payee's PO box |
| UZAWE |  | UZAWE | T042F | CHAR | 2 | 0 | Payment Method Supplement |
| ICHEC |  | ICHEC |  | CHAR | 1 | 0 | Type of Payment Medium (Stored in Payment Register) |
| IREFE |  | ICREF |  | CHAR | 1 | 0 | Information as to Whether a Reference to this Payment Exists |
| RWSKT |  | RWSKT |  | CURR | 13 | 2 | Total Cash Discount for the Pmnt Transactn in Pmnt Currency |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| HBKID | PAYR | ZBUKR | T012 | BUKRS |
| HBKID | PAYR | HBKID | T012 | HBKID |
| HBKID | PAYR | MANDT | T012 | MANDT |
| HBKIV | PAYR | MANDT | T012 | MANDT |
| HBKIV | PAYR | ZBUKR | T012 | BUKRS |
| HBKIV | PAYR | HBKIV | T012 | HBKID |
| HKTID | PAYR | MANDT | T012K | MANDT |
| HKTID | PAYR | ZBUKR | T012K | BUKRS |
| HKTID | PAYR | HBKID | T012K | HBKID |
| HKTID | PAYR | HKTID | T012K | HKTID |
| HKTIV | PAYR | HBKIV | T012K | HBKID |
| HKTIV | PAYR | HKTIV | T012K | HKTID |
| HKTIV | PAYR | MANDT | T012K | MANDT |
| HKTIV | PAYR | ZBUKR | T012K | BUKRS |
| MANDT | PAYR | MANDT | T000 | MANDT |
| RZAWE | T001 | LAND1 | T042Z | LAND1 |
| RZAWE | PAYR | RZAWE | T042Z | ZLSCH |
| RZAWE | PAYR | MANDT | T042Z | MANDT |
| STRGB | PAYR | STRGB | TGSB | GSBER |
| STRGB | PAYR | MANDT | TGSB | MANDT |
| UZAWE | PAYR | MANDT | T042F | MANDT |
| UZAWE | PAYR | UZAWE | T042F | UZAWE |
| VOIDR | PAYR | MANDT | TVOID | MANDT |
| VOIDR | PAYR | VOIDR | TVOID | VOIDR |
| WAERS | PAYR | MANDT | TCURC | MANDT |
| WAERS | PAYR | WAERS | TCURC | WAERS |
| ZBNKS | PAYR | MANDT | T005 | MANDT |
| ZBNKS | PAYR | ZBNKS | T005 | LAND1 |
| ZBUKR | PAYR | MANDT | T001 | MANDT |
| ZBUKR | PAYR | ZBUKR | T001 | BUKRS |
| ZLAND | PAYR | ZLAND | T005 | LAND1 |
| ZLAND | PAYR | MANDT | T005 | MANDT |
| ZREGI | PAYR | MANDT | T005S | MANDT |
| ZREGI | PAYR | ZLAND | T005S | LAND1 |
| ZREGI | PAYR | ZREGI | T005S | BLAND |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/payr.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
