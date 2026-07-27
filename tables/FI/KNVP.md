---
table_name: KNVP
module: FI
short_description: "Customer Master Partner Functions"
source_url: https://leanx.eu/en/sap/table/knvp.html
scraped_date: 2026-07-27
field_count: 14
key_field_count: 7
fk_relationship_count: 15
---

# KNVP — Customer Master Partner Functions

## Overview
KNVP (Customer Master Partner Functions) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link KNVP to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| KUNNR | Y | KUNNR | KNA1 | CHAR | 10 | 0 | Customer Number |
| VKORG | Y | VKORG | TVKO | CHAR | 4 | 0 | Sales Organization |
| VTWEG | Y | VTWEG | TVTW | CHAR | 2 | 0 | Distribution Channel |
| SPART | Y | SPART | TSPA | CHAR | 2 | 0 | Division |
| PARVW | Y | PARVW | TPAR | CHAR | 2 | 0 | Partner Function |
| PARZA | Y | PARZA |  | NUMC | 3 | 0 | Partner counter |
| KUNN2 |  | KUNN2 | KNA1 | CHAR | 10 | 0 | Customer number of business partner |
| LIFNR |  | LIFNR | LFA1 | CHAR | 10 | 0 | Account Number of Vendor or Creditor |
| PERNR |  | PERNR_D |  | NUMC | 8 | 0 | Personnel Number |
| PARNR |  | PARNR |  | NUMC | 10 | 0 | Number of contact person |
| KNREF |  | KNREF |  | CHAR | 30 | 0 | Customer description of partner (plant, storage location) |
| DEFPA |  | DEFPA |  | CHAR | 1 | 0 | Default Partner |
| EFFECTIVE_DATE |  | DATS |  | DATS | 8 | 0 | Field of type DATS |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| KUNN2 | KNVP | MANDT | KNA1 | MANDT |
| KUNN2 | KNVP | KUNN2 | KNA1 | KUNNR |
| KUNNR | KNVP | MANDT | KNA1 | MANDT |
| KUNNR | KNVP | KUNNR | KNA1 | KUNNR |
| LIFNR | KNVP | MANDT | LFA1 | MANDT |
| LIFNR | KNVP | LIFNR | LFA1 | LIFNR |
| MANDT | KNVP | MANDT | T000 | MANDT |
| PARVW | KNVP | MANDT | TPAR | MANDT |
| PARVW | KNVP | PARVW | TPAR | PARVW |
| SPART | KNVP | MANDT | TSPA | MANDT |
| SPART | KNVP | SPART | TSPA | SPART |
| VKORG | KNVP | MANDT | TVKO | MANDT |
| VKORG | KNVP | VKORG | TVKO | VKORG |
| VTWEG | KNVP | MANDT | TVTW | MANDT |
| VTWEG | KNVP | VTWEG | TVTW | VTWEG |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/knvp.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
