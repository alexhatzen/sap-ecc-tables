---
table_name: KNB1
module: FI
short_description: "Customer Master (Company Code)"
source_url: https://leanx.eu/en/sap/table/knb1.html
scraped_date: 2026-07-27
field_count: 78
key_field_count: 3
fk_relationship_count: 70
---

# KNB1 — Customer Master (Company Code)

## Overview
KNB1 (Customer Master (Company Code)) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link KNB1 to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| KUNNR | Y | KUNNR | KNA1 | CHAR | 10 | 0 | Customer Number |
| BUKRS | Y | BUKRS | T001 | CHAR | 4 | 0 | Company Code |
| PERNR |  | PERNR_D |  | NUMC | 8 | 0 | Personnel Number |
| ERDAT |  | ERDAT_RF |  | DATS | 8 | 0 | Date on which the Record Was Created |
| ERNAM |  | ERNAM_RF |  | CHAR | 12 | 0 | Name of Person who Created the Object |
| SPERR |  | SPERB_B |  | CHAR | 1 | 0 | Posting block for company code |
| LOEVM |  | LOEVM_B |  | CHAR | 1 | 0 | Deletion Flag for Master Record (Company Code Level) |
| ZUAWA |  | DZUAWA | TZUN | CHAR | 3 | 0 | Key for sorting according to assignment numbers |
| BUSAB |  | BUSAB | T001S | CHAR | 2 | 0 | Accounting clerk |
| AKONT |  | AKONT | SKB1 | CHAR | 10 | 0 | Reconciliation Account in General Ledger |
| BEGRU |  | BRGRU |  | CHAR | 4 | 0 | Authorization Group |
| KNRZE |  | KNRZE | KNA1 | CHAR | 10 | 0 | Head office account number (in branch accounts) |
| KNRZB |  | KNRZB | KNA1 | CHAR | 10 | 0 | Account number of an alternative payer |
| ZAMIM |  | DZAMIM |  | CHAR | 1 | 0 | Indicator: Payment notice to customer (with cleared items)? |
| ZAMIV |  | DZAMIV |  | CHAR | 1 | 0 | Indicator: payment notice to sales department? |
| ZAMIR |  | DZAMIR |  | CHAR | 1 | 0 | Indicator: payment notice to legal department? |
| ZAMIB |  | DZAMIB |  | CHAR | 1 | 0 | Indicator: Payment notice to the accounting department ? |
| ZAMIO |  | DZAMIO |  | CHAR | 1 | 0 | Indicator: payment notice to customer (w/o cleared items)? |
| ZWELS |  | DZWELS |  | CHAR | 10 | 0 | List of the Payment Methods to be Considered |
| XVERR |  | XVERR_KNB1 |  | CHAR | 1 | 0 | Indicator: Clearing between customer and vendor ? |
| ZAHLS |  | DZAHLS | T008 | CHAR | 1 | 0 | Block Key for Payment |
| ZTERM |  | DZTERM |  | CHAR | 4 | 0 | Terms of Payment Key |
| WAKON |  | WAKON |  | CHAR | 4 | 0 | Terms of payment key for bill of exchange charges |
| VZSKZ |  | VZSKZ | T056 | CHAR | 2 | 0 | Interest calculation indicator |
| ZINDT |  | DZINDT |  | DATS | 8 | 0 | Key date of the last interest calculation |
| ZINRT |  | DZINRT |  | NUMC | 2 | 0 | Interest calculation frequency in months |
| EIKTO |  | EIKTO_D |  | CHAR | 12 | 0 | Our account number at customer |
| ZSABE |  | DZSABE_D |  | CHAR | 15 | 0 | User at customer |
| KVERM |  | KVERM |  | CHAR | 30 | 0 | Memo |
| FDGRV |  | FDGRV | T035 | CHAR | 10 | 0 | Planning group |
| VRBKZ |  | VRBKZ |  | CHAR | 2 | 0 | Export credit insurance institution number |
| VLIBB |  | VLIBB |  | CURR | 13 | 2 | Amount Insured |
| VRSZL |  | VRSZL |  | DEC | 3 | 0 | Insurance lead months |
| VRSPR |  | VRSPR |  | DEC | 3 | 0 | Deductible percentage rate |
| VRSNR |  | VRSNR |  | CHAR | 10 | 0 | Insurance number |
| VERDT |  | VERDT |  | DATS | 8 | 0 | Insurance validity date |
| PERKZ |  | PERKZ_KNB1 |  | CHAR | 1 | 0 | Collective invoice variant |
| XDEZV |  | XDEZV |  | CHAR | 1 | 0 | Indicator: Local processing? |
| XAUSZ |  | XAUSZ | T048K | CHAR | 1 | 0 | Indicator for periodic account statements |
| WEBTR |  | WEBTR |  | CURR | 13 | 2 | Bill of exchange limit (in local currency) |
| REMIT |  | REMIT | KNA1 | CHAR | 10 | 0 | Next payee |
| DATLZ |  | DATLZ |  | DATS | 8 | 0 | Date of the last interest calculation run |
| XZVER |  | XZVER |  | CHAR | 1 | 0 | Indicator: Record Payment History ? |
| TOGRU |  | TOGRU | T043G | CHAR | 4 | 0 | Tolerance group for the business partner/G/L account |
| KULTG |  | KULTG |  | DEC | 3 | 0 | Probable time until check is paid |
| HBKID |  | HBKID | T012 | CHAR | 5 | 0 | Short Key for a House Bank |
| XPORE |  | XPORE |  | CHAR | 1 | 0 | Indicator: Pay all items separately ? |
| BLNKZ |  | BLNKZ |  | CHAR | 2 | 0 | Subsidy indicator for determining the reduction rates |
| ALTKN |  | ALTKN |  | CHAR | 10 | 0 | Previous Master Record Number |
| ZGRUP |  | DZGRUP | TZGR | CHAR | 2 | 0 | Key for Payment Grouping |
| URLID |  | URLID | T052A | CHAR | 4 | 0 | Short Key for Known/Negotiated Leave |
| MGRUP |  | MGRUP | T047R | CHAR | 2 | 0 | Key for dunning notice grouping |
| LOCKB |  | LOCKB | T049L | CHAR | 7 | 0 | Key of the Lockbox to Which the Customer Is To Pay |
| UZAWE |  | UZAWE | T042F | CHAR | 2 | 0 | Payment Method Supplement |
| EKVBD |  | EKVBD | KNA1 | CHAR | 10 | 0 | Account Number of Buying Group |
| SREGL |  | SREGL | T053A | CHAR | 3 | 0 | Selection Rule for Payment Advices |
| XEDIP |  | XEDIP |  | CHAR | 1 | 0 | Indicator: Send Payment Advices by EDI |
| FRGRP |  | FRGRP | VBWF08 | CHAR | 4 | 0 | Release Approval Group |
| VRSDG |  | VRSDG | T053V | CHAR | 3 | 0 | Reason Code Conversion Version |
| TLFXS |  | TLFXS |  | CHAR | 31 | 0 | Accounting clerk's fax number at the customer/vendor |
| INTAD |  | INTAD |  | CHAR | 130 | 0 | Internet address of partner company clerk |
| XKNZB |  | XKNZB |  | CHAR | 1 | 0 | Indicator: Alternative payer using account number |
| GUZTE |  | GUZTE |  | CHAR | 4 | 0 | Payment Terms Key for Credit Memos |
| GRICD |  | J_1AGICD_D | J_1AGICD | CHAR | 2 | 0 | Activity Code for Gross Income Tax |
| GRIDT |  | J_1ADTYP_D | J_1ADTYP | CHAR | 2 | 0 | Distribution Type for Employment Tax |
| WBRSL |  | WBRSL | T044G | CHAR | 2 | 0 | Value Adjustment Key |
| CONFS |  | CONFS_B |  | CHAR | 1 | 0 | Status of Change Authorization (Company Code Level) |
| UPDAT |  | UPDAT_RF |  | DATS | 8 | 0 | Date on Which the Changes Were Confirmed |
| UPTIM |  | UPTIM_RF |  | TIMS | 6 | 0 | Time of Last Change Confirmation |
| NODEL |  | NODEL_B |  | CHAR | 1 | 0 | Deletion bock for master record (company code level) |
| TLFNS |  | TLFNS |  | CHAR | 30 | 0 | Accounting clerk's telephone number at business partner |
| CESSION_KZ |  | CESSION_KZ | TCESSION | CHAR | 2 | 0 | Accounts Receivable Pledging Indicator |
| AVSND |  | AVSND |  | CHAR | 1 | 0 | Indicator: Send Payment Advice by XML |
| AD_HASH |  | ADHASH |  | CHAR | 10 | 0 | E-Mail Address for Avis: Hash Value |
| QLAND |  | QLAND | T005Q | CHAR | 3 | 0 | Withholding Tax Country Key |
| GMVKZD |  | GMVKZD |  | CHAR | 1 | 0 | Customer is in execution |
| INTERCOCD |  | OIU_INTERCOCD | T001 | CHAR | 4 | 0 | Intercompany code |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| AKONT | KNB1 | MANDT | SKB1 | MANDT |
| AKONT | KNB1 | BUKRS | SKB1 | BUKRS |
| AKONT | KNB1 | AKONT | SKB1 | SAKNR |
| BUKRS | KNB1 | MANDT | T001 | MANDT |
| BUKRS | KNB1 | BUKRS | T001 | BUKRS |
| BUSAB | KNB1 | MANDT | T001S | MANDT |
| BUSAB | KNB1 | BUKRS | T001S | BUKRS |
| BUSAB | KNB1 | BUSAB | T001S | BUSAB |
| CESSION_KZ | KNB1 | BUKRS | TCESSION | COMPANY |
| CESSION_KZ | KNB1 | CESSION_KZ | TCESSION | CESSION_KZ |
| CESSION_KZ | KNB1 | MANDT | TCESSION | CLIENT |
| EKVBD | KNB1 | MANDT | KNA1 | MANDT |
| EKVBD | KNB1 | EKVBD | KNA1 | KUNNR |
| FDGRV | KNB1 | MANDT | T035 | MANDT |
| FDGRV | KNB1 | FDGRV | T035 | GRUPP |
| FRGRP | KNB1 | MANDT | VBWF08 | MANDT |
| FRGRP | KNB1 | FRGRP | VBWF08 | FRGRP |
| GRICD | KNB1 | MANDT | J_1AGICD | MANDT |
| GRICD | T001 | LAND1 | J_1AGICD | LAND1 |
| GRICD | KNB1 | GRICD | J_1AGICD | J_1AGICD |
| GRIDT | KNB1 | MANDT | J_1ADTYP | MANDT |
| GRIDT | KNB1 | BUKRS | J_1ADTYP | BUKRS |
| GRIDT | KNB1 | GRIDT | J_1ADTYP | J_1ADTYP |
| HBKID | KNB1 | MANDT | T012 | MANDT |
| HBKID | KNB1 | BUKRS | T012 | BUKRS |
| HBKID | KNB1 | HBKID | T012 | HBKID |
| INTERCOCD | SYST | MANDT | T001 | MANDT |
| INTERCOCD | KNB1 | INTERCOCD | T001 | BUKRS |
| KNRZB | KNB1 | MANDT | KNA1 | MANDT |
| KNRZB | KNB1 | KNRZB | KNA1 | KUNNR |
| KNRZE | KNB1 | KNRZE | KNA1 | KUNNR |
| KNRZE | KNB1 | MANDT | KNA1 | MANDT |
| KUNNR | KNB1 | MANDT | KNA1 | MANDT |
| KUNNR | KNB1 | KUNNR | KNA1 | KUNNR |
| LOCKB | KNB1 | LOCKB | T049L | LOCKB |
| LOCKB | KNB1 | MANDT | T049L | MANDT |
| LOCKB | KNB1 | BUKRS | T049L | BUKRS |
| MANDT | KNB1 | MANDT | T000 | MANDT |
| MGRUP | KNB1 | MANDT | T047R | MANDT |
| MGRUP | KNB1 | MGRUP | T047R | MGRUP |
| QLAND | SYST | MANDT | T005Q | MANDT |
| QLAND | T001 | LAND1 | T005Q | LAND1 |
| QLAND | KNB1 | QLAND | T005Q | QLAND |
| REMIT | KNB1 | MANDT | KNA1 | MANDT |
| REMIT | KNB1 | REMIT | KNA1 | KUNNR |
| SREGL | KNB1 | MANDT | T053A | MANDT |
| SREGL | KNB1 | SREGL | T053A | SREGL |
| TOGRU | KNB1 | MANDT | T043G | MANDT |
| TOGRU | KNB1 | BUKRS | T043G | BUKRS |
| TOGRU | KNB1 | TOGRU | T043G | TOGRU |
| URLID | KNB1 | MANDT | T052A | MANDT |
| URLID | KNB1 | URLID | T052A | URLID |
| UZAWE | KNB1 | UZAWE | T042F | UZAWE |
| UZAWE | KNB1 | MANDT | T042F | MANDT |
| VRSDG | KNB1 | MANDT | T053V | MANDT |
| VRSDG | KNB1 | VRSDG | T053V | VRSDG |
| VZSKZ | KNB1 | MANDT | T056 | MANDT |
| VZSKZ | KNB1 | VZSKZ | T056 | VZSKZ |
| WBRSL | KNB1 | WBRSL | T044G | WBRSL |
| WBRSL | * |  | T044G | BWBER |
| WBRSL | * |  | T044G | LAND1 |
| WBRSL | * |  | T044G | OVDUE |
| WBRSL | * |  | T044G | FUTURE |
| WBRSL | KNB1 | MANDT | T044G | MANDT |
| XAUSZ | KNB1 | MANDT | T048K | MANDT |
| XAUSZ | KNB1 | XAUSZ | T048K | XAUSZ |
| ZAHLS | KNB1 | MANDT | T008 | MANDT |
| ZAHLS | KNB1 | ZAHLS | T008 | ZAHLS |
| ZGRUP | KNB1 | ZGRUP | TZGR | ZGRUP |
| ZUAWA | KNB1 | ZUAWA | TZUN | ZUAWA |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/knb1.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
