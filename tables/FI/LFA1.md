---
table_name: LFA1
module: FI
short_description: "Vendor Master (General Section)"
source_url: https://leanx.eu/en/sap/table/lfa1.html
scraped_date: 2026-07-27
field_count: 142
key_field_count: 2
fk_relationship_count: 81
---

# LFA1 — Vendor Master (General Section)

## Overview
LFA1 (Vendor Master (General Section)) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link LFA1 to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| LIFNR | Y | LIFNR |  | CHAR | 10 | 0 | Account Number of Vendor or Creditor |
| LAND1 |  | LAND1_GP | T005 | CHAR | 3 | 0 | Country Key |
| NAME1 |  | NAME1_GP |  | CHAR | 35 | 0 | Name 1 |
| NAME2 |  | NAME2_GP |  | CHAR | 35 | 0 | Name 2 |
| NAME3 |  | NAME3_GP |  | CHAR | 35 | 0 | Name 3 |
| NAME4 |  | NAME4_GP |  | CHAR | 35 | 0 | Name 4 |
| ORT01 |  | ORT01_GP |  | CHAR | 35 | 0 | City |
| ORT02 |  | ORT02_GP |  | CHAR | 35 | 0 | District |
| PFACH |  | PFACH |  | CHAR | 10 | 0 | PO Box |
| PSTL2 |  | PSTL2 |  | CHAR | 10 | 0 | P.O. Box Postal Code |
| PSTLZ |  | PSTLZ |  | CHAR | 10 | 0 | Postal Code |
| REGIO |  | REGIO | T005S | CHAR | 3 | 0 | Region (State, Province, County) |
| SORTL |  | SORTL |  | CHAR | 10 | 0 | Sort field |
| STRAS |  | STRAS_GP |  | CHAR | 35 | 0 | House number and street |
| ADRNR |  | ADRNR |  | CHAR | 10 | 0 | Address |
| MCOD1 |  | MCDK1 |  | CHAR | 25 | 0 | Search term for matchcode search |
| MCOD2 |  | MCDK2 |  | CHAR | 25 | 0 | Search term for matchcode search |
| MCOD3 |  | MCDK3 |  | CHAR | 25 | 0 | Search term for matchcode search |
| ANRED |  | ANRED |  | CHAR | 15 | 0 | Title |
| BAHNS |  | BAHNS |  | CHAR | 25 | 0 | Train station |
| BBBNR |  | BBBNR |  | NUMC | 7 | 0 | International location number (part 1) |
| BBSNR |  | BBSNR |  | NUMC | 5 | 0 | International location number (Part 2) |
| BEGRU |  | BRGRU |  | CHAR | 4 | 0 | Authorization Group |
| BRSCH |  | BRSCH | T016 | CHAR | 4 | 0 | Industry key |
| BUBKZ |  | BUBKZ |  | NUMC | 1 | 0 | Check digit for the international location number |
| DATLT |  | DATLT |  | CHAR | 14 | 0 | Data communication line no. |
| DTAMS |  | DTAMS |  | CHAR | 1 | 0 | Indicator for Data Medium Exchange |
| DTAWS |  | DTAWS |  | CHAR | 2 | 0 | Instruction key for data medium exchange |
| ERDAT |  | ERDAT_RF |  | DATS | 8 | 0 | Date on which the Record Was Created |
| ERNAM |  | ERNAM_RF |  | CHAR | 12 | 0 | Name of Person who Created the Object |
| ESRNR |  | ESRNR |  | CHAR | 11 | 0 | ISR Subscriber Number |
| KONZS |  | KONZS |  | CHAR | 10 | 0 | Group key |
| KTOKK |  | KTOKK | T077K | CHAR | 4 | 0 | Vendor account group |
| KUNNR |  | KUNNR | KNA1 | CHAR | 10 | 0 | Customer Number |
| LNRZA |  | LNRZA | LFA1 | CHAR | 10 | 0 | Account Number of the Alternative Payee |
| LOEVM |  | LOEVM_X |  | CHAR | 1 | 0 | Central Deletion Flag for Master Record |
| SPERR |  | SPERB_X |  | CHAR | 1 | 0 | Central posting block |
| SPERM |  | SPERM_X |  | CHAR | 1 | 0 | Centrally imposed purchasing block |
| SPRAS |  | SPRAS | T002 | LANG | 1 | 0 | Language Key |
| STCD1 |  | STCD1 |  | CHAR | 16 | 0 | Tax Number 1 |
| STCD2 |  | STCD2 |  | CHAR | 11 | 0 | Tax Number 2 |
| STKZA |  | STKZA |  | CHAR | 1 | 0 | Indicator: Business Partner Subject to Equalization Tax? |
| STKZU |  | STKZU |  | CHAR | 1 | 0 | Liable for VAT |
| TELBX |  | TELBX |  | CHAR | 15 | 0 | Telebox number |
| TELF1 |  | TELF1 |  | CHAR | 16 | 0 | First telephone number |
| TELF2 |  | TELF2 |  | CHAR | 16 | 0 | Second telephone number |
| TELFX |  | TELFX |  | CHAR | 31 | 0 | Fax Number |
| TELTX |  | TELTX |  | CHAR | 30 | 0 | Teletex number |
| TELX1 |  | TELX1 |  | CHAR | 30 | 0 | Telex number |
| XCPDK |  | XCPDK |  | CHAR | 1 | 0 | Indicator: Is the account a one-time account? |
| XZEMP |  | XZEMP |  | CHAR | 1 | 0 | Indicator: Alternative payee in document allowed ? |
| VBUND |  | RASSC | T880 | CHAR | 6 | 0 | Company ID of trading partner |
| FISKN |  | FISKN_K | LFA1 | CHAR | 10 | 0 | Account number of the master record with fiscal address |
| STCEG |  | STCEG |  | CHAR | 20 | 0 | VAT Registration Number |
| STKZN |  | STKZN |  | CHAR | 1 | 0 | Natural Person |
| SPERQ |  | QSPERRFKT | TQ04A | CHAR | 2 | 0 | Function That Will Be Blocked |
| GBORT |  | GBORT_Q |  | CHAR | 25 | 0 | Place of birth of the person subject to withholding tax |
| GBDAT |  | GBDAT_Q |  | DATS | 8 | 0 | Date of birth of the person subject to withholding tax |
| SEXKZ |  | SEXKZ |  | CHAR | 1 | 0 | Key for the Sex of the Person Subject to Withholding Tax |
| KRAUS |  | KRAUS_CM |  | CHAR | 11 | 0 | Credit information number |
| REVDB |  | REVDB_CM |  | DATS | 8 | 0 | Last review (external) |
| QSSYS |  | QSSYS_IST | TQ02B | CHAR | 4 | 0 | Vendor's QM system |
| KTOCK |  | KTOCK | T077K | CHAR | 4 | 0 | Reference Account Group for One-Time Account (Vendor) |
| PFORT |  | PFORT_GP |  | CHAR | 35 | 0 | PO Box city |
| WERKS |  | WERKS_EXT |  | CHAR | 4 | 0 | Plant (Own or External) |
| LTSNA |  | LTSNA |  | CHAR | 1 | 0 | Indicator: vendor sub-range relevant |
| WERKR |  | WERKR |  | CHAR | 1 | 0 | Indicator: plant level relevant |
| PLKAL |  | FABKL | TFACD | CHAR | 2 | 0 | Factory calendar key |
| DUEFL |  | DUEFL_BKPF |  | CHAR | 1 | 0 | Status of Data Transfer into Subsequent Release |
| TXJCD |  | TXJCD | TTXJ | CHAR | 15 | 0 | Tax Jurisdiction |
| SPERZ |  | SPERZ |  | CHAR | 1 | 0 | Payment Block |
| SCACD |  | SCACD |  | CHAR | 4 | 0 | Standard carrier access code |
| SFRGR |  | SFRGR | TSFG | CHAR | 4 | 0 | Forwarding agent freight group |
| LZONE |  | LZONE | TZONE | CHAR | 10 | 0 | Transportation zone to or from which the goods are delivered |
| XLFZA |  | XLFZA |  | CHAR | 1 | 0 | Indicator: Alternative payee using account number |
| DLGRP |  | DLGRP | TVFCD | CHAR | 4 | 0 | Service agent procedure group |
| FITYP |  | J_1AFITP_D | J_1AFITP | CHAR | 2 | 0 | Tax type |
| STCDT |  | J_1ATOID | J_1ATODC | CHAR | 2 | 0 | Tax Number Type |
| REGSS |  | J_1AREGSS |  | CHAR | 1 | 0 | Registered for Social Insurance |
| ACTSS |  | J_1AACTSS | J_1AACT | CHAR | 3 | 0 | Activity Code for Social Insurance |
| STCD3 |  | STCD3 |  | CHAR | 18 | 0 | Tax Number 3 |
| STCD4 |  | STCD4 |  | CHAR | 18 | 0 | Tax Number 4 |
| STCD5 |  | STCD5 |  | CHAR | 60 | 0 | Tax Number 5 |
| IPISP |  | J_1BINDEQU |  | CHAR | 1 | 0 | Tax Split |
| TAXBS |  | TAXBS |  | NUMC | 1 | 0 | Tax Base in Percentage |
| PROFS |  | PROFS |  | CHAR | 30 | 0 | Profession |
| STGDL |  | STGDL | VTSGD | CHAR | 2 | 0 | Shipment: statistics group, transportation service agent |
| EMNFR |  | EMNFR |  | CHAR | 10 | 0 | External manufacturer code name or number |
| LFURL |  | URL |  | CHAR | 132 | 0 | Uniform Resource Locator |
| J_1KFREPRE |  | REPRES |  | CHAR | 10 | 0 | Name of Representative |
| J_1KFTBUS |  | GESTYP | BUSTYPE | CHAR | 30 | 0 | Type of Business |
| J_1KFTIND |  | INDTYP | INDUSTYPE | CHAR | 30 | 0 | Type of Industry |
| CONFS |  | CONFS_X |  | CHAR | 1 | 0 | Status of Change Authorization (Central) |
| UPDAT |  | UPDAT_RF |  | DATS | 8 | 0 | Date on Which the Changes Were Confirmed |
| UPTIM |  | UPTIM_RF |  | TIMS | 6 | 0 | Time of Last Change Confirmation |
| NODEL |  | NODEL_X |  | CHAR | 1 | 0 | Central deletion block for master record |
| QSSYSDAT |  | QQSSYSDAT |  | DATS | 8 | 0 | Validity date of certification |
| PODKZB |  | PODKZB |  | CHAR | 1 | 0 | Vendor indicator relevant for proof of delivery |
| FISKU |  | FISKU | LFA1 | CHAR | 10 | 0 | Account Number of Master Record of Tax Office Responsible |
| STENR |  | STENR |  | CHAR | 18 | 0 | Tax Number at Responsible Tax Authority |
| CARRIER_CONF |  | /SPE/CARRIER_CNF |  | CHAR | 1 | 0 | Carrier confirmation is expected |
| MIN_COMP |  | J_1BMICRO_COMP |  | CHAR | 1 | 0 | Micro company indicator |
| TERM_LI |  | J_1BTERMS_LIAB |  | CHAR | 1 | 0 | Terms of Liability |
| CRC_NUM |  | J_1BCRC_NUM |  | CHAR | 25 | 0 | CRC number |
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
| J_SC_CAPITAL |  | /SAPNEA/J_SC_CAPITAL |  | CURR | 15 | 2 | Capital Amount |
| J_SC_CURRENCY |  | /SAPNEA/J_SC_CURRENCY | TCURC | CUKY | 5 | 0 | Currency |
| ALC |  | FMFG_ALC | FMFGT_ALC | CHAR | 8 | 0 | Agency Location Code |
| PMT_OFFICE |  | FMFG_PMT_OFF | FMFGT_PO | CHAR | 5 | 0 | Payment Office |
| PPA_RELEVANT |  | FMFG_PPA_RELEVANT |  | CHAR | 1 | 0 | Vendor is PPA relevant |
| PSOFG |  | PSOFG | PSO19 | CHAR | 10 | 0 | Processor group |
| PSOIS |  | PSOIS |  | CHAR | 20 | 0 | Subledger acct preprocessing procedure |
| PSON1 |  | NAME1_GP |  | CHAR | 35 | 0 | Name 1 |
| PSON2 |  | NAME2_GP |  | CHAR | 35 | 0 | Name 2 |
| PSON3 |  | NAME3_GP |  | CHAR | 35 | 0 | Name 3 |
| PSOVN |  | PSOVN |  | CHAR | 35 | 0 | First Name |
| PSOTL |  | PSOTL |  | CHAR | 20 | 0 | Title |
| PSOHS |  | PSOHS |  | CHAR | 6 | 0 | House number: is no longer used from Release 4.6B |
| PSOST |  | PSOST |  | CHAR | 28 | 0 | Street: No longer used from Release 4.6B |
| ENTY_CD |  | OIU_ENTY_CD |  | CHAR | 2 | 0 | Entity Code |
| RES_CNTRY |  | OIU_RES_CNTRY | T005 | CHAR | 3 | 0 | Resident Country |
| RES_REGION |  | OIU_RES_REGION | T005S | CHAR | 3 | 0 | Region of Residence |
| CCODE |  | BUKRS |  | CHAR | 4 | 0 | Company Code |
| TRANSPORT_CHAIN |  | WRF_PSCD_TC_ID | WRF_PSCD_TCHAINH | CHAR | 10 | 0 | Transportation Chain |
| STAGING_TIME |  | WRF_PSCD_MST |  | DEC | 3 | 0 | Staging Time in Days |
| SCHEDULING_TYPE |  | WRF_PSCD_SCHED_TYPE |  | CHAR | 1 | 0 | Scheduling Procedure |
| SUBMI_RELEVANT |  | WRF_SUBMI_RELEVANT |  | CHAR | 1 | 0 | Cross Docking: Relevant for Collective Numbering |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| ACTSS | SYST | MANDT | J_1AACT | MANDT |
| ACTSS | LFA1 | ACTSS | J_1AACT | J_1AACT |
| ALC | LFA1 | MANDT | FMFGT_ALC | MANDT |
| ALC | LFA1 | ALC | FMFGT_ALC | ALC |
| BRSCH | LFA1 | MANDT | T016 | MANDT |
| BRSCH | LFA1 | BRSCH | T016 | BRSCH |
| CNAE | LFA1 | CNAE | J_1BTCNAE | J_1BCNAE |
| CNAE | SYST | MANDT | J_1BTCNAE | MANDT |
| COMSIZE | SYST | MANDT | J_1BTCOMSIZE | MANDT |
| COMSIZE | LFA1 | COMSIZE | J_1BTCOMSIZE | J_1BCOMSIZE |
| DECREGPC | SYST | MANDT | J_1BTDECREGPC | MANDT |
| DECREGPC | LFA1 | DECREGPC | J_1BTDECREGPC | J_1BDECREGPC |
| DLGRP | LFA1 | MANDT | TVFCD | MANDT |
| DLGRP | LFA1 | DLGRP | TVFCD | DLGRP |
| FISKN | LFA1 | FISKN | LFA1 | LIFNR |
| FISKN | LFA1 | MANDT | LFA1 | MANDT |
| FISKU | SYST | MANDT | LFA1 | MANDT |
| FISKU | LFA1 | FISKU | LFA1 | LIFNR |
| FITYP | 'K' |  | J_1AFITP | KOART |
| FITYP | LFA1 | FITYP | J_1AFITP | J_1AFITP |
| FITYP | LFA1 | MANDT | J_1AFITP | MANDT |
| ICMSTAXPAY | LFA1 | ICMSTAXPAY | J_1BTICMSTAXPAY | J_1BICMSTAXPAY |
| ICMSTAXPAY | SYST | MANDT | J_1BTICMSTAXPAY | MANDT |
| INDTYP | SYST | MANDT | J_1BTINDTYP | MANDT |
| INDTYP | LFA1 | INDTYP | J_1BTINDTYP | J_1BINDTYP |
| J_1KFTBUS | LFA1 | MANDT | BUSTYPE | MANDT |
| J_1KFTBUS | LFA1 | J_1KFTBUS | BUSTYPE | GESTYP |
| J_1KFTIND | LFA1 | MANDT | INDUSTYPE | MANDT |
| J_1KFTIND | LFA1 | J_1KFTIND | INDUSTYPE | INDTYPE |
| J_SC_CURRENCY | LFA1 | MANDT | TCURC | MANDT |
| J_SC_CURRENCY | LFA1 | J_SC_CURRENCY | TCURC | WAERS |
| KTOCK | LFA1 | KTOCK | T077K | KTOKK |
| KTOCK | LFA1 | MANDT | T077K | MANDT |
| KTOKK | LFA1 | MANDT | T077K | MANDT |
| KTOKK | LFA1 | KTOKK | T077K | KTOKK |
| KUNNR | LFA1 | MANDT | KNA1 | MANDT |
| KUNNR | LFA1 | KUNNR | KNA1 | KUNNR |
| LAND1 | LFA1 | MANDT | T005 | MANDT |
| LAND1 | LFA1 | LAND1 | T005 | LAND1 |
| LEGALNAT | SYST | MANDT | J_1BTLEGALNAT | MANDT |
| LEGALNAT | LFA1 | LEGALNAT | J_1BTLEGALNAT | J_1BLEGALNAT |
| LNRZA | LFA1 | MANDT | LFA1 | MANDT |
| LNRZA | LFA1 | LNRZA | LFA1 | LIFNR |
| LZONE | LFA1 | LZONE | TZONE | ZONE1 |
| LZONE | LFA1 | MANDT | TZONE | MANDT |
| LZONE | LFA1 | LAND1 | TZONE | LAND1 |
| MANDT | LFA1 | MANDT | T000 | MANDT |
| PLKAL | LFA1 | PLKAL | TFACD | IDENT |
| PMT_OFFICE | LFA1 | MANDT | FMFGT_PO | MANDT |
| PMT_OFFICE | LFA1 | PMT_OFFICE | FMFGT_PO | PMT_OFFICE |
| PSOFG | LFA1 | PSOFG | PSO19 | PSOFG |
| PSOFG | LFA1 | MANDT | PSO19 | MANDT |
| QSSYS | LFA1 | MANDT | TQ02B | MANDT |
| QSSYS | LFA1 | QSSYS | TQ02B | QSSYSFAM |
| REGIO | LFA1 | MANDT | T005S | MANDT |
| REGIO | LFA1 | LAND1 | T005S | LAND1 |
| REGIO | LFA1 | REGIO | T005S | BLAND |
| RES_CNTRY | SYST | MANDT | T005 | MANDT |
| RES_CNTRY | LFA1 | RES_CNTRY | T005 | LAND1 |
| RES_REGION | SYST | MANDT | T005S | MANDT |
| RES_REGION | LFA1 | RES_CNTRY | T005S | LAND1 |
| RES_REGION | LFA1 | RES_REGION | T005S | BLAND |
| SFRGR | LFA1 | MANDT | TSFG | MANDT |
| SFRGR | LFA1 | SFRGR | TSFG | SFRGR |
| SPERQ | LFA1 | MANDT | TQ04A | MANDT |
| SPERQ | LFA1 | SPERQ | TQ04A | SPERRFKT |
| SPRAS | LFA1 | SPRAS | T002 | SPRAS |
| STCDT | LFA1 | MANDT | J_1ATODC | MANDT |
| STCDT | LFA1 | STCDT | J_1ATODC | J_1ATODC |
| STGDL | LFA1 | MANDT | VTSGD | MANDT |
| STGDL | LFA1 | STGDL | VTSGD | STGDL |
| TDT | SYST | MANDT | J_1BTTDT | MANDT |
| TDT | LFA1 | TDT | J_1BTTDT | J_1BTDT |
| TRANSPORT_CHAIN | * |  | WRF_PSCD_TCHAINH | TC_MODE |
| TRANSPORT_CHAIN | SYST | MANDT | WRF_PSCD_TCHAINH | MANDT |
| TRANSPORT_CHAIN | LFA1 | TRANSPORT_CHAIN | WRF_PSCD_TCHAINH | TC_ID |
| TXJCD | LFA1 | TXJCD | TTXJ | TXJCD |
| TXJCD | LFA1 | MANDT | TTXJ | MANDT |
| TXJCD | T005 | KALSM | TTXJ | KALSM |
| VBUND | LFA1 | MANDT | T880 | MANDT |
| VBUND | LFA1 | VBUND | T880 | RCOMP |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/lfa1.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
