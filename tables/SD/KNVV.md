---
table_name: KNVV
module: SD
short_description: "Customer Master Sales Data"
source_url: https://leanx.eu/en/sap/table/knvv.html
scraped_date: 2026-07-27
field_count: 97
key_field_count: 5
fk_relationship_count: 88
---

# KNVV — Customer Master Sales Data

## Overview
KNVV (Customer Master Sales Data) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link KNVV to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| KUNNR | Y | KUNNR | KNA1 | CHAR | 10 | 0 | Customer Number |
| VKORG | Y | VKORG | TVKO | CHAR | 4 | 0 | Sales Organization |
| VTWEG | Y | VTWEG | TVTW | CHAR | 2 | 0 | Distribution Channel |
| SPART | Y | SPART | TSPA | CHAR | 2 | 0 | Division |
| ERNAM |  | ERNAM |  | CHAR | 12 | 0 | Name of Person who Created the Object |
| ERDAT |  | ERDAT |  | DATS | 8 | 0 | Date on Which Record Was Created |
| BEGRU |  | BEGRU |  | CHAR | 4 | 0 | Authorization Group |
| LOEVM |  | LOEVM_V |  | CHAR | 1 | 0 | Deletion flag for customer (sales level) |
| VERSG |  | STGKU | TVSD | CHAR | 1 | 0 | Customer Statistics Group |
| AUFSD |  | AUFSD_V | TVAST | CHAR | 2 | 0 | Customer order block (sales area) |
| KALKS |  | KALKS | TVKD | CHAR | 1 | 0 | Pricing procedure assigned to this customer |
| KDGRP |  | KDGRP | T151 | CHAR | 2 | 0 | Customer group |
| BZIRK |  | BZIRK | T171 | CHAR | 6 | 0 | Sales district |
| KONDA |  | KONDA | T188 | CHAR | 2 | 0 | Price group (customer) |
| PLTYP |  | PLTYP | T189 | CHAR | 2 | 0 | Price list type |
| AWAHR |  | AWAHR |  | NUMC | 3 | 0 | Order probability of the item |
| INCO1 |  | INCO1 | TINC | CHAR | 3 | 0 | Incoterms (Part 1) |
| INCO2 |  | INCO2 |  | CHAR | 28 | 0 | Incoterms (Part 2) |
| LIFSD |  | LIFSD_V | TVLS | CHAR | 2 | 0 | Customer delivery block (sales area) |
| AUTLF |  | AUTLF |  | CHAR | 1 | 0 | Complete delivery defined for each sales order? |
| ANTLF |  | ANTLF |  | DEC | 1 | 0 | Maximum Number of Partial Deliveries Allowed Per Item |
| KZTLF |  | KZTLF |  | CHAR | 1 | 0 | Partial delivery at item level |
| KZAZU |  | KZAZU_D |  | CHAR | 1 | 0 | Order Combination Indicator |
| CHSPL |  | CHSPL |  | CHAR | 1 | 0 | Batch split allowed |
| LPRIO |  | LPRIO | TPRIO | NUMC | 2 | 0 | Delivery Priority |
| EIKTO |  | EIKTO |  | CHAR | 12 | 0 | Shipper's (Our) Account Number at the Customer or Vendor |
| VSBED |  | VSBED | TVSB | CHAR | 2 | 0 | Shipping Conditions |
| FAKSD |  | FAKSD_V | TVFS | CHAR | 2 | 0 | Billing block for customer (sales and distribution) |
| MRNKZ |  | MRNKZ |  | CHAR | 1 | 0 | Manual invoice maintenance |
| PERFK |  | PERFK | TFACD | CHAR | 2 | 0 | Invoice dates (calendar identification) |
| PERRL |  | PERRL | TFACD | CHAR | 2 | 0 | Invoice list schedule (calendar identification) |
| KVAKZ |  | KVAKZ |  | CHAR | 1 | 0 | Cost estimate indicator (inactive) |
| KVAWT |  | KVAWT |  | CURR | 13 | 2 | Value limit for cost estimate (inactive) |
| WAERS |  | WAERS_V02D | TCURC | CUKY | 5 | 0 | Currency |
| KLABC |  | KLABC |  | CHAR | 2 | 0 | Customer classification (ABC analysis) |
| KTGRD |  | KTGRD | TVKT | CHAR | 2 | 0 | Account assignment group for this customer |
| ZTERM |  | DZTERM |  | CHAR | 4 | 0 | Terms of Payment Key |
| VWERK |  | DWERK_EXT | TVKWZ | CHAR | 4 | 0 | Delivering Plant (Own or External) |
| VKGRP |  | VKGRP | TVBVK | CHAR | 3 | 0 | Sales Group |
| VKBUR |  | VKBUR | TVBUR | CHAR | 4 | 0 | Sales Office |
| VSORT |  | VSORT | VBUK | CHAR | 10 | 0 | Item proposal |
| KVGR1 |  | KVGR1 | TVV1 | CHAR | 3 | 0 | Customer group 1 |
| KVGR2 |  | KVGR2 | TVV2 | CHAR | 3 | 0 | Customer group 2 |
| KVGR3 |  | KVGR3 | TVV3 | CHAR | 3 | 0 | Customer group 3 |
| KVGR4 |  | KVGR4 | TVV4 | CHAR | 3 | 0 | Customer group 4 |
| KVGR5 |  | KVGR5 | TVV5 | CHAR | 3 | 0 | Customer group 5 |
| BOKRE |  | BOKRE |  | CHAR | 1 | 0 | Indicator: Customer Is Rebate-Relevant |
| BOIDT |  | BOIDT |  | DATS | 8 | 0 | Start of validity per.for the rebate index for the customer |
| KURST |  | KURST | TCURV | CHAR | 4 | 0 | Exchange Rate Type |
| PRFRE |  | PRFRE |  | CHAR | 1 | 0 | Relevant for price determination ID |
| PRAT1 |  | KUAT1 |  | CHAR | 1 | 0 | ID for product attribute 1 |
| PRAT2 |  | KUAT2 |  | CHAR | 1 | 0 | ID for product attribute 2 |
| PRAT3 |  | KUAT3 |  | CHAR | 1 | 0 | ID for product attribute 3 |
| PRAT4 |  | KUAT4 |  | CHAR | 1 | 0 | ID for product attribute 4 |
| PRAT5 |  | KUAT5 |  | CHAR | 1 | 0 | ID for product attribute 5 |
| PRAT6 |  | KUAT6 |  | CHAR | 1 | 0 | ID for product attribute 6 |
| PRAT7 |  | KUAT7 |  | CHAR | 1 | 0 | ID for product attribute 7 |
| PRAT8 |  | KUAT8 |  | CHAR | 1 | 0 | ID for product attribute 8 |
| PRAT9 |  | KUAT9 |  | CHAR | 1 | 0 | ID for product attribute 9 |
| PRATA |  | KUATA |  | CHAR | 1 | 0 | ID for product attribute 10 |
| KABSS |  | KABSSCH_CM | T691P | CHAR | 4 | 0 | Customer payment guarantee procedure |
| KKBER |  | KKBER | T014 | CHAR | 4 | 0 | Credit control area |
| CASSD |  | CASSD_V |  | CHAR | 2 | 0 | Sales block for customer (sales area) |
| RDOFF |  | RDOFF |  | CHAR | 1 | 0 | Switch off rounding? |
| AGREL |  | AGREL |  | CHAR | 1 | 0 | Indicator: Relevant for agency business |
| MEGRU |  | MEGRU | TWMEG | CHAR | 4 | 0 | Unit of Measure Group |
| UEBTO |  | UEBTO |  | DEC | 3 | 1 | Overdelivery Tolerance Limit |
| UNTTO |  | UNTTO |  | DEC | 3 | 1 | Underdelivery Tolerance Limit |
| UEBTK |  | UEBTK_V |  | CHAR | 1 | 0 | Unlimited overdelivery allowed |
| PVKSM |  | PVKSM | TPVD | CHAR | 2 | 0 | Customer procedure for product proposal |
| PODKZ |  | PODKZ |  | CHAR | 1 | 0 | Relevant for POD processing |
| PODTG |  | PODTG |  | DEC | 11 | 0 | Timeframe for Confirmation of POD |
| BLIND |  | BLIND_SD |  | CHAR | 1 | 0 | Index Structure Active for Subsequent Settlement (in AB) |
| CARRIER_NOTIF |  | /SPE/CARRIER_NOTIF |  | CHAR | 1 | 0 | Carrier is to be notified |
| /BEV1/EMLGPFAND |  | /BEV1/EMGPFAND |  | CHAR | 1 | 0 | Deposit on Empties |
| /BEV1/EMLGFORTS |  | /BEV1/EMGFORTS |  | CHAR | 1 | 0 | Indicator for Empties Update |
| /XLSO/CUST_DIS |  | KBETR_KOND |  | CURR | 11 | 2 | Rate (condition amount or percentage) where no scale exists |
| /XLSO/COMP_NAME |  | NAME1_GP |  | CHAR | 35 | 0 | Name 1 |
| /XLSO/INDUSTRY |  | BRSCH |  | CHAR | 4 | 0 | Industry key |
| /XLSO/H_NUMBER |  | AD_HSNM1 |  | CHAR | 10 | 0 | House Number |
| /XLSO/STREET |  | AD_STREET |  | CHAR | 60 | 0 | Street |
| /XLSO/POST_CODE |  | PSTLZ |  | CHAR | 10 | 0 | Postal Code |
| /XLSO/CITY |  | ORT01_GP |  | CHAR | 35 | 0 | City |
| /XLSO/REGION |  | REGIO |  | CHAR | 3 | 0 | Region (State, Province, County) |
| /XLSO/COUNTRY |  | LAND1_GP |  | CHAR | 3 | 0 | Country Key |
| /XLSO/INACTIVE |  | CHAR1 |  | CHAR | 1 | 0 | Single-Character Indicator |
| OIC_MOT |  | OIC_MOT | TVTR | CHAR | 2 | 0 | IS-OIL MAP external details mode of transport |
| OILASTOR |  | OID_LASTOR |  | CHAR | 10 | 0 | Last order number |
| OIC_HOBIND |  | OIC_HOBIND |  | CHAR | 1 | 0 | Head office / branch indicator |
| OIABTNR |  | ABTNR_PA | TSAB | CHAR | 4 | 0 | Contact person department |
| OIPAFKT |  | PAFKT | TPFK | CHAR | 2 | 0 | Contact person function |
| OIGROUPNAM |  | OIG_CCG | TOIGBC | CHAR | 8 | 0 | TD:customer compatibility group |
| OIHANTYP |  | OIH_HANTYP | OIH5 | CHAR | 2 | 0 | Excise Duty Handling Type |
| OIINEX |  | OIH_INEX | OIH16 | CHAR | 2 | 0 | Code for internal or external excise duty rate determination |
| OIPFLIC |  | OIH_PFLIC | TPAR | CHAR | 2 | 0 | IS-OIL partner function for tax exemption license |
| OIHCGROUP |  | OIH_J1B_CTXGR | OIH2C_J1B | CHAR | 4 | 0 | Customer tax group |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| AUFSD | KNVV | MANDT | TVAST | MANDT |
| AUFSD | SYST | LANGU | TVAST | SPRAS |
| AUFSD | KNVV | AUFSD | TVAST | AUFSP |
| BZIRK | KNVV | MANDT | T171 | MANDT |
| BZIRK | KNVV | BZIRK | T171 | BZIRK |
| FAKSD | KNVV | MANDT | TVFS | MANDT |
| FAKSD | KNVV | FAKSD | TVFS | FAKSP |
| INCO1 | KNVV | MANDT | TINC | MANDT |
| INCO1 | KNVV | INCO1 | TINC | INCO1 |
| KABSS | KNVV | MANDT | T691P | MANDT |
| KABSS | KNVV | KABSS | T691P | KABSS |
| KALKS | KNVV | KALKS | TVKD | KALKS |
| KALKS | KNVV | MANDT | TVKD | MANDT |
| KDGRP | KNVV | MANDT | T151 | MANDT |
| KDGRP | KNVV | KDGRP | T151 | KDGRP |
| KKBER | KNVV | MANDT | T014 | MANDT |
| KKBER | KNVV | KKBER | T014 | KKBER |
| KONDA | KNVV | KONDA | T188 | KONDA |
| KONDA | KNVV | MANDT | T188 | MANDT |
| KTGRD | KNVV | MANDT | TVKT | MANDT |
| KTGRD | KNVV | KTGRD | TVKT | KTGRD |
| KUNNR | KNVV | MANDT | KNA1 | MANDT |
| KUNNR | KNVV | KUNNR | KNA1 | KUNNR |
| KURST | KNVV | MANDT | TCURV | MANDT |
| KURST | KNVV | KURST | TCURV | KURST |
| KVGR1 | KNVV | MANDT | TVV1 | MANDT |
| KVGR1 | KNVV | KVGR1 | TVV1 | KVGR1 |
| KVGR2 | KNVV | MANDT | TVV2 | MANDT |
| KVGR2 | KNVV | KVGR2 | TVV2 | KVGR2 |
| KVGR3 | KNVV | MANDT | TVV3 | MANDT |
| KVGR3 | KNVV | KVGR3 | TVV3 | KVGR3 |
| KVGR4 | KNVV | KVGR4 | TVV4 | KVGR4 |
| KVGR4 | KNVV | MANDT | TVV4 | MANDT |
| KVGR5 | KNVV | MANDT | TVV5 | MANDT |
| KVGR5 | KNVV | KVGR5 | TVV5 | KVGR5 |
| LIFSD | KNVV | LIFSD | TVLS | LIFSP |
| LIFSD | KNVV | MANDT | TVLS | MANDT |
| LPRIO | KNVV | MANDT | TPRIO | MANDT |
| LPRIO | KNVV | LPRIO | TPRIO | LPRIO |
| MANDT | KNVV | MANDT | T000 | MANDT |
| MEGRU | KNVV | MANDT | TWMEG | MANDT |
| MEGRU | KNVV | MEGRU | TWMEG | MEGRU |
| MEGRU | * |  | TWMEG | MEINS |
| OIABTNR | T000 | MANDT | TSAB | MANDT |
| OIABTNR | KNVV | OIABTNR | TSAB | ABTNR |
| OIC_MOT | KNVV | OIC_MOT | TVTR | VKTRA |
| OIC_MOT | T000 | MANDT | TVTR | MANDT |
| OIGROUPNAM | KNVV | MANDT | TOIGBC | CLIENT |
| OIGROUPNAM | KNVV | OIGROUPNAM | TOIGBC | GROUPNAME |
| OIHANTYP | KNVV | MANDT | OIH5 | MANDT |
| OIHANTYP | KNVV | OIHANTYP | OIH5 | HANTYP |
| OIHCGROUP | SYST | MANDT | OIH2C_J1B | MANDT |
| OIHCGROUP | KNVV | OIHCGROUP | OIH2C_J1B | OIHCTXGR |
| OIINEX | T001 | MANDT | OIH16 | MANDT |
| OIINEX | KNVV | OIINEX | OIH16 | INEX |
| OIPAFKT | T000 | KNVV | TPFK | MANDT |
| OIPAFKT | KNVV | OIPAFKT | TPFK | PAFKT |
| OIPFLIC | KNVV | OIPFLIC | TPAR | PARVW |
| OIPFLIC | SYST | MANDT | TPAR | MANDT |
| PERFK | KNVV | PERFK | TFACD | IDENT |
| PERRL | KNVV | PERRL | TFACD | IDENT |
| PLTYP | KNVV | MANDT | T189 | MANDT |
| PLTYP | KNVV | PLTYP | T189 | PLTYP |
| PVKSM | KNVV | PVKSM | TPVD | PVKSM |
| PVKSM | KNVV | MANDT | TPVD | MANDT |
| SPART | KNVV | MANDT | TSPA | MANDT |
| SPART | KNVV | SPART | TSPA | SPART |
| VERSG | KNVV | MANDT | TVSD | MANDT |
| VERSG | KNVV | VERSG | TVSD | STGKU |
| VKBUR | KNVV | MANDT | TVBUR | MANDT |
| VKBUR | KNVV | VKBUR | TVBUR | VKBUR |
| VKGRP | KNVV | MANDT | TVBVK | MANDT |
| VKGRP | KNVV | VKBUR | TVBVK | VKBUR |
| VKGRP | KNVV | VKGRP | TVBVK | VKGRP |
| VKORG | KNVV | MANDT | TVKO | MANDT |
| VKORG | KNVV | VKORG | TVKO | VKORG |
| VSBED | KNVV | MANDT | TVSB | MANDT |
| VSBED | KNVV | VSBED | TVSB | VSBED |
| VSORT | KNVV | MANDT | VBUK | MANDT |
| VSORT | KNVV | VSORT | VBUK | VBELN |
| VTWEG | KNVV | MANDT | TVTW | MANDT |
| VTWEG | KNVV | VTWEG | TVTW | VTWEG |
| VWERK | KNVV | MANDT | TVKWZ | MANDT |
| VWERK | KNVV | VKORG | TVKWZ | VKORG |
| VWERK | KNVV | VTWEG | TVKWZ | VTWEG |
| VWERK | KNVV | VWERK | TVKWZ | WERKS |
| WAERS | KNVV | WAERS | TCURC | WAERS |
| WAERS | KNVV | MANDT | TCURC | MANDT |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/knvv.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
