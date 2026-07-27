---
table_name: BNKA
module: FI
short_description: "Bank master record"
source_url: https://leanx.eu/en/sap/table/bnka.html
scraped_date: 2026-07-27
field_count: 21
key_field_count: 3
fk_relationship_count: 6
---

# BNKA — Bank master record

## Overview
BNKA (Bank master record) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link BNKA to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| BANKS | Y | BANKS | T005 | CHAR | 3 | 0 | Bank country key |
| BANKL | Y | BANKK |  | CHAR | 15 | 0 | Bank Keys |
| ERDAT |  | ERDAT_BF |  | DATS | 8 | 0 | Date on which the record was created |
| ERNAM |  | ERNAM_BF |  | CHAR | 12 | 0 | Name of person who created the object |
| BANKA |  | BANKA |  | CHAR | 60 | 0 | Name of bank |
| PROVZ |  | REGIO | T005S | CHAR | 3 | 0 | Region (State, Province, County) |
| STRAS |  | STRAS_GP |  | CHAR | 35 | 0 | House number and street |
| ORT01 |  | ORT01_GP |  | CHAR | 35 | 0 | City |
| SWIFT |  | SWIFT |  | CHAR | 11 | 0 | SWIFT/BIC for International Payments |
| BGRUP |  | BGRUP |  | CHAR | 2 | 0 | Bank group (bank network) |
| XPGRO |  | XPGRO |  | CHAR | 1 | 0 | Post Office Bank Current Account |
| LOEVM |  | LOEVM |  | CHAR | 1 | 0 | Deletion Indicator |
| BNKLZ |  | BANKL |  | CHAR | 15 | 0 | Bank number |
| PSKTO |  | PSKTO_CH |  | CHAR | 16 | 0 | Post office bank current account number |
| ADRNR |  | AD_ADDRNUM |  | CHAR | 10 | 0 | Address number |
| BRNCH |  | BRNCH |  | CHAR | 40 | 0 | Bank Branch |
| CHKME |  | CHECKMETH |  | CHAR | 4 | 0 | Check digit calculation method |
| VERS |  | VERS_BF |  | CHAR | 3 | 0 | Format of File with Bank Data |
| BICKY |  | PRQ_BICKY |  | CHAR | 12 | 0 | Key of a BIC+ data record (Swift) |
| RCCODE |  | PRQ_RCC |  | CHAR | 15 | 0 | Routing control code |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| BANKS | BNKA | MANDT | T005 | MANDT |
| BANKS | BNKA | BANKS | T005 | LAND1 |
| MANDT | BNKA | MANDT | T000 | MANDT |
| PROVZ | BNKA | MANDT | T005S | MANDT |
| PROVZ | BNKA | BANKS | T005S | LAND1 |
| PROVZ | BNKA | PROVZ | T005S | BLAND |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/bnka.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
