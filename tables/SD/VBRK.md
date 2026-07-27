---
table_name: VBRK
module: SD
short_description: "Billing Document: Header Data"
source_url: https://leanx.eu/en/sap/table/vbrk.html
scraped_date: 2026-07-27
field_count: 137
key_field_count: 2
fk_relationship_count: 98
---

# VBRK — Billing Document: Header Data

## Overview
VBRK (Billing Document: Header Data) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link VBRK to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| VBELN | Y | VBELN_VF | VBUK | CHAR | 10 | 0 | Billing Document |
| FKART |  | FKART | TVFK | CHAR | 4 | 0 | Billing Type |
| FKTYP |  | FKTYP |  | CHAR | 1 | 0 | Billing category |
| VBTYP |  | VBTYP |  | CHAR | 1 | 0 | SD document category |
| WAERK |  | WAERK | TCURC | CUKY | 5 | 0 | SD Document Currency |
| VKORG |  | VKORG | TVKO | CHAR | 4 | 0 | Sales Organization |
| VTWEG |  | VTWEG | TVTW | CHAR | 2 | 0 | Distribution Channel |
| KALSM |  | KALSMASD | T683 | CHAR | 6 | 0 | Sales and Distribution: Pricing Procedure in Pricing |
| KNUMV |  | KNUMV |  | CHAR | 10 | 0 | Number of the document condition |
| VSBED |  | VSBED | TVSB | CHAR | 2 | 0 | Shipping Conditions |
| FKDAT |  | FKDAT |  | DATS | 8 | 0 | Billing date for billing index and printout |
| BELNR |  | BELNR_D |  | CHAR | 10 | 0 | Accounting Document Number |
| GJAHR |  | GJAHR |  | NUMC | 4 | 0 | Fiscal Year |
| POPER |  | POPER |  | NUMC | 3 | 0 | Posting period |
| KONDA |  | KONDA | T188 | CHAR | 2 | 0 | Price group (customer) |
| KDGRP |  | KDGRP | T151 | CHAR | 2 | 0 | Customer group |
| BZIRK |  | BZIRK | T171 | CHAR | 6 | 0 | Sales district |
| PLTYP |  | PLTYP | T189 | CHAR | 2 | 0 | Price list type |
| INCO1 |  | INCO1 | TINC | CHAR | 3 | 0 | Incoterms (Part 1) |
| INCO2 |  | INCO2 |  | CHAR | 28 | 0 | Incoterms (Part 2) |
| EXPKZ |  | EXPKZ |  | CHAR | 1 | 0 | Export indicator |
| RFBSK |  | RFBSK |  | CHAR | 1 | 0 | Status for transfer to accounting |
| MRNKZ |  | MRNKZ |  | CHAR | 1 | 0 | Manual invoice maintenance |
| KURRF |  | KURRF |  | DEC | 9 | 5 | Exchange rate for FI postings |
| CPKUR |  | CPKUR |  | CHAR | 1 | 0 | ID:Exchange rate setting (no new rate determ.in bill.doc.) |
| VALTG |  | VALTG |  | NUMC | 2 | 0 | Additional value days |
| VALDT |  | VALDT |  | DATS | 8 | 0 | Fixed value date |
| ZTERM |  | DZTERM |  | CHAR | 4 | 0 | Terms of Payment Key |
| ZLSCH |  | SCHZW_BSEG | T042Z | CHAR | 1 | 0 | Payment Method |
| KTGRD |  | KTGRD | TVKT | CHAR | 2 | 0 | Account assignment group for this customer |
| LAND1 |  | LLAND | T005 | CHAR | 3 | 0 | Country of Destination |
| REGIO |  | REGIO | T005S | CHAR | 3 | 0 | Region (State, Province, County) |
| COUNC |  | COUNC | T005E | CHAR | 3 | 0 | County Code |
| CITYC |  | CITYC | T005G | CHAR | 4 | 0 | City Code |
| BUKRS |  | BUKRS | T001 | CHAR | 4 | 0 | Company Code |
| TAXK1 |  | TAXK1 |  | CHAR | 1 | 0 | Tax classification 1 for customer |
| TAXK2 |  | TAXK2 |  | CHAR | 1 | 0 | Tax classification 2 for customer |
| TAXK3 |  | TAXK3 |  | CHAR | 1 | 0 | Tax classification 3 for customer |
| TAXK4 |  | TAXK4 |  | CHAR | 1 | 0 | Tax Classification 4 Customer |
| TAXK5 |  | TAXK5 |  | CHAR | 1 | 0 | Tax classification 5 for customer |
| TAXK6 |  | TAXK6 |  | CHAR | 1 | 0 | Tax classification 6 for customer |
| TAXK7 |  | TAXK7 |  | CHAR | 1 | 0 | Tax classification 7 for customer |
| TAXK8 |  | TAXK8 |  | CHAR | 1 | 0 | Tax classification 8 for customer |
| TAXK9 |  | TAXK9 |  | CHAR | 1 | 0 | Tax classification 9 for customer |
| NETWR |  | NETWR |  | CURR | 15 | 2 | Net Value in Document Currency |
| ZUKRI |  | DZUKRI |  | CHAR | 40 | 0 | Combination criteria in the billing document |
| ERNAM |  | ERNAM |  | CHAR | 12 | 0 | Name of Person who Created the Object |
| ERZET |  | ERZET |  | TIMS | 6 | 0 | Entry time |
| ERDAT |  | ERDAT |  | DATS | 8 | 0 | Date on Which Record Was Created |
| STAFO |  | STAFO |  | CHAR | 6 | 0 | Update group for statistics update |
| KUNRG |  | KUNRG | KNA1 | CHAR | 10 | 0 | Payer |
| KUNAG |  | KUNAG | KNA1 | CHAR | 10 | 0 | Sold-to party |
| MABER |  | MABER | T047M | CHAR | 2 | 0 | Dunning Area |
| STWAE |  | STWAE | TCURC | CUKY | 5 | 0 | Statistics currency |
| EXNUM |  | EXNUM | EIKP | CHAR | 10 | 0 | Number of foreign trade data in MM and SD documents |
| STCEG |  | STCEG |  | CHAR | 20 | 0 | VAT Registration Number |
| AEDAT |  | AEDAT |  | DATS | 8 | 0 | Changed On |
| SFAKN |  | SFAKN | VBUK | CHAR | 10 | 0 | Cancelled billing document number |
| KNUMA |  | KNUMA | KONA | CHAR | 10 | 0 | Agreement (various conditions grouped together) |
| FKART_RL |  | FKART_RL | TVFK | CHAR | 4 | 0 | Invoice list type |
| FKDAT_RL |  | FKDAT_RL |  | DATS | 8 | 0 | Billing date for the invoice list |
| KURST |  | KURST | TCURV | CHAR | 4 | 0 | Exchange Rate Type |
| MSCHL |  | MSCHL | T040 | CHAR | 1 | 0 | Dunning key |
| MANSP |  | MANSP | T040S | CHAR | 1 | 0 | Dunning block |
| SPART |  | SPART | TSPA | CHAR | 2 | 0 | Division |
| KKBER |  | KKBER | T014 | CHAR | 4 | 0 | Credit control area |
| KNKLI |  | KNKLI | KNA1 | CHAR | 10 | 0 | Customer's account number with credit limit reference |
| CMWAE |  | WAERS_CM | TCURC | CUKY | 5 | 0 | Currency key of credit control area |
| CMKUF |  | CMKUF |  | DEC | 9 | 5 | Credit data exchange rate at billing document rate |
| HITYP_PR |  | HITYP_PR | THIT | CHAR | 1 | 0 | Hierarchy type for pricing |
| BSTNK_VF |  | BSTKD |  | CHAR | 35 | 0 | Customer purchase order number |
| VBUND |  | RASSC | T880 | CHAR | 6 | 0 | Company ID of trading partner |
| FKART_AB |  | FKART_AB |  | CHAR | 4 | 0 | Accrual billing type |
| KAPPL |  | KAPPL |  | CHAR | 2 | 0 | Application |
| LANDTX |  | LANDTX |  | CHAR | 3 | 0 | Tax departure country |
| STCEG_H |  | STCEG_H |  | CHAR | 1 | 0 | Origin of sales tax ID number |
| STCEG_L |  | STCEG_L |  | CHAR | 3 | 0 | Country of Sales Tax ID Number |
| XBLNR |  | XBLNR_V1 |  | CHAR | 16 | 0 | Reference Document Number |
| ZUONR |  | ORDNR_V |  | CHAR | 18 | 0 | Assignment number |
| MWSBK |  | MWSBP |  | CURR | 13 | 2 | Tax amount in document currency |
| LOGSYS |  | LOGSYS |  | CHAR | 10 | 0 | Logical system |
| FKSTO |  | FKSTO |  | CHAR | 1 | 0 | Billing document is cancelled |
| XEGDR |  | XEGDR |  | CHAR | 1 | 0 | Indicator: Triangular deal within the EU ? |
| RPLNR |  | RPLNR | FPLA | CHAR | 10 | 0 | Number of payment card plan type |
| LCNUM |  | LCNUM | AKKP | CHAR | 10 | 0 | Financial doc. processing: Internal financial doc. number |
| J_1AFITP |  | J_1AFITP_D | J_1AFITP | CHAR | 2 | 0 | Tax type |
| KURRF_DAT |  | WWERT_D |  | DATS | 8 | 0 | Translation Date |
| AKWAE |  | AKWAE | TCURC | CUKY | 5 | 0 | Currency key for letter-of-credit procg in foreign trade |
| AKKUR |  | AKKUR |  | DEC | 9 | 5 | Exchange rate for letter-of-credit procg in foreign trade |
| KIDNO |  | KIDNO |  | CHAR | 30 | 0 | Payment Reference |
| BVTYP |  | BVTYP |  | CHAR | 4 | 0 | Partner Bank Type |
| NUMPG |  | J_1ANOPG |  | NUMC | 3 | 0 | Number of pages of invoice |
| BUPLA |  | BUPLA | J_1BBRANCH | CHAR | 4 | 0 | Business Place |
| VKONT |  | CORR_VKONT_KK |  | CHAR | 12 | 0 | Contract Account Number |
| FKK_DOCSTAT |  | DOCSTAT_KK |  | CHAR | 1 | 0 | Additional Status Transfer to Fin. Accounting (Res. RFBSK) |
| NRZAS |  | CHAR12 |  | CHAR | 12 | 0 | Character Field of Length 12 |
| SPE_BILLING_IND |  | /SPE/DE_BILLING_IND |  | CHAR | 1 | 0 | EWM Billing Indicator |
| VTREF |  | CORR_VTREF_KK |  | CHAR | 20 | 0 | Reference Specifications from Contract |
| FK_SOURCE_SYS |  | FK_SOURCE_SYS |  | CHAR | 10 | 0 | Source System |
| FKTYP_CRM |  | FKTYP_CRM |  | CHAR | 1 | 0 | Billing Category in CRM |
| STGRD |  | STGRD | T041C | CHAR | 2 | 0 | Reason for Reversal |
| VBTYP_EXT |  | TDD_VBTYP_EXT |  | CHAR | 4 | 0 | Extension of SD Document Category |
| DPC_REL |  | /SAPPCE/DPC_REL |  | CHAR | 1 | 0 | Flag: DPC relevant |
| OICHEADOFF |  | KNRZE |  | CHAR | 10 | 0 | Head office account number (in branch accounts) |
| OIC_INPD |  | OIC_INPD |  | CHAR | 1 | 0 | Invoice pricing date rule |
| OINETCYC |  | OIA_NETCYC | T008 | CHAR | 1 | 0 | Netting cycle (FI blocking indicator) |
| OIEXGNUM |  | OIA_EXGNUM |  | CHAR | 10 | 0 | Exchange agreement number |
| OIEXGTYP |  | OIA_EXGTYP |  | CHAR | 4 | 0 | Exchange type |
| OIFEEPD |  | OIA_FEEPD |  | CHAR | 1 | 0 | Fee pricing date |
| OIRIINVDOC |  | OIRI_INVDOC |  | CHAR | 3 | 0 | SSR invoicing - invoicing document type |
| OIRIPBLNR |  | OIF_PBLNR |  | CHAR | 10 | 0 | Business location identifier (IS-Oil MRN) |
| OIRICOMMCAL |  | OIRI_COMMCAL |  | CHAR | 2 | 0 | Calendar for monthly commission recalculation |
| OIRIDCLAIM |  | OIRI_DCLAIM |  | CHAR | 1 | 0 | Daily claim document |
| OIRIPCTOT |  | OIRI_PCTOT |  | CURR | 15 | 2 | Payment card total |
| OIRICHIND |  | OIRI_CHIND |  | CHAR | 1 | 0 | Clearing house document indicator |
| OIRMATHANDGRP |  | OIRA_MATHANDGRP |  | CHAR | 2 | 0 | Material handling group (IS-Oil SSR) |
| OIR_CHOBJ |  | OIRE_CHOBJ |  | CHAR | 6 | 0 | SSR PC: Clearing house |
| OICSDPORGINV |  | OIC_VBELN_ORG |  | CHAR | 10 | 0 | Original billing document |
| OICSDPVERNO |  | OIC_SDP_DVERNO |  | CHAR | 2 | 0 | Version number sequence |
| OIU_DN_NO |  |  |  | CHAR | 20 | 0 |  |
| OIU_WL_NO |  |  |  | CHAR | 15 | 0 |  |
| OIU_WC_NO |  |  |  | CHAR | 5 | 0 |  |
| OIU_MP_NO |  |  |  | CHAR | 20 | 0 |  |
| OIU_MAJPD_CD |  |  |  | CHAR | 1 | 0 |  |
| OIU_VNAME |  |  |  | CHAR | 6 | 0 |  |
| OIU_DOI_NO |  |  |  | CHAR | 5 | 0 |  |
| OIU_VBELN |  |  |  | CHAR | 10 | 0 |  |
| OIU_PPA_RSN_CD |  |  |  | CHAR | 2 | 0 |  |
| OIU_PRCS_DT |  |  |  | DATS | 8 | 0 |  |
| OIU_FREQ_CD |  |  |  | CHAR | 1 | 0 |  |
| MNDID |  | SEPA_MNDID |  | CHAR | 35 | 0 | Unique Referene to Mandate per Payment Recipient |
| PAY_TYPE |  | SEPA_PAY_TYPE |  | CHAR | 1 | 0 | SEPA: Transaction Type |
| SEPON |  | SD_SEPA_FLAG |  | CHAR | 1 | 0 | SEPA-Relevance |
| MNDVG |  | SD_SEPA_FLAG |  | CHAR | 1 | 0 | SEPA-Relevance |
| SPPAYM |  | SPPAYM |  | CHAR | 2 | 0 | Payment Form for Special Payment Method |
| SPPORD |  | SPPORD |  | CHAR | 10 | 0 | Sales Order for Special Payment Method |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| AKWAE | VBRK | MANDT | TCURC | MANDT |
| AKWAE | VBRK | AKWAE | TCURC | WAERS |
| BUKRS | VBRK | BUKRS | T001 | BUKRS |
| BUKRS | VBRK | MANDT | T001 | MANDT |
| BUPLA | VBRK | BUPLA | J_1BBRANCH | BRANCH |
| BUPLA | VBRK | MANDT | J_1BBRANCH | MANDT |
| BUPLA | VBRK | BUKRS | J_1BBRANCH | BUKRS |
| BZIRK | VBRK | MANDT | T171 | MANDT |
| BZIRK | VBRK | BZIRK | T171 | BZIRK |
| CITYC | VBRK | CITYC | T005G | CITYC |
| CITYC | VBRK | MANDT | T005G | MANDT |
| CITYC | VBRK | LAND1 | T005G | LAND1 |
| CITYC | VBRK | REGIO | T005G | REGIO |
| CMWAE | VBRK | MANDT | TCURC | MANDT |
| CMWAE | VBRK | CMWAE | TCURC | WAERS |
| COUNC | VBRK | REGIO | T005E | REGIO |
| COUNC | VBRK | COUNC | T005E | COUNC |
| COUNC | VBRK | MANDT | T005E | MANDT |
| COUNC | VBRK | LAND1 | T005E | LAND1 |
| EXNUM | VBRK | MANDT | EIKP | MANDT |
| EXNUM | VBRK | EXNUM | EIKP | EXNUM |
| FKART | VBRK | MANDT | TVFK | MANDT |
| FKART | VBRK | FKART | TVFK | FKART |
| FKART_RL | VBRK | MANDT | TVFK | MANDT |
| FKART_RL | VBRK | FKART_RL | TVFK | FKART |
| HITYP_PR | VBRK | MANDT | THIT | MANDT |
| HITYP_PR | VBRK | HITYP_PR | THIT | HITYP |
| INCO1 | VBRK | MANDT | TINC | MANDT |
| INCO1 | VBRK | INCO1 | TINC | INCO1 |
| J_1AFITP | SY | MANDT | J_1AFITP | MANDT |
| J_1AFITP | 'D' |  | J_1AFITP | KOART |
| J_1AFITP | VBRK | J_1AFITP | J_1AFITP | J_1AFITP |
| KALSM | VBRK | MANDT | T683 | MANDT |
| KALSM | T681Z | KVEWE | T683 | KVEWE |
| KALSM | T681Z | KAPPL | T683 | KAPPL |
| KALSM | VBRK | KALSM | T683 | KALSM |
| KDGRP | VBRK | MANDT | T151 | MANDT |
| KDGRP | VBRK | KDGRP | T151 | KDGRP |
| KKBER | VBRK | MANDT | T014 | MANDT |
| KKBER | VBRK | KKBER | T014 | KKBER |
| KNKLI | VBRK | MANDT | KNA1 | MANDT |
| KNKLI | VBRK | KNKLI | KNA1 | KUNNR |
| KNUMA | VBRK | MANDT | KONA | MANDT |
| KNUMA | VBRK | KNUMA | KONA | KNUMA |
| KONDA | VBRK | MANDT | T188 | MANDT |
| KONDA | VBRK | KONDA | T188 | KONDA |
| KTGRD | VBRK | MANDT | TVKT | MANDT |
| KTGRD | VBRK | KTGRD | TVKT | KTGRD |
| KUNAG | VBRK | MANDT | KNA1 | MANDT |
| KUNAG | VBRK | KUNAG | KNA1 | KUNNR |
| KUNRG | VBRK | MANDT | KNA1 | MANDT |
| KUNRG | VBRK | KUNRG | KNA1 | KUNNR |
| KURST | VBRK | KURST | TCURV | KURST |
| KURST | VBRK | MANDT | TCURV | MANDT |
| LAND1 | VBRK | MANDT | T005 | MANDT |
| LAND1 | VBRK | LAND1 | T005 | LAND1 |
| LCNUM | VBRK | MANDT | AKKP | MANDT |
| LCNUM | VBRK | LCNUM | AKKP | LCNUM |
| MABER | VBRK | MANDT | T047M | MANDT |
| MABER | VBRK | BUKRS | T047M | BUKRS |
| MABER | VBRK | MABER | T047M | MABER |
| MANDT | VBRK | MANDT | T000 | MANDT |
| MANSP | VBRK | MANSP | T040S | MANSP |
| MANSP | VBRK | MANDT | T040S | MANDT |
| MSCHL | VBRK | MANDT | T040 | MANDT |
| MSCHL | VBRK | MSCHL | T040 | MSCHL |
| OINETCYC | VBRK | MANDT | T008 | MANDT |
| OINETCYC | VBRK | OINETCYC | T008 | ZAHLS |
| PLTYP | VBRK | PLTYP | T189 | PLTYP |
| PLTYP | VBRK | MANDT | T189 | MANDT |
| REGIO | VBRK | MANDT | T005S | MANDT |
| REGIO | VBRK | LAND1 | T005S | LAND1 |
| REGIO | VBRK | REGIO | T005S | BLAND |
| RPLNR | VBRK | MANDT | FPLA | MANDT |
| RPLNR | VBRK | RPLNR | FPLA | FPLNR |
| SFAKN | VBRK | MANDT | VBUK | MANDT |
| SFAKN | VBRK | SFAKN | VBUK | VBELN |
| SPART | VBRK | MANDT | TSPA | MANDT |
| SPART | VBRK | SPART | TSPA | SPART |
| STGRD | VBRK | MANDT | T041C | MANDT |
| STGRD | VBRK | STGRD | T041C | STGRD |
| STWAE | VBRK | MANDT | TCURC | MANDT |
| STWAE | VBRK | STWAE | TCURC | WAERS |
| VBELN | VBRK | MANDT | VBUK | MANDT |
| VBELN | VBRK | VBELN | VBUK | VBELN |
| VBUND | VBRK | MANDT | T880 | MANDT |
| VBUND | VBRK | VBUND | T880 | RCOMP |
| VKORG | VBRK | MANDT | TVKO | MANDT |
| VKORG | VBRK | VKORG | TVKO | VKORG |
| VSBED | VBRK | VSBED | TVSB | VSBED |
| VSBED | VBRK | MANDT | TVSB | MANDT |
| VTWEG | VBRK | MANDT | TVTW | MANDT |
| VTWEG | VBRK | VTWEG | TVTW | VTWEG |
| WAERK | VBRK | MANDT | TCURC | MANDT |
| WAERK | VBRK | WAERK | TCURC | WAERS |
| ZLSCH | VBRK | ZLSCH | T042Z | ZLSCH |
| ZLSCH | VBRK | MANDT | T042Z | MANDT |
| ZLSCH | T001 | LAND1 | T042Z | LAND1 |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/vbrk.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
