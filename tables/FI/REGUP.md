---
table_name: REGUP
module: FI
short_description: "Processed items from payment program"
source_url: https://leanx.eu/en/sap/table/regup.html
scraped_date: 2026-07-27
field_count: 191
key_field_count: 13
fk_relationship_count: 65
---

# REGUP — Processed items from payment program

## Overview
REGUP (Processed items from payment program) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link REGUP to other SAP tables.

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
| BUKRS | Y | BUKRS | T001 | CHAR | 4 | 0 | Company Code |
| BELNR | Y | BELNR_D |  | CHAR | 10 | 0 | Accounting Document Number |
| GJAHR | Y | GJAHR |  | NUMC | 4 | 0 | Fiscal Year |
| BUZEI | Y | BUZEI |  | NUMC | 3 | 0 | Number of Line Item Within Accounting Document |
| FILKD |  | FILKD |  | CHAR | 10 | 0 | Account Number of the Branch |
| ZLSCH |  | DZLSCH | T042Z | CHAR | 1 | 0 | Payment Method |
| WAERS |  | WAERS | TCURC | CUKY | 5 | 0 | Currency Key |
| HBKID |  | HBKID | T012 | CHAR | 5 | 0 | Short Key for a House Bank |
| BVTYP |  | BVTYP |  | CHAR | 4 | 0 | Partner Bank Type |
| POKEN |  | POKEN |  | CHAR | 3 | 0 | Item Indicator |
| XBLNR |  | XBLNR1 |  | CHAR | 16 | 0 | Reference Document Number |
| BLART |  | BLART | T003 | CHAR | 2 | 0 | Document Type |
| BUDAT |  | BUDAT |  | DATS | 8 | 0 | Posting Date in the Document |
| BLDAT |  | BLDAT |  | DATS | 8 | 0 | Document Date in Document |
| KOART |  | KOART |  | CHAR | 1 | 0 | Account Type |
| BSCHL |  | BSCHL | TBSL | CHAR | 2 | 0 | Posting Key |
| HKONT |  | HKONT | SKB1 | CHAR | 10 | 0 | General Ledger Account |
| SAKNR |  | SAKNR | SKB1 | CHAR | 10 | 0 | G/L Account Number |
| UMSKZ |  | UMSKZ | T074U | CHAR | 1 | 0 | Special G/L Indicator |
| UMSKS |  | UMSKS |  | CHAR | 1 | 0 | Special G/L Transaction Type |
| ZUMSK |  | DZUMSK | T074U | CHAR | 1 | 0 | Target Special G/L Indicator |
| SHKZG |  | SHKZG |  | CHAR | 1 | 0 | Debit/Credit Indicator |
| DMBTR |  | DMBTR |  | CURR | 13 | 2 | Amount in Local Currency |
| WRBTR |  | WRBTR |  | CURR | 13 | 2 | Amount in document currency |
| BDIFF |  | BDIFF |  | CURR | 13 | 2 | Valuation Difference |
| GSBER |  | GSBER | TGSB | CHAR | 4 | 0 | Business Area |
| MWSKZ |  | MWSKZ |  | CHAR | 2 | 0 | Tax on sales/purchases code |
| MWSTS |  | MWSTS |  | CURR | 13 | 2 | Tax Amount in Local Currency |
| WMWST |  | WMWST |  | CURR | 13 | 2 | Tax amount in document currency |
| MWSK1 |  | MWSKX |  | CHAR | 2 | 0 | Tax Code for Distribution |
| DMBT1 |  | DMBTX |  | CURR | 13 | 2 | Amount in Local Currency for Tax Distribution |
| WRBT1 |  | WRBTX |  | CURR | 13 | 2 | Amount in foreign currency for tax breakdown |
| MWSK2 |  | MWSKX |  | CHAR | 2 | 0 | Tax Code for Distribution |
| DMBT2 |  | DMBTX |  | CURR | 13 | 2 | Amount in Local Currency for Tax Distribution |
| WRBT2 |  | WRBTX |  | CURR | 13 | 2 | Amount in foreign currency for tax breakdown |
| MWSK3 |  | MWSKX |  | CHAR | 2 | 0 | Tax Code for Distribution |
| DMBT3 |  | DMBTX |  | CURR | 13 | 2 | Amount in Local Currency for Tax Distribution |
| WRBT3 |  | WRBTX |  | CURR | 13 | 2 | Amount in foreign currency for tax breakdown |
| SGTXT |  | SGTXT |  | CHAR | 50 | 0 | Item Text |
| ZFBDT |  | DZFBDT |  | DATS | 8 | 0 | Baseline Date for Due Date Calculation |
| ZTERM |  | DZTERM |  | CHAR | 4 | 0 | Terms of Payment Key |
| ZBD1T |  | DZBD1T |  | DEC | 3 | 0 | Cash discount days 1 |
| ZBD2T |  | DZBD2T |  | DEC | 3 | 0 | Cash discount days 2 |
| ZBD3T |  | DZBD3T |  | DEC | 3 | 0 | Net Payment Terms Period |
| ZBD1P |  | DZBD1P |  | DEC | 5 | 3 | Cash Discount Percentage 1 |
| ZBD2P |  | DZBD2P |  | DEC | 5 | 3 | Cash Discount Percentage 2 |
| SKFBT |  | SKFBT |  | CURR | 13 | 2 | Amount Eligible for Cash Discount in Document Currency |
| SKNTO |  | SKNTO |  | CURR | 13 | 2 | Cash discount amount in local currency |
| WSKTO |  | WSKTO |  | CURR | 13 | 2 | Cash discount amount in document currency |
| ZBFIX |  | DZBFIX |  | CHAR | 1 | 0 | Fixed Payment Terms |
| ZLSPR |  | DZLSPR | T008 | CHAR | 1 | 0 | Payment Block Key |
| SPLEV |  | SPLEV |  | CHAR | 1 | 0 | Level on Which a Payment Block has Taken Place |
| XREBZ |  | XREBZ |  | CHAR | 1 | 0 | Indicator: Item is an Invoice-Related Credit Memo |
| ZOLLT |  | DZOLLT |  | CHAR | 8 | 0 | Customs Tariff Number |
| ZOLLD |  | DZOLLD |  | DATS | 8 | 0 | Customs Date |
| LZBKZ |  | LZBKZ | T015L | CHAR | 3 | 0 | State Central Bank Indicator |
| LANDL |  | LANDL | T005 | CHAR | 3 | 0 | Supplying Country |
| DIEKZ |  | DIEKZ |  | CHAR | 1 | 0 | Service Indicator (Foreign Payment) |
| QSSKZ |  | QSSKZ |  | CHAR | 2 | 0 | Withholding Tax Code |
| QSSHB |  | QSSHB |  | CURR | 13 | 2 | Withholding Tax Base Amount |
| QBSHB |  | QBSHB |  | CURR | 13 | 2 | Withholding Tax Amount (in Document Currency) |
| QBSHH |  | QBSHH |  | CURR | 13 | 2 | Withholding Tax Amount (in Local Currency) |
| ESRNR |  | ESRNR |  | CHAR | 11 | 0 | ISR Subscriber Number |
| ESRRE |  | ESRRE |  | CHAR | 27 | 0 | ISR Reference Number |
| ESRPZ |  | ESRPZ |  | CHAR | 2 | 0 | ISR Check Digit |
| ZBDXT |  | DZBDXT |  | DEC | 3 | 0 | Selected cash discount days |
| ZBDXP |  | DZBDXP |  | DEC | 5 | 3 | Selected cash discount percentage rate |
| MSHBT |  | MSHBT |  | CURR | 13 | 2 | Maximum Cash Discount Amount in Local Currency |
| MSFBT |  | MSFBT |  | CURR | 13 | 2 | Maximum Cash Discount Amount in Foreign Currency |
| PROJN |  | PROJN |  | CHAR | 16 | 0 | Old: Project number : No longer used --> PS_POSNR |
| AUFNR |  | AUFNR | AUFK | CHAR | 12 | 0 | Order Number |
| ANLN1 |  | ANLN1 | ANLH | CHAR | 12 | 0 | Main Asset Number |
| ANLN2 |  | ANLN2 | ANLA | CHAR | 4 | 0 | Asset Subnumber |
| EBELN |  | EBELN | EKKO | CHAR | 10 | 0 | Purchasing Document Number |
| EBELP |  | EBELP | EKPO | NUMC | 5 | 0 | Item Number of Purchasing Document |
| XANET |  | XANET |  | CHAR | 1 | 0 | Indicator: Down payment in net procedure ? |
| XNETB |  | XNETB |  | CHAR | 1 | 0 | Indicator: Document posted net ? |
| XNACH |  | XNACH |  | CHAR | 1 | 0 | Indicator: Document Data Must be Reread |
| ZWELS |  | DZWELS |  | CHAR | 10 | 0 | List of the Payment Methods to be Considered |
| VBUND |  | RASSC | T880 | CHAR | 6 | 0 | Company ID of trading partner |
| STCEG |  | STCEG |  | CHAR | 20 | 0 | VAT Registration Number |
| EGBLD |  | EGBLD |  | CHAR | 3 | 0 | Country of Destination for Delivery of Goods |
| EGLLD |  | EGLLD |  | CHAR | 3 | 0 | Supplying Country for Delivery of Goods |
| QSZNR |  | QSZNR |  | CHAR | 10 | 0 | Certificate Number of the Withholding Tax Exemption |
| BDIF2 |  | BDIF2 |  | CURR | 13 | 2 | Valuation Difference for the Second Local Currency |
| DSKVH |  | DSKVH |  | CURR | 13 | 2 | Impending Lost Cash Discount in Local Currency |
| POKLA |  | POKLA |  | CHAR | 1 | 0 | Item Classification for Online Check Printing |
| FIPOS |  | FIPOS |  | CHAR | 14 | 0 | Commitment Item |
| PROJK |  | PS_PSP_PNR |  | NUMC | 8 | 0 | Work Breakdown Structure Element (WBS Element) |
| NPLNR |  | NPLNR |  | CHAR | 12 | 0 | Network Number for Account Assignment |
| AUFPL |  | CO_AUFPL |  | NUMC | 10 | 0 | Routing number of operations in the order |
| APLZL |  | CIM_COUNT |  | NUMC | 8 | 0 | Internal counter |
| XEGDR |  | XEGDR |  | CHAR | 1 | 0 | Indicator: Triangular deal within the EU ? |
| BDIF3 |  | BDIF3 |  | CURR | 13 | 2 | Valuation Difference for the Third Local Currency |
| DMBE2 |  | DMBE2 |  | CURR | 13 | 2 | Amount in Second Local Currency |
| DMBE3 |  | DMBE3 |  | CURR | 13 | 2 | Amount in Third Local Currency |
| MWST2 |  | MWST2 |  | CURR | 13 | 2 | Tax Amount in Second Local Currency |
| SKNT2 |  | SKNT2 |  | CURR | 13 | 2 | Cash Discount Amount in Second Local Currency |
| SKNT3 |  | SKNT3 |  | CURR | 13 | 2 | Cash Discount Amount in Third Local Currency |
| QBSH2 |  | QBSH2 |  | CURR | 13 | 2 | Withholding Tax Amount in Second Local Currency |
| QBSH3 |  | QBSH3 |  | CURR | 13 | 2 | Withholding Tax Amount in Third Local Currency |
| DMB21 |  | DMB2X |  | CURR | 13 | 2 | Amount in Second Local Currency for Tax Breakdown |
| DMB22 |  | DMB2X |  | CURR | 13 | 2 | Amount in Second Local Currency for Tax Breakdown |
| DMB23 |  | DMB2X |  | CURR | 13 | 2 | Amount in Second Local Currency for Tax Breakdown |
| DMB31 |  | DMB3X |  | CURR | 13 | 2 | Amount in Third Local Currency for Tax Breakdown |
| DMB32 |  | DMB3X |  | CURR | 13 | 2 | Amount in Third Local Currency for Tax Breakdown |
| DMB33 |  | DMB3X |  | CURR | 13 | 2 | Amount in Third Local Currency for Tax Breakdown |
| UZAWE |  | UZAWE | T042F | CHAR | 2 | 0 | Payment Method Supplement |
| MWST3 |  | MWST3 |  | CURR | 13 | 2 | Tax Amount in Third Local Currency |
| ZUONR |  | DZUONR |  | CHAR | 18 | 0 | Assignment Number |
| OSKTO |  | SKNTO |  | CURR | 13 | 2 | Cash discount amount in local currency |
| VERTN |  | RANL |  | CHAR | 13 | 0 | Contract Number |
| IMKEY |  | IMKEY |  | CHAR | 8 | 0 | Internal Key for Real Estate Object |
| REBZT |  | REBZT |  | CHAR | 1 | 0 | Follow-On Document Type |
| REBZG |  | REBZG |  | CHAR | 10 | 0 | Number of the Invoice the Transaction Belongs to |
| REBZJ |  | REBZJ |  | NUMC | 4 | 0 | Fiscal Year of the Relevant Invoice (for Credit Memo) |
| REBZZ |  | REBZZ |  | NUMC | 3 | 0 | Line Item in the Relevant Invoice |
| KOSTL |  | KOSTL |  | CHAR | 10 | 0 | Cost Center |
| XINVE |  | XINVE |  | CHAR | 1 | 0 | Indicator: Capital Goods Affected? |
| VBEL2 |  | VBELN_VA |  | CHAR | 10 | 0 | Sales Document |
| VPOS2 |  | NUM06 |  | NUMC | 6 | 0 | Numeric field: Length 6 |
| ZEKKN |  | DZEKKN |  | NUMC | 2 | 0 | Sequential Number of Account Assignment |
| POSN2 |  | POSNR_VA |  | NUMC | 6 | 0 | Sales Document Item |
| ETEN2 |  | ETENR |  | NUMC | 4 | 0 | Delivery Schedule Line Number |
| FISTL |  | FISTL |  | CHAR | 16 | 0 | Funds Center |
| GEBER |  | BP_GEBER |  | CHAR | 10 | 0 | Fund |
| DABRZ |  | DABRBEZ |  | DATS | 8 | 0 | Reference Date for Settlement |
| KKBER |  | KKBER | T014 | CHAR | 4 | 0 | Credit control area |
| EMPFB |  | EMPFB |  | CHAR | 10 | 0 | Payee/Payer |
| PRCTR |  | PRCTR |  | CHAR | 10 | 0 | Profit Center |
| XREF1 |  | XREF1 |  | CHAR | 12 | 0 | Business partner reference key |
| XREF2 |  | XREF2 |  | CHAR | 12 | 0 | Business partner reference key |
| XREF3 |  | XREF3 |  | CHAR | 20 | 0 | Reference key for line item |
| ZINKZ |  | DZINKZ |  | CHAR | 2 | 0 | Exempted from interest calculation |
| DTWS1 |  | DTAT16 |  | NUMC | 2 | 0 | Instruction key 1 |
| DTWS2 |  | DTAT17 |  | NUMC | 2 | 0 | Instruction key 2 |
| DTWS3 |  | DTAT18 |  | NUMC | 2 | 0 | Instruction key 3 |
| DTWS4 |  | DTAT19 |  | NUMC | 2 | 0 | Instruction key 4 |
| MANSP |  | MANSP |  | CHAR | 1 | 0 | Dunning block |
| KIDNO |  | KIDNO |  | CHAR | 30 | 0 | Payment Reference |
| XCPDD |  | XCPDD |  | CHAR | 1 | 0 | Indicator: Address and bank data set individually |
| VERTT |  | RANTYP |  | CHAR | 1 | 0 | Contract Type |
| VBEWA |  | SBEWART |  | CHAR | 4 | 0 | Flow Type |
| AGZEI |  | AGZEI |  | DEC | 5 | 0 | Clearing Item |
| PSWSL |  | PSWSL |  | CUKY | 5 | 0 | Update Currency for General Ledger Transaction Figures |
| PSWBT |  | PSWBT |  | CURR | 13 | 2 | Amount for Updating in General Ledger |
| PSSKT |  | PSSKT |  | CURR | 13 | 2 | Cash Discount Deduction for the Item |
| XPYAM |  | XPYAM |  | CHAR | 1 | 0 | Indicator: Payment Amount Predefined |
| GDIFF |  | GDIFF |  | CURR | 13 | 2 | Total Exchange Rate Difference |
| GDIF2 |  | GDIFF |  | CURR | 13 | 2 | Total Exchange Rate Difference |
| GDIF3 |  | GDIFF |  | CURR | 13 | 2 | Total Exchange Rate Difference |
| BUPLA |  | BUPLA |  | CHAR | 4 | 0 | Business Place |
| SECCO |  | SECCO |  | CHAR | 4 | 0 | Section Code |
| XSAEN |  | XSAEN |  | CHAR | 1 | 0 | Indicator: Unconfirmed master data change |
| KBLNR |  | KBLNR_FI |  | CHAR | 10 | 0 | Document Number for Earmarked Funds |
| KBLPOS |  | KBLPOS |  | NUMC | 3 | 0 | Earmarked Funds: Document Item |
| CESSION_KZ |  | CESSION_KZ | TCESSION | CHAR | 2 | 0 | Accounts Receivable Pledging Indicator |
| KEYNO |  | PRQ_KEYNO |  | CHAR | 10 | 0 | Key Number for Payment Request |
| PAMTF |  | PRQ_AMTFC |  | CURR | 13 | 2 | Payment Request Amount in Payment Currency |
| ORIGIN |  | FIBL_ORIGIN | TFIBLORIGIN | CHAR | 8 | 0 | Origin Indicator |
| PENLC1 |  | PENALTY1 |  | CURR | 13 | 2 | Penalty charge amount in first local currency |
| PENLC2 |  | PENALTY2 |  | CURR | 13 | 2 | Penalty charge amount in second local currency |
| PENLC3 |  | PENALTY3 |  | CURR | 13 | 2 | Penalty Charge Amount in Third Local Currency |
| PENFC |  | PENALTY |  | CURR | 13 | 2 | Penalty charge amount in document currency |
| PENDAYS |  | PDAYS |  | INT4 | 10 | 0 | Number of days for penalty charge calculation |
| PPRCT |  | PPRCTR |  | CHAR | 10 | 0 | Partner Profit Center |
| GRANT_NBR |  | GM_GRANT_NBR |  | CHAR | 20 | 0 | Grant |
| FKBER |  | FKBER |  | CHAR | 16 | 0 | Functional Area |
| SNAME1 |  | NAME1_GP |  | CHAR | 35 | 0 | Name 1 |
| SORT01 |  | ORT01_GP |  | CHAR | 35 | 0 | City |
| SLAND1 |  | LAND1_GP |  | CHAR | 3 | 0 | Country Key |
| SAMNR |  | SAMNR |  | NUMC | 8 | 0 | Invoice List Number |
| MABER |  | MABER |  | CHAR | 2 | 0 | Dunning Area |
| BUDGET_PD |  | FM_BUDGET_PERIOD |  | CHAR | 10 | 0 | FM: Budget Period |
| SNAME2 |  | NAME2_GP |  | CHAR | 35 | 0 | Name 2 |
| SNAME3 |  | NAME3_GP |  | CHAR | 35 | 0 | Name 3 |
| SNAME4 |  | NAME4_GP |  | CHAR | 35 | 0 | Name 4 |
| SSTRAS |  | STRAS_GP |  | CHAR | 35 | 0 | House number and street |
| SSTRS2 |  | STRAS_GP |  | CHAR | 35 | 0 | House number and street |
| SPSTLZ |  | PSTLZ_BAS |  | CHAR | 10 | 0 | Postal code |
| SID |  | SENDER_ID |  | CHAR | 35 | 0 | Original Payer of a Payment (ID) |
| EXTACCOUNT |  | TPM_EXT_ACCOUNT |  | CHAR | 10 | 0 | External Account |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| ANLN1 | REGUP | ANLN1 | ANLH | ANLN1 |
| ANLN1 | REGUP | MANDT | ANLH | MANDT |
| ANLN1 | REGUP | BUKRS | ANLH | BUKRS |
| ANLN2 | REGUP | MANDT | ANLA | MANDT |
| ANLN2 | REGUP | BUKRS | ANLA | BUKRS |
| ANLN2 | REGUP | ANLN1 | ANLA | ANLN1 |
| ANLN2 | REGUP | ANLN2 | ANLA | ANLN2 |
| AUFNR | REGUP | MANDT | AUFK | MANDT |
| AUFNR | REGUP | AUFNR | AUFK | AUFNR |
| BLART | REGUP | MANDT | T003 | MANDT |
| BLART | REGUP | BLART | T003 | BLART |
| BSCHL | REGUP | MANDT | TBSL | MANDT |
| BSCHL | REGUP | BSCHL | TBSL | BSCHL |
| BUKRS | REGUP | MANDT | T001 | MANDT |
| BUKRS | REGUP | BUKRS | T001 | BUKRS |
| CESSION_KZ | REGUP | CESSION_KZ | TCESSION | CESSION_KZ |
| CESSION_KZ | REGUP | MANDT | TCESSION | CLIENT |
| CESSION_KZ | REGUP | BUKRS | TCESSION | COMPANY |
| EBELN | REGUP | MANDT | EKKO | MANDT |
| EBELN | REGUP | EBELN | EKKO | EBELN |
| EBELP | REGUP | MANDT | EKPO | MANDT |
| EBELP | REGUP | EBELN | EKPO | EBELN |
| EBELP | REGUP | EBELP | EKPO | EBELP |
| GSBER | REGUP | GSBER | TGSB | GSBER |
| GSBER | REGUP | MANDT | TGSB | MANDT |
| HBKID | REGUP | MANDT | T012 | MANDT |
| HBKID | REGUP | ZBUKR | T012 | BUKRS |
| HBKID | REGUP | HBKID | T012 | HBKID |
| HKONT | REGUP | MANDT | SKB1 | MANDT |
| HKONT | REGUP | BUKRS | SKB1 | BUKRS |
| HKONT | REGUP | HKONT | SKB1 | SAKNR |
| KKBER | REGUP | MANDT | T014 | MANDT |
| KKBER | REGUP | KKBER | T014 | KKBER |
| KUNNR | REGUP | MANDT | KNA1 | MANDT |
| KUNNR | REGUP | KUNNR | KNA1 | KUNNR |
| LANDL | REGUP | LANDL | T005 | LAND1 |
| LANDL | REGUP | MANDT | T005 | MANDT |
| LIFNR | REGUP | MANDT | LFA1 | MANDT |
| LIFNR | REGUP | LIFNR | LFA1 | LIFNR |
| LZBKZ | REGUP | MANDT | T015L | MANDT |
| LZBKZ | REGUP | LZBKZ | T015L | LZBKZ |
| MANDT | REGUP | MANDT | T000 | MANDT |
| ORIGIN | REGUP | ORIGIN | TFIBLORIGIN | ORIGIN |
| SAKNR | REGUP | BUKRS | SKB1 | BUKRS |
| SAKNR | REGUP | SAKNR | SKB1 | SAKNR |
| SAKNR | REGUP | MANDT | SKB1 | MANDT |
| UMSKZ | REGUP | KOART | T074U | KOART |
| UMSKZ | REGUP | UMSKZ | T074U | UMSKZ |
| UMSKZ | REGUP | MANDT | T074U | MANDT |
| UZAWE | REGUP | UZAWE | T042F | UZAWE |
| UZAWE | REGUP | MANDT | T042F | MANDT |
| VBUND | REGUP | VBUND | T880 | RCOMP |
| VBUND | REGUP | MANDT | T880 | MANDT |
| WAERS | REGUP | MANDT | TCURC | MANDT |
| WAERS | REGUP | WAERS | TCURC | WAERS |
| ZBUKR | REGUP | MANDT | T001 | MANDT |
| ZBUKR | REGUP | ZBUKR | T001 | BUKRS |
| ZLSCH | REGUP | MANDT | T042Z | MANDT |
| ZLSCH | T001 | LAND1 | T042Z | LAND1 |
| ZLSCH | REGUP | ZLSCH | T042Z | ZLSCH |
| ZLSPR | REGUP | MANDT | T008 | MANDT |
| ZLSPR | REGUP | ZLSPR | T008 | ZAHLS |
| ZUMSK | REGUP | MANDT | T074U | MANDT |
| ZUMSK | REGUP | KOART | T074U | KOART |
| ZUMSK | REGUP | ZUMSK | T074U | UMSKZ |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/regup.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
