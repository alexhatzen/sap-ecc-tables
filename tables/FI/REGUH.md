---
table_name: REGUH
module: FI
short_description: "Settlement data from payment program"
source_url: https://leanx.eu/en/sap/table/reguh.html
scraped_date: 2026-07-27
field_count: 176
key_field_count: 9
fk_relationship_count: 54
---

# REGUH — Settlement data from payment program

## Overview
REGUH (Settlement data from payment program) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link REGUH to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| LAUFD | Y | LAUFD |  | DATS | 8 | 0 | Date on Which the Program Is to Be Run |
| LAUFI | Y | LAUFI |  | CHAR | 6 | 0 | Additional Identification |
| XVORL | Y | XVORL |  | CHAR | 1 | 0 | Indicator: Only Proposal Run? |
| ZBUKR | Y | DZBUKR | T001 | CHAR | 4 | 0 | Paying company code |
| LIFNR | Y | LIFNR | LFA1 | CHAR | 10 | 0 | Account Number of Vendor or Creditor |
| KUNNR | Y | KUNNR | KNA1 | CHAR | 10 | 0 | Customer Number |
| EMPFG | Y | EMPFG |  | CHAR | 16 | 0 | Payee code |
| VBLNR | Y | VBLNR |  | CHAR | 10 | 0 | Document Number of the Payment Document |
| AVISG |  | AVISG |  | CHAR | 1 | 0 | Reason for Printing Payment Advice |
| WAERS |  | WAERS | TCURC | CUKY | 5 | 0 | Currency Key |
| SRTGB |  | GSBER | TGSB | CHAR | 4 | 0 | Business Area |
| ANRED |  | ANRED |  | CHAR | 15 | 0 | Title |
| NAME1 |  | NAME1_GP |  | CHAR | 35 | 0 | Name 1 |
| NAME2 |  | NAME2_GP |  | CHAR | 35 | 0 | Name 2 |
| NAME3 |  | NAME3_GP |  | CHAR | 35 | 0 | Name 3 |
| NAME4 |  | NAME4_GP |  | CHAR | 35 | 0 | Name 4 |
| PSTLZ |  | PSTLZ |  | CHAR | 10 | 0 | Postal Code |
| ORT01 |  | ORT01_GP |  | CHAR | 35 | 0 | City |
| STRAS |  | STRAS_GP |  | CHAR | 35 | 0 | House number and street |
| PFACH |  | PFACH |  | CHAR | 10 | 0 | PO Box |
| LAND1 |  | LAND1 | T005 | CHAR | 3 | 0 | Country Key |
| STCD1 |  | STCD1 |  | CHAR | 16 | 0 | Tax Number 1 |
| WEVWV |  | WEVWV |  | CHAR | 1 | 0 | Planned usage of the bill of exchange |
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
| ZBVTY |  | DZBVTY |  | CHAR | 4 | 0 | Bank Data Indicator for the Payee |
| ZSWIF |  | SWIFT |  | CHAR | 11 | 0 | SWIFT/BIC for International Payments |
| XEZER |  | XEZER |  | CHAR | 1 | 0 | Indicator: Is there collection authorization ? |
| ZSPRA |  | DZSPRA | T002 | LANG | 1 | 0 | Language key of the payee |
| ZALDT |  | DZALDT_ZHL |  | DATS | 8 | 0 | Posting date of the payment document |
| RZAWE |  | RZAWE | T042Z | CHAR | 1 | 0 | Payment Method for This Payment |
| RUMSK |  | RUMSK |  | CHAR | 1 | 0 | Special G/L Indicator of the Payment Transaction |
| RZUMS |  | RZUMS |  | CHAR | 1 | 0 | Target Special G/L Indicator of the Payment Transaction |
| HKTID |  | HKTID | T012K | CHAR | 5 | 0 | ID for account details |
| HBKID |  | HBKID | T012 | CHAR | 5 | 0 | Short Key for a House Bank |
| HKTIW |  | HKTIW | T012K | CHAR | 5 | 0 | Short Key of the Account Data for the Bill of Exchange |
| HBKIW |  | HBKIW | T012 | CHAR | 5 | 0 | Short Key of the House Bank for Bill/Exch.for Check/Bill/Ex. |
| BVTYP |  | BVTYP |  | CHAR | 4 | 0 | Partner Bank Type |
| UBKON |  | UBKON |  | CHAR | 2 | 0 | Bank control key at our bank |
| UBKNT |  | UBKNT |  | CHAR | 18 | 0 | Our account number at the bank |
| UBNKS |  | BANKS | T005 | CHAR | 3 | 0 | Bank country key |
| UBNKL |  | UBNKL |  | CHAR | 15 | 0 | Bank number of our bank |
| UIBAN |  | UIBAN |  | CHAR | 34 | 0 | IBAN at our House Bank |
| UBHKT |  | UBHKT | SKB1 | CHAR | 10 | 0 | G/L Account Number for Our Bank Account / Bank Sub-Account |
| VALUT |  | VALUT |  | DATS | 8 | 0 | Value date |
| CRVAL |  | PRQ_CRVAL |  | DATS | 8 | 0 | Value Date at Payee's Bank |
| ANFAE |  | ANFAE |  | DATS | 8 | 0 | Bill of Exchange Payment Request Due Date |
| WEFAE |  | WEFAE |  | DATS | 8 | 0 | Bill of Exchange Due Date |
| RBETR |  | RBETR |  | CURR | 13 | 2 | Amount in Local Currency |
| RSKON |  | RSKON |  | CURR | 13 | 2 | Total Cash Discount for the Payment Trans. (Local Currency) |
| RWBTR |  | RWBTR |  | CURR | 13 | 2 | Amount Paid in the Payment Currency |
| RWSKT |  | RWSKT |  | CURR | 13 | 2 | Total Cash Discount for the Pmnt Transactn in Pmnt Currency |
| RSPE1 |  | SPES1 |  | CURR | 11 | 2 | Form Charges |
| RSPE2 |  | SPES2 |  | CURR | 11 | 2 | Form Charges |
| RPOST |  | RPOST |  | DEC | 5 | 0 | Number of Items Paid |
| RTEXT |  | RTEXT_D |  | DEC | 5 | 0 | Number of Text Lines for the Items Paid |
| RSPM1 |  | SPEM1 |  | CURR | 11 | 2 | Form Charges for Bill of Exchange with Maximum Amount |
| RSPM2 |  | SPEM2 |  | CURR | 11 | 2 | Form Charges for Bill of Exchange with Maximum Amount |
| WEHMX |  | WEHMX |  | CURR | 13 | 2 | Maximum Amount per Bill of Exchange in Local Currency |
| WEFMX |  | WEFMX |  | CURR | 13 | 2 | Maximum Amount per Bill of Exchange in Payment Currency |
| WEHRS |  | WEHRS |  | CURR | 13 | 2 | Remaining Amount in Local Crcy for Last Bill of Exchange |
| WEFRS |  | WEFRS |  | CURR | 13 | 2 | Remaining Amount in Payment Crcy for Last Bill of Exchange |
| WEAMX |  | WEAMX |  | DEC | 3 | 0 | Number of Bills of Exchange with Maximum Amount |
| BUSAB |  | BUSAB | T001S | CHAR | 2 | 0 | Accounting clerk |
| EIKTO |  | EIKTO |  | CHAR | 12 | 0 | Shipper's (Our) Account Number at the Customer or Vendor |
| XINVE |  | XINVE |  | CHAR | 1 | 0 | Indicator: Capital Goods Affected? |
| WDATE |  | WDATE |  | DATS | 8 | 0 | Bill of Exchange Issue Date |
| XAEND |  | XAEND_REGU |  | CHAR | 1 | 0 | Indicator: Payment Proposal was Changed Afterwards |
| ZLSPR |  | DZLSPR | T008 | CHAR | 1 | 0 | Payment Block Key |
| DTAWS |  | DTAWS |  | CHAR | 2 | 0 | Instruction key for data medium exchange |
| DTAMS |  | DTAMS |  | CHAR | 1 | 0 | Indicator for Data Medium Exchange |
| KURSF |  | KURSF |  | DEC | 9 | 5 | Exchange rate |
| ABWAE |  | ABWAE | TCURC | CUKY | 5 | 0 | Settlement currency for bank transfers |
| SKVHW |  | SKVHW |  | CURR | 13 | 2 | Lost Cash Discount in Local Currency |
| SKVFW |  | SKVFW |  | CURR | 13 | 2 | Lost Cash Discount in Payment Currency |
| DSKVH |  | DSKVH |  | CURR | 13 | 2 | Impending Lost Cash Discount in Local Currency |
| ZPST2 |  | DZPST2 |  | CHAR | 10 | 0 | P.O. box postal code of the payee |
| PAYGR |  | PAYGR |  | CHAR | 20 | 0 | Grouping Field for Automatic Payments |
| ZBNKY |  | DZBNKY |  | CHAR | 15 | 0 | Bank key of the payee's bank |
| UBNKY |  | UBNKY |  | CHAR | 15 | 0 | Bank key of our bank |
| PSTL2 |  | PSTL2 |  | CHAR | 10 | 0 | P.O. Box Postal Code |
| ABSBU |  | ABSBU | T001 | CHAR | 4 | 0 | Sending company code |
| RBET2 |  | RBET2 |  | CURR | 13 | 2 | Amount Paid in Second Local Currency |
| RBET3 |  | RBET3 |  | CURR | 13 | 2 | Amount Paid in Third Local Currency |
| RSKO2 |  | RSKO2 |  | CURR | 13 | 2 | Payment Transaction Total Discount in Second Local Currency |
| RSKO3 |  | RSKO3 |  | CURR | 13 | 2 | Payment Transaction Total Discount in Third Local Currency |
| KURS2 |  | KURS2 |  | DEC | 9 | 5 | Exchange Rate for the Second Local Currency |
| KURS3 |  | KURS3 |  | DEC | 9 | 5 | Exchange Rate for the Third Local Currency |
| BKREF |  | BKREF |  | CHAR | 20 | 0 | Reference specifications for bank details |
| UZAWE |  | UZAWE | T042F | CHAR | 2 | 0 | Payment Method Supplement |
| ZORT2 |  | ORT02_Z |  | CHAR | 35 | 0 | Location from payee's address |
| ZTLFX |  | TELFX_Z |  | CHAR | 31 | 0 | Payee's telefax number |
| XSIWE |  | XSIWE |  | CHAR | 1 | 0 | Indicator: Bill on demand |
| ZPFOR |  | PFORT_Z |  | CHAR | 35 | 0 | City of payee's PO box |
| PERNR |  | PERNR_D |  | NUMC | 8 | 0 | Personnel Number |
| SEQNR |  | SEQC5 |  | CHAR | 5 | 0 | Sequence Number |
| BTZNR |  | BTZNR |  | RAW | 1 | 0 | Assignment of Transfers |
| AUSFD |  | AUSFD |  | DATS | 8 | 0 | Due date of the paid items |
| AUGDT |  | AUGDT |  | DATS | 8 | 0 | Clearing Date |
| EDIAV |  | EDIAV |  | CHAR | 1 | 0 | EDI Payment Advice Status |
| IDOC_NUM_AVIS |  | EDI_DOCNUM |  | NUMC | 16 | 0 | IDoc number |
| EDIBN |  | EDIBN |  | CHAR | 1 | 0 | EDI Payment Order Status |
| IDOC_NUM |  | EDI_DOCNUM |  | NUMC | 16 | 0 | IDoc number |
| ZTELF |  | TELFN_Z |  | CHAR | 20 | 0 | Payee telephone number |
| ZTELX |  | TELEX_Z |  | CHAR | 30 | 0 | Payee telex number |
| KOINH |  | KOINH_FI |  | CHAR | 60 | 0 | Account Holder Name |
| DTWS1 |  | DTAT16 |  | NUMC | 2 | 0 | Instruction key 1 |
| DTWS2 |  | DTAT17 |  | NUMC | 2 | 0 | Instruction key 2 |
| DTWS3 |  | DTAT18 |  | NUMC | 2 | 0 | Instruction key 3 |
| DTWS4 |  | DTAT19 |  | NUMC | 2 | 0 | Instruction key 4 |
| ZSTC1 |  | STCD1_Z |  | CHAR | 16 | 0 | Payee's tax number 1 |
| KIDNO |  | KIDNO |  | CHAR | 30 | 0 | Payment Reference |
| PYORD |  | PYORD |  | CHAR | 10 | 0 | Payment Order |
| REGIO |  | REGIO |  | CHAR | 3 | 0 | Region (State, Province, County) |
| TEXT |  | TEXT |  | CHAR | 29 | 0 | Text field |
| BTYP1 |  | BNTYP |  | CHAR | 1 | 0 | Type of bank in a bank chain (correspondent, intermediary) |
| BNKS1 |  | BANKS |  | CHAR | 3 | 0 | Bank country key |
| BNKL1 |  | BANKK |  | CHAR | 15 | 0 | Bank Keys |
| BNKN1 |  | BANKN |  | CHAR | 18 | 0 | Bank account number |
| BKON1 |  | BKONT |  | CHAR | 2 | 0 | Bank Control Key |
| BKRF1 |  | BKREF |  | CHAR | 20 | 0 | Reference specifications for bank details |
| IBAN1 |  | IBAN |  | CHAR | 34 | 0 | IBAN (International Bank Account Number) |
| BTYP2 |  | BNTYP |  | CHAR | 1 | 0 | Type of bank in a bank chain (correspondent, intermediary) |
| BNKS2 |  | BANKS |  | CHAR | 3 | 0 | Bank country key |
| BNKL2 |  | BANKK |  | CHAR | 15 | 0 | Bank Keys |
| BNKN2 |  | BANKN |  | CHAR | 18 | 0 | Bank account number |
| BKON2 |  | BKONT |  | CHAR | 2 | 0 | Bank Control Key |
| BKRF2 |  | BKREF |  | CHAR | 20 | 0 | Reference specifications for bank details |
| IBAN2 |  | IBAN |  | CHAR | 34 | 0 | IBAN (International Bank Account Number) |
| BTYP3 |  | BNTYP |  | CHAR | 1 | 0 | Type of bank in a bank chain (correspondent, intermediary) |
| BNKS3 |  | BANKS |  | CHAR | 3 | 0 | Bank country key |
| BNKL3 |  | BANKK |  | CHAR | 15 | 0 | Bank Keys |
| BNKN3 |  | BANKN |  | CHAR | 18 | 0 | Bank account number |
| BKON3 |  | BKONT |  | CHAR | 2 | 0 | Bank Control Key |
| BKRF3 |  | BKREF |  | CHAR | 20 | 0 | Reference specifications for bank details |
| IBAN3 |  | IBAN |  | CHAR | 34 | 0 | IBAN (International Bank Account Number) |
| SAKNR |  | SAKNR |  | CHAR | 10 | 0 | G/L Account Number |
| HKONT |  | HKONT |  | CHAR | 10 | 0 | General Ledger Account |
| ALEBN |  | ALEBN |  | CHAR | 1 | 0 | ALE IDoc Distribution Status of Payment Data |
| XKDFB |  | XKDFB_042E |  | CHAR | 1 | 0 | Do not Post any Exchange Rate Differences |
| SRTBP |  | BUPLA |  | CHAR | 4 | 0 | Business Place |
| FPM_KEY |  | FPM_KEY |  | CHAR | 15 | 0 | Rundate, ID, and Default Indicator Concatenated |
| GRPNO |  | GRPNO_FPM |  | INT4 | 10 | 0 | Grouping Criterium for Payments |
| SRTF1 |  | SRTF1N_FPM |  | CHAR | 38 | 0 | Format-specific sorting of payments incl. sequence nuber |
| SRTF2 |  | SRTF2N_FPM |  | CHAR | 56 | 0 | User-defined sorting of payments incl. sequence number |
| SRTF3 |  | SRTF1N_FPM |  | CHAR | 38 | 0 | Format-specific sorting of payments incl. sequence nuber |
| XCORR |  | XCORR_FPM |  | CHAR | 1 | 0 | Indicator: Payment Correspondence |
| XAVIS |  | XAVIS_FPM |  | CHAR | 1 | 0 | Indicator: Separate Payment Advice |
| XCOPM |  | XCOPM_FPM |  | CHAR | 1 | 0 | Payment Medium for Business Partner (Correspondence) |
| DORIGIN |  | FIBL_DORIGIN |  | CHAR | 8 | 0 | Grouping Origin |
| RFTTRN |  | RFTTRN_BF |  | CHAR | 20 | 0 | Payment code |
| ZADNR |  | ADRNR_Z |  | CHAR | 10 | 0 | Payee's Address Number |
| ADRNR |  | AD_ADDRNUM |  | CHAR | 10 | 0 | Address number |
| ZIBAN |  | DZIBAN |  | CHAR | 34 | 0 | IBAN of the Payee |
| MGUID |  | SEPA_MGUID |  | RAW | 16 | 0 | SEPA Mandate: GUID of Mandate |
| SEQ_TYPE |  | SEPA_SEQ_TYPE |  | CHAR | 4 | 0 | SEPA: Sequence Type |
| INST_CODE |  | FSEPA_INST_CODE |  | CHAR | 4 | 0 | Local Instrument Code (Direct Debit Type) |
| PURP_CODE |  | FPM_PURP_CODE |  | CHAR | 4 | 0 | SEPA Purpose Code: Classification of a Payment/Debit Memo |
| XMLST |  | XMLST_AVIS |  | CHAR | 1 | 0 | Status of XML Payment Advice |
| TIMESTAMP_AVIS |  | TIMESTAMP_AVIS |  | DEC | 15 | 0 | Time Stamp for Sending XML Payment Advice |
| FM_STATUS |  | FM_PAY_STA |  | CHAR | 1 | 0 | Availability Status for a Payment |
| FILE_NBR |  | FMFG_FILE_NO |  | NUMC | 6 | 0 | Key for multiple files from single Payment Program Print |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| ABSBU | REGUH | MANDT | T001 | MANDT |
| ABSBU | REGUH | ABSBU | T001 | BUKRS |
| ABWAE | REGUH | MANDT | TCURC | MANDT |
| ABWAE | REGUH | ABWAE | TCURC | WAERS |
| BUSAB | REGUH | MANDT | T001S | MANDT |
| BUSAB | REGUH | ABSBU | T001S | BUKRS |
| BUSAB | REGUH | BUSAB | T001S | BUSAB |
| HBKID | REGUH | MANDT | T012 | MANDT |
| HBKID | REGUH | ZBUKR | T012 | BUKRS |
| HBKID | REGUH | HBKID | T012 | HBKID |
| HBKIW | REGUH | MANDT | T012 | MANDT |
| HBKIW | REGUH | ZBUKR | T012 | BUKRS |
| HBKIW | REGUH | HBKIW | T012 | HBKID |
| HKTID | REGUH | HKTID | T012K | HKTID |
| HKTID | REGUH | MANDT | T012K | MANDT |
| HKTID | REGUH | ZBUKR | T012K | BUKRS |
| HKTID | REGUH | HBKID | T012K | HBKID |
| HKTIW | REGUH | MANDT | T012K | MANDT |
| HKTIW | REGUH | ZBUKR | T012K | BUKRS |
| HKTIW | REGUH | HBKID | T012K | HBKID |
| HKTIW | REGUH | HKTIW | T012K | HKTID |
| KUNNR | REGUH | MANDT | KNA1 | MANDT |
| KUNNR | REGUH | KUNNR | KNA1 | KUNNR |
| LAND1 | REGUH | MANDT | T005 | MANDT |
| LAND1 | REGUH | LAND1 | T005 | LAND1 |
| LIFNR | REGUH | MANDT | LFA1 | MANDT |
| LIFNR | REGUH | LIFNR | LFA1 | LIFNR |
| MANDT | REGUH | MANDT | T000 | MANDT |
| RZAWE | REGUH | MANDT | T042Z | MANDT |
| RZAWE | T001 | LAND1 | T042Z | LAND1 |
| RZAWE | REGUH | RZAWE | T042Z | ZLSCH |
| SRTGB | REGUH | MANDT | TGSB | MANDT |
| SRTGB | REGUH | SRTGB | TGSB | GSBER |
| UBHKT | REGUH | UBHKT | SKB1 | SAKNR |
| UBHKT | REGUH | MANDT | SKB1 | MANDT |
| UBHKT | REGUH | ZBUKR | SKB1 | BUKRS |
| UBNKS | REGUH | MANDT | T005 | MANDT |
| UBNKS | REGUH | UBNKS | T005 | LAND1 |
| UZAWE | REGUH | MANDT | T042F | MANDT |
| UZAWE | REGUH | UZAWE | T042F | UZAWE |
| WAERS | REGUH | MANDT | TCURC | MANDT |
| WAERS | REGUH | WAERS | TCURC | WAERS |
| ZBNKS | REGUH | MANDT | T005 | MANDT |
| ZBNKS | REGUH | ZBNKS | T005 | LAND1 |
| ZBUKR | REGUH | ZBUKR | T001 | BUKRS |
| ZBUKR | REGUH | MANDT | T001 | MANDT |
| ZLAND | REGUH | MANDT | T005 | MANDT |
| ZLAND | REGUH | ZLAND | T005 | LAND1 |
| ZLSPR | REGUH | MANDT | T008 | MANDT |
| ZLSPR | REGUH | ZLSPR | T008 | ZAHLS |
| ZREGI | REGUH | MANDT | T005S | MANDT |
| ZREGI | REGUH | ZLAND | T005S | LAND1 |
| ZREGI | REGUH | ZREGI | T005S | BLAND |
| ZSPRA | REGUH | ZSPRA | T002 | SPRAS |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/reguh.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
