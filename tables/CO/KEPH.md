---
table_name: KEPH
module: CO
short_description: "Product Costing: Cost Components for Cost of Goods Mfd"
source_url: https://leanx.eu/en/sap/table/keph.html
scraped_date: 2026-07-27
field_count: 54
key_field_count: 14
fk_relationship_count: 0
---

# KEPH — Product Costing: Cost Components for Cost of Goods Mfd

## Overview
KEPH (Product Costing: Cost Components for Cost of Goods Mfd) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link KEPH to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT |  | CLNT | 3 | 0 | Client |
| BZOBJ | Y | CK_OBJ |  | CHAR | 1 | 0 | Reference Object |
| KALNR | Y | CK_KALNR |  | NUMC | 12 | 0 | Cost Estimate Number for Cost Est. w/o Qty Structure |
| KALKA | Y | CK_KALKA |  | CHAR | 2 | 0 | Costing Type |
| KADKY | Y | CK_KADKY |  | DATS | 8 | 0 | Costing Date (Key) |
| TVERS | Y | CK_TVERS |  | NUMC | 2 | 0 | Costing Version |
| BWVAR | Y | CK_BWVAR |  | CHAR | 3 | 0 | Valuation Variant in Costing |
| KKZMA | Y | CK_KKZMA |  | CHAR | 1 | 0 | Costs Entered Manually in Additive or Automatic Cost Est. |
| PATNR | Y | NKPRTN |  | NUMC | 6 | 0 | Partner number for costing |
| KEART | Y | KEART |  | CHAR | 1 | 0 | Type of Cost Component Split for Product Costing |
| LOSFX | Y | CK_LOSFIX |  | CHAR | 1 | 0 | Link Field for Currency Type |
| KKZST | Y | CK_STUFE |  | CHAR | 1 | 0 | Indicator Lower Level/Level |
| KKZMM | Y | KKZMM |  | CHAR | 1 | 0 | Costs Were Entered Manually in an Additive Cost Estimate |
| DIPA | Y | CK_DIPA |  | CHAR | 1 | 0 | Direct Partner Characteristic |
| KST001 |  | KSTEL |  | CURR | 13 | 2 | Cost Field |
| KST002 |  | KSTEL |  | CURR | 13 | 2 | Cost Field |
| KST003 |  | KSTEL |  | CURR | 13 | 2 | Cost Field |
| KST004 |  | KSTEL |  | CURR | 13 | 2 | Cost Field |
| KST005 |  | KSTEL |  | CURR | 13 | 2 | Cost Field |
| KST006 |  | KSTEL |  | CURR | 13 | 2 | Cost Field |
| KST007 |  | KSTEL |  | CURR | 13 | 2 | Cost Field |
| KST008 |  | KSTEL |  | CURR | 13 | 2 | Cost Field |
| KST009 |  | KSTEL |  | CURR | 13 | 2 | Cost Field |
| KST010 |  | KSTEL |  | CURR | 13 | 2 | Cost Field |
| KST011 |  | KSTEL |  | CURR | 13 | 2 | Cost Field |
| KST012 |  | KSTEL |  | CURR | 13 | 2 | Cost Field |
| KST013 |  | KSTEL |  | CURR | 13 | 2 | Cost Field |
| KST014 |  | KSTEL |  | CURR | 13 | 2 | Cost Field |
| KST015 |  | KSTEL |  | CURR | 13 | 2 | Cost Field |
| KST016 |  | KSTEL |  | CURR | 13 | 2 | Cost Field |
| KST017 |  | KSTEL |  | CURR | 13 | 2 | Cost Field |
| KST018 |  | KSTEL |  | CURR | 13 | 2 | Cost Field |
| KST019 |  | KSTEL |  | CURR | 13 | 2 | Cost Field |
| KST020 |  | KSTEL |  | CURR | 13 | 2 | Cost Field |
| KST021 |  | KSTEL |  | CURR | 13 | 2 | Cost Field |
| KST022 |  | KSTEL |  | CURR | 13 | 2 | Cost Field |
| KST023 |  | KSTEL |  | CURR | 13 | 2 | Cost Field |
| KST024 |  | KSTEL |  | CURR | 13 | 2 | Cost Field |
| KST025 |  | KSTEL |  | CURR | 13 | 2 | Cost Field |
| KST026 |  | KSTEL |  | CURR | 13 | 2 | Cost Field |
| KST027 |  | KSTEL |  | CURR | 13 | 2 | Cost Field |
| KST028 |  | KSTEL |  | CURR | 13 | 2 | Cost Field |
| KST029 |  | KSTEL |  | CURR | 13 | 2 | Cost Field |
| KST030 |  | KSTEL |  | CURR | 13 | 2 | Cost Field |
| KST031 |  | KSTEL |  | CURR | 13 | 2 | Cost Field |
| KST032 |  | KSTEL |  | CURR | 13 | 2 | Cost Field |
| KST033 |  | KSTEL |  | CURR | 13 | 2 | Cost Field |
| KST034 |  | KSTEL |  | CURR | 13 | 2 | Cost Field |
| KST035 |  | KSTEL |  | CURR | 13 | 2 | Cost Field |
| KST036 |  | KSTEL |  | CURR | 13 | 2 | Cost Field |
| KST037 |  | KSTEL |  | CURR | 13 | 2 | Cost Field |
| KST038 |  | KSTEL |  | CURR | 13 | 2 | Cost Field |
| KST039 |  | KSTEL |  | CURR | 13 | 2 | Cost Field |
| KST040 |  | KSTEL |  | CURR | 13 | 2 | Cost Field |

## Foreign Key Relationships

No foreign key relationships documented on the source page.

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/keph.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
