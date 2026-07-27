---
table_name: LFB1
module: FI
short_description: "Vendor Master (Company Code)"
source_url: https://leanx.eu/en/sap/table/lfb1.html
scraped_date: 2026-07-27
field_count: 81
key_field_count: 3
fk_relationship_count: 59
---

# LFB1 — Vendor Master (Company Code)

## Overview
LFB1 (Vendor Master (Company Code)) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link LFB1 to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| LIFNR | Y | LIFNR | LFA1 | CHAR | 10 | 0 | Account Number of Vendor or Creditor |
| BUKRS | Y | BUKRS | T001 | CHAR | 4 | 0 | Company Code |
| PERNR |  | PERNR_D |  | NUMC | 8 | 0 | Personnel Number |
| ERDAT |  | ERDAT_RF |  | DATS | 8 | 0 | Date on which the Record Was Created |
| ERNAM |  | ERNAM_RF |  | CHAR | 12 | 0 | Name of Person who Created the Object |
| SPERR |  | SPERB_B |  | CHAR | 1 | 0 | Posting block for company code |
| LOEVM |  | LOEVM_B |  | CHAR | 1 | 0 | Deletion Flag for Master Record (Company Code Level) |
| ZUAWA |  | DZUAWA | TZUN | CHAR | 3 | 0 | Key for sorting according to assignment numbers |
| AKONT |  | AKONT | SKB1 | CHAR | 10 | 0 | Reconciliation Account in General Ledger |
| BEGRU |  | BRGRU |  | CHAR | 4 | 0 | Authorization Group |
| VZSKZ |  | VZSKZ | T056 | CHAR | 2 | 0 | Interest calculation indicator |
| ZWELS |  | DZWELS |  | CHAR | 10 | 0 | List of the Payment Methods to be Considered |
| XVERR |  | XVERR_LFB1 |  | CHAR | 1 | 0 | Indicator: Clearing between customer and vendor? |
| ZAHLS |  | DZAHLS | T008 | CHAR | 1 | 0 | Block Key for Payment |
| ZTERM |  | DZTERM |  | CHAR | 4 | 0 | Terms of Payment Key |
| EIKTO |  | EIKTO_K |  | CHAR | 12 | 0 | Our account number with the vendor |
| ZSABE |  | DZSABE_K |  | CHAR | 15 | 0 | Clerk at vendor |
| KVERM |  | KVERM |  | CHAR | 30 | 0 | Memo |
| FDGRV |  | FDGRV | T035 | CHAR | 10 | 0 | Planning group |
| BUSAB |  | BUSAB | T001S | CHAR | 2 | 0 | Accounting clerk |
| LNRZE |  | LNRZE | LFA1 | CHAR | 10 | 0 | Head office account number |
| LNRZB |  | LNRZB | LFA1 | CHAR | 10 | 0 | Account number of the alternative payee |
| ZINDT |  | DZINDT |  | DATS | 8 | 0 | Key date of the last interest calculation |
| ZINRT |  | DZINRT |  | NUMC | 2 | 0 | Interest calculation frequency in months |
| DATLZ |  | DATLZ |  | DATS | 8 | 0 | Date of the last interest calculation run |
| XDEZV |  | XDEZV |  | CHAR | 1 | 0 | Indicator: Local processing? |
| WEBTR |  | WEBTR |  | CURR | 13 | 2 | Bill of exchange limit (in local currency) |
| KULTG |  | KULTG |  | DEC | 3 | 0 | Probable time until check is paid |
| REPRF |  | REPRF |  | CHAR | 1 | 0 | Check Flag for Double Invoices or Credit Memos |
| TOGRU |  | TOGRU | T043G | CHAR | 4 | 0 | Tolerance group for the business partner/G/L account |
| HBKID |  | HBKID | T012 | CHAR | 5 | 0 | Short Key for a House Bank |
| XPORE |  | XPORE |  | CHAR | 1 | 0 | Indicator: Pay all items separately ? |
| QSZNR |  | QSZNR |  | CHAR | 10 | 0 | Certificate Number of the Withholding Tax Exemption |
| QSZDT |  | QSZDT |  | DATS | 8 | 0 | Validity Date for Withholding Tax Exemption Certificate |
| QSSKZ |  | QSSKZ |  | CHAR | 2 | 0 | Withholding Tax Code |
| BLNKZ |  | BLNKZ |  | CHAR | 2 | 0 | Subsidy indicator for determining the reduction rates |
| MINDK |  | MINDK | T059M | CHAR | 3 | 0 | Minority Indicators |
| ALTKN |  | ALTKN |  | CHAR | 10 | 0 | Previous Master Record Number |
| ZGRUP |  | DZGRUP | TZGR | CHAR | 2 | 0 | Key for Payment Grouping |
| MGRUP |  | MGRUP | T047R | CHAR | 2 | 0 | Key for dunning notice grouping |
| UZAWE |  | UZAWE | T042F | CHAR | 2 | 0 | Payment Method Supplement |
| QSREC |  | QSREC | T059A | CHAR | 2 | 0 | Vendor Recipient Type |
| QSBGR |  | QSBGR |  | CHAR | 1 | 0 | Authority for Exemption from Withholding Tax |
| QLAND |  | QLAND | T005Q | CHAR | 3 | 0 | Withholding Tax Country Key |
| XEDIP |  | XEDIP |  | CHAR | 1 | 0 | Indicator: Send Payment Advices by EDI |
| FRGRP |  | FRGRP | VBWF08 | CHAR | 4 | 0 | Release Approval Group |
| TOGRR |  | TOGRR | T169L | CHAR | 4 | 0 | Tolerance group; Invoice Verification |
| TLFXS |  | TLFXS |  | CHAR | 31 | 0 | Accounting clerk's fax number at the customer/vendor |
| INTAD |  | INTAD |  | CHAR | 130 | 0 | Internet address of partner company clerk |
| XLFZB |  | XLFZB |  | CHAR | 1 | 0 | Indicator: Alternative payee using account number |
| GUZTE |  | GUZTE |  | CHAR | 4 | 0 | Payment Terms Key for Credit Memos |
| GRICD |  | J_1AGICD_D | J_1AGICD | CHAR | 2 | 0 | Activity Code for Gross Income Tax |
| GRIDT |  | J_1ADTYP_D | J_1ADTYP | CHAR | 2 | 0 | Distribution Type for Employment Tax |
| XAUSZ |  | XAUSZ | T048K | CHAR | 1 | 0 | Indicator for periodic account statements |
| CERDT |  | CERDT |  | DATS | 8 | 0 | Certification date |
| CONFS |  | CONFS_B |  | CHAR | 1 | 0 | Status of Change Authorization (Company Code Level) |
| UPDAT |  | UPDAT_RF |  | DATS | 8 | 0 | Date on Which the Changes Were Confirmed |
| UPTIM |  | UPTIM_RF |  | TIMS | 6 | 0 | Time of Last Change Confirmation |
| NODEL |  | NODEL_B |  | CHAR | 1 | 0 | Deletion bock for master record (company code level) |
| TLFNS |  | TLFNS |  | CHAR | 30 | 0 | Accounting clerk's telephone number at business partner |
| AVSND |  | AVSND |  | CHAR | 1 | 0 | Indicator: Send Payment Advice by XML |
| AD_HASH |  | ADHASH |  | CHAR | 10 | 0 | E-Mail Address for Avis: Hash Value |
| J_SC_SUBCONTYPE |  | /SAPNEA/J_SC_SUBCONTYPE |  | CHAR | 1 | 0 | Subcontractor Type |
| J_SC_COMPDATE |  | /SAPNEA/J_SC_COMPLETIONDATE |  | NUMC | 3 | 0 | Completion Date Of Inspection |
| J_SC_OFFSM |  | /SAPNEA/J_SC_OFFSM |  | CHAR | 1 | 0 | Offset Method |
| J_SC_OFFSR |  | /SAPNEA/J_SC_OFFSR |  | NUMC | 3 | 0 | Offset Percentage |
| BASIS_PNT |  | FMBASIS_POINTS |  | DEC | 6 | 3 | Average daily basis points for purchase cards |
| GMVKZK |  | GMVKZK |  | CHAR | 1 | 0 | Vendor is in execution |
| INTERCOCD |  | OIU_INTERCOCD | T001 | CHAR | 4 | 0 | Intercompany code |
| RSTR_CHG_FL |  | OIU_RSTR_CHG_FL |  | CHAR | 1 | 0 | Restricted Mass-transaction flag |
| CHECK_FLAG |  | OIU_CHECK_FLAG |  | CHAR | 1 | 0 | ID that the owner's check needs to be printed 1st. |
| OVRD_RCPMT |  | OIU_OVRD_RCPMT |  | CHAR | 1 | 0 | Override Recoupment Flag |
| MIN_PAY |  | OIU_MIN_PAY |  | CURR | 6 | 2 | Mininum Payment Amount |
| PAY_FRQ_CD |  | OIU_PAY_FRQ_CD |  | CHAR | 2 | 0 | Payment Frequency Code |
| RECOUP_PC |  | OIU_RECOUP_PC |  | DEC | 5 | 2 | Recoupment Percentage |
| ALLOT_MTH_CD |  | OIU_ALLOT_MTH_CD |  | CHAR | 2 | 0 | Allotee Payment Method Code |
| ESCH_CD |  | OIU_ESCH_CD |  | CHAR | 1 | 0 | Escheat Code |
| ESCHEAT_DT |  | OIU_ESCH_DT |  | DATS | 8 | 0 | Escheat Date - Owner was put into escheat |
| PREPAY_RELEVANT |  | WRF_PREPAY_RELEVANT |  | CHAR | 1 | 0 | Prepayment Relevance (Vendor Master) |
| ASSIGN_TEST |  | WRF_MRM_ASSIGN_GROUP | WRF_ASSIGN_GRP | CHAR | 4 | 0 | Assignment Test Group |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| AKONT | LFB1 | MANDT | SKB1 | MANDT |
| AKONT | LFB1 | BUKRS | SKB1 | BUKRS |
| AKONT | LFB1 | AKONT | SKB1 | SAKNR |
| ASSIGN_TEST | SYST | MANDT | WRF_ASSIGN_GRP | MANDT |
| ASSIGN_TEST | * |  | WRF_ASSIGN_GRP | BUKRS |
| ASSIGN_TEST | LFB1 | ASSIGN_TEST | WRF_ASSIGN_GRP | ASSIGN_GROUP |
| BUKRS | LFB1 | MANDT | T001 | MANDT |
| BUKRS | LFB1 | BUKRS | T001 | BUKRS |
| BUSAB | LFB1 | BUSAB | T001S | BUSAB |
| BUSAB | LFB1 | MANDT | T001S | MANDT |
| BUSAB | LFB1 | BUKRS | T001S | BUKRS |
| FDGRV | LFB1 | FDGRV | T035 | GRUPP |
| FDGRV | LFB1 | MANDT | T035 | MANDT |
| FRGRP | LFB1 | MANDT | VBWF08 | MANDT |
| FRGRP | LFB1 | FRGRP | VBWF08 | FRGRP |
| GRICD | LFB1 | MANDT | J_1AGICD | MANDT |
| GRICD | T001 | LAND1 | J_1AGICD | LAND1 |
| GRICD | LFB1 | GRICD | J_1AGICD | J_1AGICD |
| GRIDT | LFB1 | MANDT | J_1ADTYP | MANDT |
| GRIDT | LFB1 | BUKRS | J_1ADTYP | BUKRS |
| GRIDT | LFB1 | GRIDT | J_1ADTYP | J_1ADTYP |
| HBKID | LFB1 | MANDT | T012 | MANDT |
| HBKID | LFB1 | BUKRS | T012 | BUKRS |
| HBKID | LFB1 | HBKID | T012 | HBKID |
| INTERCOCD | SYST | MANDT | T001 | MANDT |
| INTERCOCD | LFB1 | INTERCOCD | T001 | BUKRS |
| LIFNR | LFB1 | MANDT | LFA1 | MANDT |
| LIFNR | LFB1 | LIFNR | LFA1 | LIFNR |
| LNRZB | LFB1 | MANDT | LFA1 | MANDT |
| LNRZB | LFB1 | LNRZB | LFA1 | LIFNR |
| LNRZE | LFB1 | LNRZE | LFA1 | LIFNR |
| LNRZE | LFB1 | MANDT | LFA1 | MANDT |
| MANDT | LFB1 | MANDT | T000 | MANDT |
| MGRUP | LFB1 | MANDT | T047R | MANDT |
| MGRUP | LFB1 | MGRUP | T047R | MGRUP |
| MINDK | LFB1 | MINDK | T059M | MINDK |
| MINDK | LFB1 | MANDT | T059M | MANDT |
| QLAND | LFB1 | MANDT | T005Q | MANDT |
| QLAND | T001 | LAND1 | T005Q | LAND1 |
| QLAND | LFB1 | QLAND | T005Q | QLAND |
| QSREC | LFB1 | MANDT | T059A | MANDT |
| QSREC | T001 | LAND1 | T059A | LAND1 |
| QSREC | LFB1 | QSREC | T059A | QSREC |
| TOGRR | LFB1 | MANDT | T169L | MANDT |
| TOGRR | LFB1 | BUKRS | T169L | BUKRS |
| TOGRR | LFB1 | TOGRR | T169L | TOGRR |
| TOGRU | LFB1 | MANDT | T043G | MANDT |
| TOGRU | LFB1 | BUKRS | T043G | BUKRS |
| TOGRU | LFB1 | TOGRU | T043G | TOGRU |
| UZAWE | LFB1 | MANDT | T042F | MANDT |
| UZAWE | LFB1 | UZAWE | T042F | UZAWE |
| VZSKZ | LFB1 | VZSKZ | T056 | VZSKZ |
| VZSKZ | LFB1 | MANDT | T056 | MANDT |
| XAUSZ | LFB1 | MANDT | T048K | MANDT |
| XAUSZ | LFB1 | XAUSZ | T048K | XAUSZ |
| ZAHLS | LFB1 | ZAHLS | T008 | ZAHLS |
| ZAHLS | LFB1 | MANDT | T008 | MANDT |
| ZGRUP | LFB1 | ZGRUP | TZGR | ZGRUP |
| ZUAWA | LFB1 | ZUAWA | TZUN | ZUAWA |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/lfb1.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
