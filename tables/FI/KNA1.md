---
table_name: KNA1
module: FI
short_description: "General Data in Customer Master"
source_url: https://leanx.eu/en/sap/table/kna1.html
scraped_date: 2026-07-27
field_count: 195
key_field_count: 2
fk_relationship_count: 146
---

# KNA1 — General Data in Customer Master

## Overview
KNA1 (General Data in Customer Master) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link KNA1 to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| KUNNR | Y | KUNNR |  | CHAR | 10 | 0 | Customer Number |
| LAND1 |  | LAND1_GP | T005 | CHAR | 3 | 0 | Country Key |
| NAME1 |  | NAME1_GP |  | CHAR | 35 | 0 | Name 1 |
| NAME2 |  | NAME2_GP |  | CHAR | 35 | 0 | Name 2 |
| ORT01 |  | ORT01_GP |  | CHAR | 35 | 0 | City |
| PSTLZ |  | PSTLZ |  | CHAR | 10 | 0 | Postal Code |
| REGIO |  | REGIO | T005S | CHAR | 3 | 0 | Region (State, Province, County) |
| SORTL |  | SORTL |  | CHAR | 10 | 0 | Sort field |
| STRAS |  | STRAS_GP |  | CHAR | 35 | 0 | House number and street |
| TELF1 |  | TELF1 |  | CHAR | 16 | 0 | First telephone number |
| TELFX |  | TELFX |  | CHAR | 31 | 0 | Fax Number |
| XCPDK |  | XCPDK |  | CHAR | 1 | 0 | Indicator: Is the account a one-time account? |
| ADRNR |  | ADRNR |  | CHAR | 10 | 0 | Address |
| MCOD1 |  | MCDD1 |  | CHAR | 25 | 0 | Search term for matchcode search |
| MCOD2 |  | MCDD2 |  | CHAR | 25 | 0 | Search Term for Matchcode Search |
| MCOD3 |  | MCDD3 |  | CHAR | 25 | 0 | Search term for matchcode search |
| ANRED |  | ANRED |  | CHAR | 15 | 0 | Title |
| AUFSD |  | AUFSD_X | TVAST | CHAR | 2 | 0 | Central order block for customer |
| BAHNE |  | BAHNE |  | CHAR | 25 | 0 | Express train station |
| BAHNS |  | BAHNS |  | CHAR | 25 | 0 | Train station |
| BBBNR |  | BBBNR |  | NUMC | 7 | 0 | International location number (part 1) |
| BBSNR |  | BBSNR |  | NUMC | 5 | 0 | International location number (Part 2) |
| BEGRU |  | BRGRU |  | CHAR | 4 | 0 | Authorization Group |
| BRSCH |  | BRSCH | T016 | CHAR | 4 | 0 | Industry key |
| BUBKZ |  | BUBKZ |  | NUMC | 1 | 0 | Check digit for the international location number |
| DATLT |  | DATLT |  | CHAR | 14 | 0 | Data communication line no. |
| ERDAT |  | ERDAT_RF |  | DATS | 8 | 0 | Date on which the Record Was Created |
| ERNAM |  | ERNAM_RF |  | CHAR | 12 | 0 | Name of Person who Created the Object |
| EXABL |  | EXABL |  | CHAR | 1 | 0 | Indicator: Unloading points exist |
| FAKSD |  | FAKSD_X | TVFS | CHAR | 2 | 0 | Central billing block for customer |
| FISKN |  | FISKN_D | KNA1 | CHAR | 10 | 0 | Account number of the master record with the fiscal address |
| KNAZK |  | KNAZK | TFACD | CHAR | 2 | 0 | Working Time Calendar |
| KNRZA |  | KNRZA | KNA1 | CHAR | 10 | 0 | Account number of an alternative payer |
| KONZS |  | KONZS |  | CHAR | 10 | 0 | Group key |
| KTOKD |  | KTOKD | T077D | CHAR | 4 | 0 | Customer Account Group |
| KUKLA |  | KUKLA | TKUKL | CHAR | 2 | 0 | Customer classification |
| LIFNR |  | LIFNR | LFA1 | CHAR | 10 | 0 | Account Number of Vendor or Creditor |
| LIFSD |  | LIFSD_X | TVLS | CHAR | 2 | 0 | Central delivery block for the customer |
| LOCCO |  | LOCCO |  | CHAR | 10 | 0 | City Coordinates |
| LOEVM |  | LOEVM_X |  | CHAR | 1 | 0 | Central Deletion Flag for Master Record |
| NAME3 |  | NAME3_GP |  | CHAR | 35 | 0 | Name 3 |
| NAME4 |  | NAME4_GP |  | CHAR | 35 | 0 | Name 4 |
| NIELS |  | NIELS | TNLS | CHAR | 2 | 0 | Nielsen ID |
| ORT02 |  | ORT02_GP |  | CHAR | 35 | 0 | District |
| PFACH |  | PFACH |  | CHAR | 10 | 0 | PO Box |
| PSTL2 |  | PSTL2 |  | CHAR | 10 | 0 | P.O. Box Postal Code |
| COUNC |  | COUNC | T005E | CHAR | 3 | 0 | County Code |
| CITYC |  | CITYC | T005G | CHAR | 4 | 0 | City Code |
| RPMKR |  | RPMKR |  | CHAR | 5 | 0 | Regional Market |
| SPERR |  | SPERB_X |  | CHAR | 1 | 0 | Central posting block |
| SPRAS |  | SPRAS | T002 | LANG | 1 | 0 | Language Key |
| STCD1 |  | STCD1 |  | CHAR | 16 | 0 | Tax Number 1 |
| STCD2 |  | STCD2 |  | CHAR | 11 | 0 | Tax Number 2 |
| STKZA |  | STKZA |  | CHAR | 1 | 0 | Indicator: Business Partner Subject to Equalization Tax? |
| STKZU |  | STKZU |  | CHAR | 1 | 0 | Liable for VAT |
| TELBX |  | TELBX |  | CHAR | 15 | 0 | Telebox number |
| TELF2 |  | TELF2 |  | CHAR | 16 | 0 | Second telephone number |
| TELTX |  | TELTX |  | CHAR | 30 | 0 | Teletex number |
| TELX1 |  | TELX1 |  | CHAR | 30 | 0 | Telex number |
| LZONE |  | LZONE | TZONE | CHAR | 10 | 0 | Transportation zone to or from which the goods are delivered |
| XZEMP |  | XREGU |  | CHAR | 1 | 0 | Indicator: Is an alternative payer allowed in document? |
| VBUND |  | RASSC | T880 | CHAR | 6 | 0 | Company ID of trading partner |
| STCEG |  | STCEG |  | CHAR | 20 | 0 | VAT Registration Number |
| DEAR1 |  | DEAR1 |  | CHAR | 1 | 0 | Indicator: Competitor |
| DEAR2 |  | DEAR2 |  | CHAR | 1 | 0 | Indicator: Sales partner |
| DEAR3 |  | DEAR3 |  | CHAR | 1 | 0 | Indicator: Sales prospect |
| DEAR4 |  | DEAR4 |  | CHAR | 1 | 0 | Indicator for customer type 4 |
| DEAR5 |  | DEAR5 |  | CHAR | 1 | 0 | ID for default sold-to party |
| GFORM |  | GFORM | TVGF | CHAR | 2 | 0 | Legal status |
| BRAN1 |  | BRAN1_D | TBRC | CHAR | 10 | 0 | Industry Code 1 |
| BRAN2 |  | BRAN2 | TBRC | CHAR | 10 | 0 | Industry code 2 |
| BRAN3 |  | BRAN3 | TBRC | CHAR | 10 | 0 | Industry code 3 |
| BRAN4 |  | BRAN4 | TBRC | CHAR | 10 | 0 | Industry code 4 |
| BRAN5 |  | BRAN5 | TBRC | CHAR | 10 | 0 | Industry code 5 |
| EKONT |  | EKONT | VBUK | CHAR | 10 | 0 | Initial contact |
| UMSAT |  | UMSAT |  | CURR | 8 | 2 | Annual sales |
| UMJAH |  | UMJAH |  | NUMC | 4 | 0 | Year For Which Sales are Given |
| UWAER |  | UWAER | TCURC | CUKY | 5 | 0 | Currency of sales figure |
| JMZAH |  | JMZAH |  | NUMC | 6 | 0 | Yearly number of employees |
| JMJAH |  | JMJAH |  | NUMC | 4 | 0 | Year for which the number of employees is given |
| KATR1 |  | KATR1 | TVK1 | CHAR | 2 | 0 | Attribute 1 |
| KATR2 |  | KATR2 | TVK2 | CHAR | 2 | 0 | Attribute 2 |
| KATR3 |  | KATR3 | TVK3 | CHAR | 2 | 0 | Attribute 3 |
| KATR4 |  | KATR4 | TVK4 | CHAR | 2 | 0 | Attribute 4 |
| KATR5 |  | KATR5 | TVK5 | CHAR | 2 | 0 | Attribute 5 |
| KATR6 |  | KATR6 | TVK6 | CHAR | 3 | 0 | Attribute 6 |
| KATR7 |  | KATR7 | TVK7 | CHAR | 3 | 0 | Attribute 7 |
| KATR8 |  | KATR8 | TVK8 | CHAR | 3 | 0 | Attribute 8 |
| KATR9 |  | KATR9 | TVK9 | CHAR | 3 | 0 | Attribute 9 |
| KATR10 |  | KATR10 | TVK0 | CHAR | 3 | 0 | Attribute 10 |
| STKZN |  | STKZN |  | CHAR | 1 | 0 | Natural Person |
| UMSA1 |  | UMSA1 |  | CURR | 15 | 2 | Annual sales |
| TXJCD |  | TXJCD | TTXJ | CHAR | 15 | 0 | Tax Jurisdiction |
| PERIV |  | PERIV | T009 | CHAR | 2 | 0 | Fiscal Year Variant |
| ABRVW |  | ABRVW | TVLV | CHAR | 3 | 0 | Usage Indicator |
| INSPBYDEBI |  | QINSPBYDEB |  | CHAR | 1 | 0 | Inspection Carried Out By Customer (No Inspection Lot) |
| INSPATDEBI |  | QINSPATDEB |  | CHAR | 1 | 0 | Inspection for a Delivery Note After Outbound Delivery |
| KTOCD |  | KTOCD | T077D | CHAR | 4 | 0 | Reference Account Group for One-Time Account (Customer) |
| PFORT |  | PFORT_GP |  | CHAR | 35 | 0 | PO Box city |
| WERKS |  | WERKS_D | T001W | CHAR | 4 | 0 | Plant |
| DTAMS |  | DTAMS |  | CHAR | 1 | 0 | Indicator for Data Medium Exchange |
| DTAWS |  | DTAWS |  | CHAR | 2 | 0 | Instruction key for data medium exchange |
| DUEFL |  | DUEFL_BKPF |  | CHAR | 1 | 0 | Status of Data Transfer into Subsequent Release |
| HZUOR |  | HZUOR |  | NUMC | 2 | 0 | Assignment to Hierarchy |
| SPERZ |  | SPERZ |  | CHAR | 1 | 0 | Payment Block |
| ETIKG |  | ETIKG | TWEK | CHAR | 10 | 0 | IS-R Labeling: customer/plant group |
| CIVVE |  | CIVVE |  | CHAR | 1 | 0 | ID for mainly non-military use |
| MILVE |  | MILVE |  | CHAR | 1 | 0 | ID for mainly military use |
| KDKG1 |  | KDKG1 | TVKGG | CHAR | 2 | 0 | Customer condition group 1 |
| KDKG2 |  | KDKG2 | TVKGG | CHAR | 2 | 0 | Customer condition group 2 |
| KDKG3 |  | KDKG3 | TVKGG | CHAR | 2 | 0 | Customer condition group 3 |
| KDKG4 |  | KDKG4 | TVKGG | CHAR | 2 | 0 | Customer condition group 4 |
| KDKG5 |  | KDKG5 | TVKGG | CHAR | 2 | 0 | Customer condition group 5 |
| XKNZA |  | XKNZA |  | CHAR | 1 | 0 | Indicator: Alternative payer using account number |
| FITYP |  | J_1AFITP_D | J_1AFITP | CHAR | 2 | 0 | Tax type |
| STCDT |  | J_1ATOID | J_1ATODC | CHAR | 2 | 0 | Tax Number Type |
| STCD3 |  | STCD3 |  | CHAR | 18 | 0 | Tax Number 3 |
| STCD4 |  | STCD4 |  | CHAR | 18 | 0 | Tax Number 4 |
| STCD5 |  | STCD5 |  | CHAR | 60 | 0 | Tax Number 5 |
| XICMS |  | J_1BTCICMS |  | CHAR | 1 | 0 | Customer is ICMS-exempt |
| XXIPI |  | J_1BTCIPI |  | CHAR | 1 | 0 | Customer is IPI-exempt |
| XSUBT |  | J_1BTCST | J_1BTXSTG | CHAR | 3 | 0 |  |
| CFOPC |  | J_1BINDUS1 |  | CHAR | 2 | 0 | Customer's CFOP category |
| TXLW1 |  | J_1BTAXLW1 | J_1BATL1 | CHAR | 3 | 0 | Tax law: ICMS |
| TXLW2 |  | J_1BTAXLW2 | J_1BATL2 | CHAR | 3 | 0 | Tax law: IPI |
| CCC01 |  | CCC01 |  | CHAR | 1 | 0 | Indicator for biochemical warfare for legal control |
| CCC02 |  | CCC02 |  | CHAR | 1 | 0 | Indicator for nuclear nonproliferation for legal control |
| CCC03 |  | CCC03 |  | CHAR | 1 | 0 | Indicator for national security for legal control |
| CCC04 |  | CCC04 |  | CHAR | 1 | 0 | Indicator for missile technology for legal control |
| CASSD |  | CASSD_X |  | CHAR | 2 | 0 | Central sales block for customer |
| KNURL |  | URL |  | CHAR | 132 | 0 | Uniform Resource Locator |
| J_1KFREPRE |  | REPRES |  | CHAR | 10 | 0 | Name of Representative |
| J_1KFTBUS |  | GESTYP | BUSTYPE | CHAR | 30 | 0 | Type of Business |
| J_1KFTIND |  | INDTYP | INDUSTYPE | CHAR | 30 | 0 | Type of Industry |
| CONFS |  | CONFS_X |  | CHAR | 1 | 0 | Status of Change Authorization (Central) |
| UPDAT |  | UPDAT_RF |  | DATS | 8 | 0 | Date on Which the Changes Were Confirmed |
| UPTIM |  | UPTIM_RF |  | TIMS | 6 | 0 | Time of Last Change Confirmation |
| NODEL |  | NODEL_X |  | CHAR | 1 | 0 | Central deletion block for master record |
| DEAR6 |  | DEAR6 |  | CHAR | 1 | 0 | Indicator: Consumer |
| SUFRAMA |  | J_1BSUFRAMA |  | CHAR | 9 | 0 | Suframa Code |
| RG |  | J_1BRG |  | CHAR | 11 | 0 | RG Number |
| EXP |  | J_1BEXP |  | CHAR | 3 | 0 | Issued by |
| UF |  | J_1BUF |  | CHAR | 2 | 0 | State |
| RGDATE |  | J_1BRGDATE |  | DATS | 8 | 0 | RG Issue Date |
| RIC |  | J_1BRIC |  | NUMC | 11 | 0 | RIC Number |
| RNE |  | J_1BRNE |  | CHAR | 10 | 0 | Foreign National Registration |
| RNEDATE |  | J_1BRNEDATE |  | DATS | 8 | 0 | RNE Issue Date |
| CNAE |  | J_1BCNAE | J_1BTCNAE | CHAR | 7 | 0 | CNAE |
| LEGALNAT |  | J_1BLEGALNAT | J_1BTLEGALNAT | NUMC | 4 | 0 | Legal Nature |
| CRTN |  | J_1BCRTN |  | CHAR | 1 | 0 | CRT Number |
| ICMSTAXPAY |  | J_1BICMSTAXPAY | J_1BTICMSTAXPAY | CHAR | 2 | 0 | ICMS Taxpayer |
| INDTYP |  | J_1BINDTYP | J_1BTINDTYP | CHAR | 2 | 0 | Industry Main Type |
| TDT |  | J_1BTDT | J_1BTTDT | CHAR | 2 | 0 | Tax Declaration Type |
| COMSIZE |  | J_1BCOMSIZE | J_1BTCOMSIZE | CHAR | 2 | 0 | Company Size |
| DECREGPC |  | J_1BDECREGPC | J_1BTDECREGPC | CHAR | 2 | 0 | Declaration Regimen for PIS/COFINS |
| /VSO/R_PALHGT |  | /VSO/R_PAL_BIN_HGT |  | QUAN | 13 | 3 | Maximum Stacking Height of the Packaging Material (VSO) |
| /VSO/R_PAL_UL |  | /VSO/R_PAL_UNIT_L | T006 | UNIT | 3 | 0 | Unit of Length for Packaging Material (VSO) |
| /VSO/R_PK_MAT |  | /VSO/M_PACK_BY_MAT |  | CHAR | 1 | 0 | Customer-Related Packing for Each Packaging Material (VSO) |
| /VSO/R_MATPAL |  | /VSO/M_MATNR_PAL | MARA | CHAR | 18 | 0 | Packaging Material of the Customer in VSO |
| /VSO/R_I_NO_LYR |  | /VSO/M_IPAL_NO_LYR |  | NUMC | 2 | 0 | Number Layers Under an Inter-Pallet (VSO) |
| /VSO/R_ONE_MAT |  | /VSO/M_ONE_MAT |  | CHAR | 1 | 0 | Packing Material-Specific for Each Packaging Material |
| /VSO/R_ONE_SORT |  | /VSO/M_ONE_SORT |  | CHAR | 1 | 0 | Pack Only One Package Type for Each PKM (VSO) |
| /VSO/R_ULD_SIDE |  | /VSO/M_UNLOAD_SIDE_PREF |  | NUMC | 1 | 0 | Side Preference of Loading/Unloading (VSO) |
| /VSO/R_LOAD_PREF |  | /VSO/M_LOAD_PREF |  | NUMC | 1 | 0 | Front/Back Preference of Loading/Unloading (VSO) |
| /VSO/R_DPOINT |  | /VSO/R_DELIVERYPOINT | /VSO/R_DPOINT | CHAR | 10 | 0 | Collective Unloading Point for VSO |
| /XLSO/CUSTOMER |  | /XLSO/E_CUSTOMER |  | CHAR | 1 | 0 | Data element to differentiate customer |
| /XLSO/SYSID |  | SYSYSID |  | CHAR | 8 | 0 | Name of SAP System |
| /XLSO/CLIENT |  | MANDT |  | CLNT | 3 | 0 | Client |
| /XLSO/PARTNER |  | BU_PARTNER |  | CHAR | 10 | 0 | Business Partner Number |
| /XLSO/PREF_PAY |  | CHAR2 |  | CHAR | 2 | 0 | Version Number Component |
| ALC |  | FMFG_ALC | FMFGT_ALC | CHAR | 8 | 0 | Agency Location Code |
| PMT_OFFICE |  | FMFG_PMT_OFF | FMFGT_PO | CHAR | 5 | 0 | Payment Office |
| FEE_SCHEDULE |  | FM_FEE_SCHED |  | CHAR | 4 | 0 | Fee schedule |
| DUNS |  | FMCCRDUNS |  | CHAR | 9 | 0 | DUNS Number |
| DUNS4 |  | FMCCRDUNS4 |  | CHAR | 4 | 0 | DUNS+4 |
| PSOFG |  | PSOFG | PSO19 | CHAR | 10 | 0 | Processor group |
| PSOIS |  | PSOIS |  | CHAR | 20 | 0 | Subledger acct preprocessing procedure |
| PSON1 |  | NAME1_GP |  | CHAR | 35 | 0 | Name 1 |
| PSON2 |  | NAME2_GP |  | CHAR | 35 | 0 | Name 2 |
| PSON3 |  | NAME3_GP |  | CHAR | 35 | 0 | Name 3 |
| PSOVN |  | PSOVN |  | CHAR | 35 | 0 | First Name |
| PSOTL |  | PSOTL |  | CHAR | 20 | 0 | Title |
| PSOHS |  | PSOHS |  | CHAR | 6 | 0 | House number: is no longer used from Release 4.6B |
| PSOST |  | PSOST |  | CHAR | 28 | 0 | Street: No longer used from Release 4.6B |
| PSOO1 |  | PSOO1 |  | CHAR | 50 | 0 | Description |
| PSOO2 |  | PSOO1 |  | CHAR | 50 | 0 | Description |
| PSOO3 |  | PSOO1 |  | CHAR | 50 | 0 | Description |
| PSOO4 |  | PSOO1 |  | CHAR | 50 | 0 | Description |
| PSOO5 |  | PSOO1 |  | CHAR | 50 | 0 | Description |
| OIDRC |  | OIC_DRC | OICDC | CHAR | 5 | 0 | Differential Reference Code (DRC) |
| OID_POREQD |  | OID_POREQD |  | CHAR | 1 | 0 | Purchase order required: X = Yes, Blank = No |
| OIPBL |  | OIF_PBLNR | OIFSPBL | CHAR | 10 | 0 | Business location identifier (IS-Oil MRN) |
| RES_CNTRY |  |  |  | CHAR | 3 | 0 |  |
| CCODE |  |  |  | CHAR | 4 | 0 |  |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| /VSO/R_DPOINT | SYST | MANDT | /VSO/R_DPOINT | MANDT |
| /VSO/R_DPOINT | KNA1 | /VSO/R_DPOINT | /VSO/R_DPOINT | /VSO/R_DPOINT |
| /VSO/R_MATPAL | SYST | MANDT | MARA | MANDT |
| /VSO/R_MATPAL | KNA1 | /VSO/R_MATPAL | MARA | MATNR |
| /VSO/R_PAL_UL | SYST | MANDT | T006 | MANDT |
| /VSO/R_PAL_UL | KNA1 | /VSO/R_PAL_UL | T006 | MSEHI |
| ABRVW | KNA1 | MANDT | TVLV | MANDT |
| ABRVW | KNA1 | ABRVW | TVLV | ABRVW |
| ALC | KNA1 | MANDT | FMFGT_ALC | MANDT |
| ALC | KNA1 | ALC | FMFGT_ALC | ALC |
| AUFSD | KNA1 | MANDT | TVAST | MANDT |
| AUFSD | SYST | LANGU | TVAST | SPRAS |
| AUFSD | KNA1 | AUFSD | TVAST | AUFSP |
| BRAN1 | KNA1 | MANDT | TBRC | MANDT |
| BRAN1 | KNA1 | BRAN1 | TBRC | BRACO |
| BRAN2 | KNA1 | MANDT | TBRC | MANDT |
| BRAN2 | KNA1 | BRAN2 | TBRC | BRACO |
| BRAN3 | KNA1 | MANDT | TBRC | MANDT |
| BRAN3 | KNA1 | BRAN3 | TBRC | BRACO |
| BRAN4 | KNA1 | MANDT | TBRC | MANDT |
| BRAN4 | KNA1 | BRAN4 | TBRC | BRACO |
| BRAN5 | KNA1 | MANDT | TBRC | MANDT |
| BRAN5 | KNA1 | BRAN5 | TBRC | BRACO |
| BRSCH | KNA1 | MANDT | T016 | MANDT |
| BRSCH | KNA1 | BRSCH | T016 | BRSCH |
| CITYC | KNA1 | MANDT | T005G | MANDT |
| CITYC | KNA1 | LAND1 | T005G | LAND1 |
| CITYC | KNA1 | REGIO | T005G | REGIO |
| CITYC | KNA1 | CITYC | T005G | CITYC |
| CNAE | SYST | MANDT | J_1BTCNAE | MANDT |
| CNAE | KNA1 | CNAE | J_1BTCNAE | J_1BCNAE |
| COMSIZE | KNA1 | COMSIZE | J_1BTCOMSIZE | J_1BCOMSIZE |
| COMSIZE | SYST | MANDT | J_1BTCOMSIZE | MANDT |
| COUNC | KNA1 | MANDT | T005E | MANDT |
| COUNC | KNA1 | LAND1 | T005E | LAND1 |
| COUNC | KNA1 | REGIO | T005E | REGIO |
| COUNC | KNA1 | COUNC | T005E | COUNC |
| DECREGPC | SYST | MANDT | J_1BTDECREGPC | MANDT |
| DECREGPC | KNA1 | DECREGPC | J_1BTDECREGPC | J_1BDECREGPC |
| EKONT | KNA1 | MANDT | VBUK | MANDT |
| EKONT | KNA1 | EKONT | VBUK | VBELN |
| ETIKG | KNA1 | MANDT | TWEK | MANDT |
| ETIKG | KNA1 | ETIKG | TWEK | KUNGR |
| FAKSD | KNA1 | FAKSD | TVFS | FAKSP |
| FAKSD | KNA1 | MANDT | TVFS | MANDT |
| FISKN | KNA1 | MANDT | KNA1 | MANDT |
| FISKN | KNA1 | FISKN | KNA1 | KUNNR |
| FITYP | 'D' |  | J_1AFITP | KOART |
| FITYP | KNA1 | FITYP | J_1AFITP | J_1AFITP |
| FITYP | KNA1 | MANDT | J_1AFITP | MANDT |
| GFORM | KNA1 | MANDT | TVGF | MANDT |
| GFORM | KNA1 | GFORM | TVGF | GFORM |
| ICMSTAXPAY | SYST | MANDT | J_1BTICMSTAXPAY | MANDT |
| ICMSTAXPAY | KNA1 | ICMSTAXPAY | J_1BTICMSTAXPAY | J_1BICMSTAXPAY |
| INDTYP | SYST | MANDT | J_1BTINDTYP | MANDT |
| INDTYP | KNA1 | INDTYP | J_1BTINDTYP | J_1BINDTYP |
| J_1KFTBUS | KNA1 | MANDT | BUSTYPE | MANDT |
| J_1KFTBUS | KNA1 | J_1KFTBUS | BUSTYPE | GESTYP |
| J_1KFTIND | KNA1 | MANDT | INDUSTYPE | MANDT |
| J_1KFTIND | KNA1 | J_1KFTIND | INDUSTYPE | INDTYPE |
| KATR1 | KNA1 | MANDT | TVK1 | MANDT |
| KATR1 | KNA1 | KATR1 | TVK1 | KATR1 |
| KATR10 | KNA1 | MANDT | TVK0 | MANDT |
| KATR10 | KNA1 | KATR10 | TVK0 | KATR10 |
| KATR2 | KNA1 | MANDT | TVK2 | MANDT |
| KATR2 | KNA1 | KATR2 | TVK2 | KATR2 |
| KATR3 | KNA1 | KATR3 | TVK3 | KATR3 |
| KATR3 | KNA1 | MANDT | TVK3 | MANDT |
| KATR4 | KNA1 | MANDT | TVK4 | MANDT |
| KATR4 | KNA1 | KATR4 | TVK4 | KATR4 |
| KATR5 | KNA1 | MANDT | TVK5 | MANDT |
| KATR5 | KNA1 | KATR5 | TVK5 | KATR5 |
| KATR6 | KNA1 | KATR6 | TVK6 | KATR6 |
| KATR6 | KNA1 | MANDT | TVK6 | MANDT |
| KATR7 | KNA1 | MANDT | TVK7 | MANDT |
| KATR7 | KNA1 | KATR7 | TVK7 | KATR7 |
| KATR8 | KNA1 | MANDT | TVK8 | MANDT |
| KATR8 | KNA1 | KATR8 | TVK8 | KATR8 |
| KATR9 | KNA1 | MANDT | TVK9 | MANDT |
| KATR9 | KNA1 | KATR9 | TVK9 | KATR9 |
| KDKG1 | KNA1 | MANDT | TVKGG | MANDT |
| KDKG1 | KNA1 | KDKG1 | TVKGG | KDKGR |
| KDKG2 | KNA1 | KDKG2 | TVKGG | KDKGR |
| KDKG2 | KNA1 | MANDT | TVKGG | MANDT |
| KDKG3 | KNA1 | MANDT | TVKGG | MANDT |
| KDKG3 | KNA1 | KDKG3 | TVKGG | KDKGR |
| KDKG4 | KNA1 | MANDT | TVKGG | MANDT |
| KDKG4 | KNA1 | KDKG4 | TVKGG | KDKGR |
| KDKG5 | KNA1 | KDKG5 | TVKGG | KDKGR |
| KDKG5 | KNA1 | MANDT | TVKGG | MANDT |
| KNAZK | KNA1 | KNAZK | TFACD | IDENT |
| KNRZA | KNA1 | KNRZA | KNA1 | KUNNR |
| KNRZA | KNA1 | MANDT | KNA1 | MANDT |
| KTOCD | KNA1 | MANDT | T077D | MANDT |
| KTOCD | KNA1 | KTOCD | T077D | KTOKD |
| KTOKD | KNA1 | KTOKD | T077D | KTOKD |
| KTOKD | KNA1 | MANDT | T077D | MANDT |
| KUKLA | KNA1 | MANDT | TKUKL | MANDT |
| KUKLA | KNA1 | KUKLA | TKUKL | KUKLA |
| LAND1 | KNA1 | LAND1 | T005 | LAND1 |
| LAND1 | KNA1 | MANDT | T005 | MANDT |
| LEGALNAT | SYST | MANDT | J_1BTLEGALNAT | MANDT |
| LEGALNAT | KNA1 | LEGALNAT | J_1BTLEGALNAT | J_1BLEGALNAT |
| LIFNR | KNA1 | MANDT | LFA1 | MANDT |
| LIFNR | KNA1 | LIFNR | LFA1 | LIFNR |
| LIFSD | KNA1 | MANDT | TVLS | MANDT |
| LIFSD | KNA1 | LIFSD | TVLS | LIFSP |
| LZONE | KNA1 | MANDT | TZONE | MANDT |
| LZONE | KNA1 | LAND1 | TZONE | LAND1 |
| LZONE | KNA1 | LZONE | TZONE | ZONE1 |
| MANDT | KNA1 | MANDT | T000 | MANDT |
| NIELS | KNA1 | MANDT | TNLS | MANDT |
| NIELS | KNA1 | NIELS | TNLS | NIELS |
| OIDRC | KNA1 | MANDT | OICDC | MANDT |
| OIDRC | KNA1 | OIDRC | OICDC | OIDRC |
| OIPBL | KNA1 | MANDT | OIFSPBL | MANDT |
| OIPBL | KNA1 | OIPBL | OIFSPBL | PBLNR |
| PERIV | KNA1 | MANDT | T009 | MANDT |
| PERIV | KNA1 | PERIV | T009 | PERIV |
| PMT_OFFICE | KNA1 | MANDT | FMFGT_PO | MANDT |
| PMT_OFFICE | KNA1 | PMT_OFFICE | FMFGT_PO | PMT_OFFICE |
| PSOFG | KNA1 | PSOFG | PSO19 | PSOFG |
| PSOFG | KNA1 | MANDT | PSO19 | MANDT |
| REGIO | KNA1 | LAND1 | T005S | LAND1 |
| REGIO | KNA1 | REGIO | T005S | BLAND |
| REGIO | KNA1 | MANDT | T005S | MANDT |
| SPRAS | KNA1 | SPRAS | T002 | SPRAS |
| STCDT | KNA1 | MANDT | J_1ATODC | MANDT |
| STCDT | KNA1 | STCDT | J_1ATODC | J_1ATODC |
| TDT | KNA1 | TDT | J_1BTTDT | J_1BTDT |
| TDT | SYST | MANDT | J_1BTTDT | MANDT |
| TXJCD | T005 | KALSM | TTXJ | KALSM |
| TXJCD | KNA1 | TXJCD | TTXJ | TXJCD |
| TXJCD | KNA1 | MANDT | TTXJ | MANDT |
| TXLW1 | KNA1 | TXLW1 | J_1BATL1 | TAXLAW |
| TXLW1 | KNA1 | MANDT | J_1BATL1 | MANDT |
| TXLW2 | KNA1 | MANDT | J_1BATL2 | MANDT |
| TXLW2 | KNA1 | TXLW2 | J_1BATL2 | TAXLAW |
| UWAER | KNA1 | MANDT | TCURC | MANDT |
| UWAER | KNA1 | UWAER | TCURC | WAERS |
| VBUND | KNA1 | MANDT | T880 | MANDT |
| VBUND | KNA1 | VBUND | T880 | RCOMP |
| WERKS | KNA1 | MANDT | T001W | MANDT |
| WERKS | KNA1 | WERKS | T001W | WERKS |
| XSUBT | SYST | MANDT | J_1BTXSTG | MANDT |
| XSUBT | KNA1 | XSUBT | J_1BTXSTG | STGRP |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/kna1.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
