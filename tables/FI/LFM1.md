---
table_name: LFM1
module: FI
short_description: "Vendor master record purchasing organization data"
source_url: https://leanx.eu/en/sap/table/lfm1.html
scraped_date: 2026-07-27
field_count: 59
key_field_count: 3
fk_relationship_count: 53
---

# LFM1 — Vendor master record purchasing organization data

## Overview
LFM1 (Vendor master record purchasing organization data) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link LFM1 to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| LIFNR | Y | ELIFN | LFA1 | CHAR | 10 | 0 | Vendor Account Number |
| EKORG | Y | EKORG | T024E | CHAR | 4 | 0 | Purchasing Organization |
| ERDAT |  | ERDAT |  | DATS | 8 | 0 | Date on Which Record Was Created |
| ERNAM |  | ERNAM |  | CHAR | 12 | 0 | Name of Person who Created the Object |
| SPERM |  | SPERM_M |  | CHAR | 1 | 0 | Purchasing block at purchasing organization level |
| LOEVM |  | LOEVM_M |  | CHAR | 1 | 0 | Delete flag for vendor at purchasing level |
| LFABC |  | LFABC |  | CHAR | 1 | 0 | ABC indicator |
| WAERS |  | BSTWA | TCURC | CUKY | 5 | 0 | Purchase order currency |
| VERKF |  | EVERK |  | CHAR | 30 | 0 | Responsible Salesperson at Vendor's Office |
| TELF1 |  | TELFE |  | CHAR | 16 | 0 | Vendor's telephone number |
| MINBW |  | MINBW |  | CURR | 13 | 2 | Minimum order value |
| ZTERM |  | DZTERM |  | CHAR | 4 | 0 | Terms of Payment Key |
| INCO1 |  | INCO1 | TINC | CHAR | 3 | 0 | Incoterms (Part 1) |
| INCO2 |  | INCO2 |  | CHAR | 28 | 0 | Incoterms (Part 2) |
| WEBRE |  | WEBRE |  | CHAR | 1 | 0 | Indicator: GR-Based Invoice Verification |
| KZABS |  | KZABS |  | CHAR | 1 | 0 | Order Acknowledgment Requirement |
| KALSK |  | KALSK | TMKK | CHAR | 2 | 0 | Group for Calculation Schema (Vendor) |
| KZAUT |  | KZAUT |  | CHAR | 1 | 0 | Automatic Generation of Purchase Order Allowed |
| EXPVZ |  | EXPVZ | T618 | CHAR | 1 | 0 | Mode of Transport for Foreign Trade |
| ZOLLA |  | DZOLLS | T615 | CHAR | 6 | 0 | Customs Office: Office of Exit/Entry for Foreign Trade |
| MEPRF |  | MEPRF |  | CHAR | 1 | 0 | Price Determination (Pricing) Date Control |
| EKGRP |  | EKGRP | T024 | CHAR | 3 | 0 | Purchasing Group |
| XERSY |  | XERSY |  | CHAR | 1 | 0 | Evaluated Receipt Settlement (ERS) |
| PLIFZ |  | PLIFZ |  | DEC | 3 | 0 | Planned Delivery Time in Days |
| MRPPP |  | MRPPP_W | T439G | CHAR | 3 | 0 | Planning calendar |
| LFRHY |  | LFRHY | T439G | CHAR | 3 | 0 | Planning cycle |
| LIBES |  | LIBES |  | CHAR | 1 | 0 | Order entry by vendor |
| LIPRE |  | LIPRE | TWYAZ | CHAR | 2 | 0 | Price marking, vendor |
| LISER |  | LISER |  | CHAR | 1 | 0 | Rack-jobbing: vendor |
| PRFRE |  | PRFRE_LH |  | CHAR | 1 | 0 | Indicator: "relev. to price determination (vend. hierarchy) |
| NRGEW |  | NRGEW |  | CHAR | 1 | 0 | Indicator whether discount in kind granted |
| BOIND |  | BOIND |  | CHAR | 1 | 0 | Indicator: index compilation for subseq. settlement active |
| BLIND |  | BLIND |  | CHAR | 1 | 0 | Indicator: Doc. index compilation active for purchase orders |
| KZRET |  | KZRET |  | CHAR | 1 | 0 | Indicates whether vendor is returns vendor |
| SKRIT |  | SKRIT |  | CHAR | 1 | 0 | Vendor sort criterion for materials |
| BSTAE |  | BSTAE | T163L | CHAR | 4 | 0 | Confirmation Control Key |
| RDPRF |  | RDPRF | RDPR | CHAR | 4 | 0 | Rounding Profile |
| MEGRU |  | MEGRU | TWMEG | CHAR | 4 | 0 | Unit of Measure Group |
| VENSL |  | VENSL |  | DEC | 4 | 1 | Vendor service level |
| BOPNR |  | BOPNR | TWBO1 | CHAR | 4 | 0 | Restriction Profile for PO-Based Load Building |
| XERSR |  | XERSR |  | CHAR | 1 | 0 | Automatic evaluated receipt settlement for return items |
| EIKTO |  | EIKTO_M |  | CHAR | 12 | 0 | Our account number with the vendor |
| ABUEB |  | ABUEB |  | CHAR | 4 | 0 | Release Creation Profile |
| PAPRF |  | WVMI_PAPRF | TWVMO | CHAR | 4 | 0 | Profile for transferring material data via IDoc PROACT |
| AGREL |  | AGREL |  | CHAR | 1 | 0 | Indicator: Relevant for agency business |
| XNBWY |  | XNBWY |  | CHAR | 1 | 0 | Revaluation allowed |
| VSBED |  | VSBED | TVSB | CHAR | 2 | 0 | Shipping Conditions |
| LEBRE |  | LEBRE |  | CHAR | 1 | 0 | Indicator for Service-Based Invoice Verification |
| BOLRE |  | BOLRE |  | CHAR | 1 | 0 | Indicator: vendor subject to subseq. settlement accounting |
| UMSAE |  | UMSAE |  | CHAR | 1 | 0 | Comparison/agreement of business volumes necessary |
| VENDOR_RMA_REQ |  | MSR_VRMA_REQ_LFM1 |  | CHAR | 1 | 0 | Vendor RMA Number Required |
| OIHANTYP |  | OIH_HANTYP | OIH5 | CHAR | 2 | 0 | Excise Duty Handling Type |
| OIA_SPLTIV |  | OIA_SPLTIV |  | CHAR | 1 | 0 | Indicator for split invoice verification |
| OIHVGROUP |  | OIH_J1B_VTXGR | OIH2V_J1B | CHAR | 4 | 0 | Vendor group (refinery/mill/other) |
| OIMATCYC |  | OIA_INVCYC |  | NUMC | 1 | 0 | Invoice cycle |
| ACTIVITY_PROFIL |  | WRF_PCTR_ACT_PROF | WRFT_ACT_PROF | CHAR | 4 | 0 | Activity Profile for PO Controlling |
| TRANSPORT_CHAIN |  | WRF_PSCD_TC_ID | WRF_PSCD_TCHAINH | CHAR | 10 | 0 | Transportation Chain |
| STAGING_TIME |  | WRF_PSCD_MST |  | DEC | 3 | 0 | Staging Time in Days |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| ACTIVITY_PROFIL | SYST | MANDT | WRFT_ACT_PROF | MANDT |
| ACTIVITY_PROFIL | LFM1 | ACTIVITY_PROFIL | WRFT_ACT_PROF | ACT_PROF |
| BOPNR | LFM1 | BOPNR | TWBO1 | BOPNR |
| BOPNR | * |  | TWBO1 | BORESTRI |
| BOPNR | * |  | TWBO1 | BOTYPI |
| BOPNR | LFM1 | MANDT | TWBO1 | MANDT |
| BSTAE | LFM1 | BSTAE | T163L | BSTAE |
| BSTAE | LFM1 | MANDT | T163L | MANDT |
| EKGRP | SYST | MANDT | T024 | MANDT |
| EKGRP | LFM1 | EKGRP | T024 | EKGRP |
| EKORG | LFM1 | MANDT | T024E | MANDT |
| EKORG | LFM1 | EKORG | T024E | EKORG |
| EXPVZ | *T001 | LAND1 | T618 | LAND1 |
| EXPVZ | LFM1 | EXPVZ | T618 | EXPVZ |
| EXPVZ | SYST | MANDT | T618 | MANDT |
| INCO1 | LFM1 | INCO1 | TINC | INCO1 |
| INCO1 | SYST | MANDT | TINC | MANDT |
| KALSK | SYST | MANDT | TMKK | MANDT |
| KALSK | LFM1 | KALSK | TMKK | KALSK |
| LFRHY | SYST | MANDT | T439G | MANDT |
| LFRHY | LFM2 | WERKS | T439G | WERKS |
| LFRHY | LFM1 | LFRHY | T439G | MRPPP |
| LIFNR | LFM1 | MANDT | LFA1 | MANDT |
| LIFNR | LFM1 | LIFNR | LFA1 | LIFNR |
| LIPRE | SYST | MANDT | TWYAZ | MANDT |
| LIPRE | LFM1 | LIPRE | TWYAZ | LIPRE |
| MANDT | LFM1 | MANDT | T000 | MANDT |
| MEGRU | * |  | TWMEG | MEINS |
| MEGRU | LFM1 | MANDT | TWMEG | MANDT |
| MEGRU | LFM1 | MEGRU | TWMEG | MEGRU |
| MRPPP | LFM1 | MRPPP | T439G | MRPPP |
| MRPPP | SYST | MANDT | T439G | MANDT |
| MRPPP | LFM2 | WERKS | T439G | WERKS |
| OIHANTYP | LFM1 | MANDT | OIH5 | MANDT |
| OIHANTYP | LFM1 | OIHANTYP | OIH5 | HANTYP |
| OIHVGROUP | SYST | MANDT | OIH2V_J1B | MANDT |
| OIHVGROUP | LFM1 | OIHVGROUP | OIH2V_J1B | OIHVTXGR |
| PAPRF | LFM1 | MANDT | TWVMO | MANDT |
| PAPRF | LFM1 | PAPRF | TWVMO | PAPRF |
| RDPRF | LFM1 | MANDT | RDPR | MANDT |
| RDPRF | * |  | RDPR | WERKS |
| RDPRF | LFM1 | RDPRF | RDPR | RDPRF |
| RDPRF | * |  | RDPR | RDZAE |
| TRANSPORT_CHAIN | SYST | MANDT | WRF_PSCD_TCHAINH | MANDT |
| TRANSPORT_CHAIN | LFM1 | TRANSPORT_CHAIN | WRF_PSCD_TCHAINH | TC_ID |
| TRANSPORT_CHAIN | * |  | WRF_PSCD_TCHAINH | TC_MODE |
| VSBED | LFM1 | MANDT | TVSB | MANDT |
| VSBED | LFM1 | VSBED | TVSB | VSBED |
| WAERS | SYST | MANDT | TCURC | MANDT |
| WAERS | LFM1 | WAERS | TCURC | WAERS |
| ZOLLA | SYST | MANDT | T615 | MANDT |
| ZOLLA | *T001 | LAND1 | T615 | LAND1 |
| ZOLLA | LFM1 | ZOLLA | T615 | ZOLLA |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/lfm1.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
