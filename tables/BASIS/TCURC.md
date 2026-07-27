---
table_name: TCURC
module: BASIS
short_description: "Currency Codes"
source_url: https://leanx.eu/en/sap/table/tcurc.html
scraped_date: 2026-07-27
field_count: 6
key_field_count: 2
fk_relationship_count: 0
---

# TCURC — Currency Codes

## Overview
TCURC (Currency Codes) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link TCURC to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT |  | CLNT | 3 | 0 | Client |
| WAERS | Y | WAERS_CURC |  | CUKY | 5 | 0 | Currency Key |
| ISOCD |  | ISOCD |  | CHAR | 3 | 0 | ISO currency code |
| ALTWR |  | ALTWR |  | CHAR | 3 | 0 | Alternative key for currencies |
| GDATU |  | DATUM_CURC |  | DATS | 8 | 0 | Date until which the currency is valid |
| XPRIMARY |  | XPRIMARY |  | CHAR | 1 | 0 | Primary SAP Currency Code for ISO Code |

## Foreign Key Relationships

No foreign key relationships documented on the source page.

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/tcurc.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
