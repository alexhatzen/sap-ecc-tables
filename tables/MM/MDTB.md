---
table_name: MDTB
module: MM
short_description: "MRP Table"
source_url: https://leanx.eu/en/sap/table/mdtb.html
scraped_date: 2026-07-27
field_count: 60
key_field_count: 3
fk_relationship_count: 15
---

# MDTB — MRP Table

## Overview
MDTB (MRP Table) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link MDTB to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT |  | CLNT | 3 | 0 | Client |
| DTNUM | Y | DTNUM |  | NUMC | 10 | 0 | Number of material requirements planning table |
| DTPOS | Y | DTPOS |  | NUMC | 6 | 0 | Item number of MRP list |
| PLAKZ |  | PLAKZ |  | CHAR | 1 | 0 | Indicator for planning segment |
| PLANR |  | PLANR |  | CHAR | 20 | 0 | Planning segment number |
| DAT00 |  | DAT00 |  | DATS | 8 | 0 | Receipt/Requirements date |
| SORT1 |  | SORT1 |  | CHAR | 1 | 0 | Sort indicator 01 |
| SORT2 |  | SORT2 |  | CHAR | 2 | 0 | Sort indicator 02 |
| DELKZ |  | DELKZ |  | CHAR | 2 | 0 | MRP element |
| VSTAT |  | VSTAT_D |  | CHAR | 1 | 0 | Processing Status |
| VRFKZ |  | VRFKZ |  | CHAR | 1 | 0 | Availability indicator |
| PLUMI |  | PLUMI |  | CHAR | 1 | 0 | Receipt/issue indicator |
| MNG01 |  | MNG01 |  | QUAN | 13 | 3 | Quantity received or quantity required |
| MNG02 |  | MNG02 |  | QUAN | 13 | 3 | Variable scrap quantity |
| MNG03 |  | MNG03 |  | QUAN | 13 | 3 | Shortage Quantity |
| DAT01 |  | DAT01 |  | DATS | 8 | 0 | Delivery/order finish date |
| DAT02 |  | DAT02 |  | DATS | 8 | 0 | Start/release date |
| DAT03 |  | DAT03 |  | DATS | 8 | 0 | Opening date |
| PERKZ |  | PERKZ |  | CHAR | 1 | 0 | Period Indicator |
| PRPER |  | PRPER |  | NUMC | 6 | 0 | Forecast period |
| WEBAZ |  | WEBAZ |  | DEC | 3 | 0 | Goods Receipt Processing Time in Days |
| FIX01 |  | FIX01 |  | CHAR | 1 | 0 | Indicator: fixeing lot size in planned order |
| FIX02 |  | FIX02 |  | CHAR | 1 | 0 | Indicator: fixing explosion in planned order |
| BAART |  | BAART |  | CHAR | 4 | 0 | P.O./Order type |
| BESKZ |  | BESKZ |  | CHAR | 1 | 0 | Procurement Type |
| SOBES |  | SOBES |  | CHAR | 1 | 0 | Special procurement type |
| UMSKZ |  | UMSKZ | T074U | CHAR | 1 | 0 | Special G/L Indicator |
| PLART |  | PLART |  | CHAR | 1 | 0 | Planning type |
| AUSSL |  | AUSSL | T458A | CHAR | 2 | 0 | Exception message key |
| WRK02 |  | WRK02 | T001W | CHAR | 4 | 0 | Planning/production plant |
| LGORT |  | LGORT_D |  | CHAR | 4 | 0 | Storage Location |
| DELNR |  | DELNR |  | CHAR | 10 | 0 | MRP element number |
| DELPS |  | DELPS |  | NUMC | 6 | 0 | MRP element item |
| DELET |  | DELET |  | NUMC | 4 | 0 | Schedule Line Number MRP Element |
| AUFVR |  | AUFVR |  | CHAR | 10 | 0 | Source number for order |
| POSVR |  | POSVR |  | NUMC | 6 | 0 | Source item number |
| EINVR |  | EINVR |  | NUMC | 4 | 0 | Source schedule line number |
| UKZ01 |  | UKZ01 |  | CHAR | 1 | 0 | Indicator: MRP element can be brought forward |
| UMDAT |  | UMDAT |  | DATS | 8 | 0 | Rescheduling date |
| DEL12 |  | DEL12 |  | CHAR | 12 | 0 | MRP element number |
| BAUGR |  | BAUGR | MARA | CHAR | 18 | 0 | Material number of higher-level assembly |
| DELVR |  | DELKZ |  | CHAR | 2 | 0 | MRP element |
| VERSB |  | VERSB |  | CHAR | 2 | 0 | Version number for independent requirements |
| OLDSL |  | OLDSL | T458A | CHAR | 2 | 0 | Key of the second exception message |
| RDMNG |  | RDMNG |  | QUAN | 13 | 3 | Excess stock quantity |
| PLAAB |  | PLAAB |  | NUMC | 2 | 0 | Material requirements planning segment |
| TAG00 |  | TAG00 |  | NUMC | 2 | 0 | Daily shift (sort indicator 0) |
| ABEKZ |  | ABEKZ |  | CHAR | 1 | 0 | Exception indicator |
| MDFST |  | MDFST |  | CHAR | 1 | 0 | Production order status: internal ind. for MRP |
| MDMNG |  | MDMNG |  | QUAN | 13 | 3 | MRP: quantity field (stock in transit, receipt qty, ...) |
| VERID |  | VERID |  | CHAR | 4 | 0 | Production Version |
| WRK01 |  | PLWRK |  | CHAR | 4 | 0 | Planning Plant |
| SERNR |  | SERNR |  | CHAR | 8 | 0 | BOM explosion number |
| REVLV |  | REVLV |  | CHAR | 2 | 0 | Revision Level |
| DBSKZ |  | DBSKZ |  | CHAR | 1 | 0 | Direct procurement indicator |
| EXTNL |  | EXTNL |  | CHAR | 1 | 0 | Indicator for External Procurement |
| ADINF |  | MD_ADINF |  | CHAR | 4 | 0 | Field for Additional Information |
| RESLO |  | RESLO |  | CHAR | 4 | 0 | Issuing Storage Location for Stock Transport Order |
| PRIO_URG |  | PRIO_URG | PURG | NUMC | 2 | 0 | Requirement Urgency |
| PRIO_REQ |  | PRIO_REQ | PREQ | NUMC | 3 | 0 | Requirement Priority |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| AUSSL | MDTB | MANDT | T458A | MANDT |
| AUSSL | MDTB | AUSSL | T458A | AUSSL |
| BAUGR | MDTB | MANDT | MARA | MANDT |
| BAUGR | MDTB | BAUGR | MARA | MATNR |
| OLDSL | MDTB | MANDT | T458A | MANDT |
| OLDSL | MDTB | OLDSL | T458A | AUSSL |
| PRIO_REQ | MDTB | MANDT | PREQ | MANDT |
| PRIO_REQ | MDTB | PRIO_REQ | PREQ | PRIO_REQ |
| PRIO_URG | MDTB | MANDT | PURG | MANDT |
| PRIO_URG | MDTB | PRIO_URG | PURG | PRIO_URG |
| UMSKZ | SYST | MANDT | T074U | MANDT |
| UMSKZ | T074U | KOART | T074U | KOART |
| UMSKZ | MDTB | UMSKZ | T074U | UMSKZ |
| WRK02 | MDTB | MANDT | T001W | MANDT |
| WRK02 | MDTB | WRK02 | T001W | WERKS |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/mdtb.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
