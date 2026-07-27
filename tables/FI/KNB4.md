---
table_name: KNB4
module: FI
short_description: "Customer Payment History"
source_url: https://leanx.eu/en/sap/table/knb4.html
scraped_date: 2026-07-27
field_count: 116
key_field_count: 3
fk_relationship_count: 5
---

# KNB4 — Customer Payment History

## Overview
KNB4 (Customer Payment History) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link KNB4 to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| KUNNR | Y | KUNNR | KNA1 | CHAR | 10 | 0 | Customer Number |
| BUKRS | Y | BUKRS | T001 | CHAR | 4 | 0 | Company Code |
| AUFZD |  | AUFZD |  | DATS | 8 | 0 | Date as from when the payment history was recorded |
| JAH01 |  | KALJAHR |  | NUMC | 4 | 0 | Calendar Year |
| MON01 |  | KMONA_FI |  | NUMC | 2 | 0 | Calendar Month |
| AGS01 |  | AGSXX |  | CURR | 15 | 2 | Gross Total of Cleared Items without Cash Discount Loss |
| VZS01 |  | VZSXX |  | DEC | 3 | 0 | Average arrears with cash discount payments |
| AGN01 |  | AGNXX |  | CURR | 15 | 2 | Gross Total of Cleared Items with Cash Discount Not Taken |
| VZN01 |  | VZNXX |  | DEC | 3 | 0 | Average arrears with payments without cash discount taken |
| ANZ01 |  | ANZXX |  | DEC | 3 | 0 | Number of Incoming Payments during the Period |
| JAH02 |  | KALJAHR |  | NUMC | 4 | 0 | Calendar Year |
| MON02 |  | KMONA_FI |  | NUMC | 2 | 0 | Calendar Month |
| AGS02 |  | AGSXX |  | CURR | 15 | 2 | Gross Total of Cleared Items without Cash Discount Loss |
| VZS02 |  | VZSXX |  | DEC | 3 | 0 | Average arrears with cash discount payments |
| AGN02 |  | AGNXX |  | CURR | 15 | 2 | Gross Total of Cleared Items with Cash Discount Not Taken |
| VZN02 |  | VZNXX |  | DEC | 3 | 0 | Average arrears with payments without cash discount taken |
| ANZ02 |  | ANZXX |  | DEC | 3 | 0 | Number of Incoming Payments during the Period |
| JAH03 |  | KALJAHR |  | NUMC | 4 | 0 | Calendar Year |
| MON03 |  | KMONA_FI |  | NUMC | 2 | 0 | Calendar Month |
| AGS03 |  | AGSXX |  | CURR | 15 | 2 | Gross Total of Cleared Items without Cash Discount Loss |
| VZS03 |  | VZSXX |  | DEC | 3 | 0 | Average arrears with cash discount payments |
| AGN03 |  | AGNXX |  | CURR | 15 | 2 | Gross Total of Cleared Items with Cash Discount Not Taken |
| VZN03 |  | VZNXX |  | DEC | 3 | 0 | Average arrears with payments without cash discount taken |
| ANZ03 |  | ANZXX |  | DEC | 3 | 0 | Number of Incoming Payments during the Period |
| JAH04 |  | KALJAHR |  | NUMC | 4 | 0 | Calendar Year |
| MON04 |  | KMONA_FI |  | NUMC | 2 | 0 | Calendar Month |
| AGS04 |  | AGSXX |  | CURR | 15 | 2 | Gross Total of Cleared Items without Cash Discount Loss |
| VZS04 |  | VZSXX |  | DEC | 3 | 0 | Average arrears with cash discount payments |
| AGN04 |  | AGNXX |  | CURR | 15 | 2 | Gross Total of Cleared Items with Cash Discount Not Taken |
| VZN04 |  | VZNXX |  | DEC | 3 | 0 | Average arrears with payments without cash discount taken |
| ANZ04 |  | ANZXX |  | DEC | 3 | 0 | Number of Incoming Payments during the Period |
| JAH05 |  | KALJAHR |  | NUMC | 4 | 0 | Calendar Year |
| MON05 |  | KMONA_FI |  | NUMC | 2 | 0 | Calendar Month |
| AGS05 |  | AGSXX |  | CURR | 15 | 2 | Gross Total of Cleared Items without Cash Discount Loss |
| VZS05 |  | VZSXX |  | DEC | 3 | 0 | Average arrears with cash discount payments |
| AGN05 |  | AGNXX |  | CURR | 15 | 2 | Gross Total of Cleared Items with Cash Discount Not Taken |
| VZN05 |  | VZNXX |  | DEC | 3 | 0 | Average arrears with payments without cash discount taken |
| ANZ05 |  | ANZXX |  | DEC | 3 | 0 | Number of Incoming Payments during the Period |
| JAH06 |  | KALJAHR |  | NUMC | 4 | 0 | Calendar Year |
| MON06 |  | KMONA_FI |  | NUMC | 2 | 0 | Calendar Month |
| AGS06 |  | AGSXX |  | CURR | 15 | 2 | Gross Total of Cleared Items without Cash Discount Loss |
| VZS06 |  | VZSXX |  | DEC | 3 | 0 | Average arrears with cash discount payments |
| AGN06 |  | AGNXX |  | CURR | 15 | 2 | Gross Total of Cleared Items with Cash Discount Not Taken |
| VZN06 |  | VZNXX |  | DEC | 3 | 0 | Average arrears with payments without cash discount taken |
| ANZ06 |  | ANZXX |  | DEC | 3 | 0 | Number of Incoming Payments during the Period |
| JAH07 |  | KALJAHR |  | NUMC | 4 | 0 | Calendar Year |
| MON07 |  | KMONA_FI |  | NUMC | 2 | 0 | Calendar Month |
| AGS07 |  | AGSXX |  | CURR | 15 | 2 | Gross Total of Cleared Items without Cash Discount Loss |
| VZS07 |  | VZSXX |  | DEC | 3 | 0 | Average arrears with cash discount payments |
| AGN07 |  | AGNXX |  | CURR | 15 | 2 | Gross Total of Cleared Items with Cash Discount Not Taken |
| VZN07 |  | VZNXX |  | DEC | 3 | 0 | Average arrears with payments without cash discount taken |
| ANZ07 |  | ANZXX |  | DEC | 3 | 0 | Number of Incoming Payments during the Period |
| JAH08 |  | KALJAHR |  | NUMC | 4 | 0 | Calendar Year |
| MON08 |  | KMONA_FI |  | NUMC | 2 | 0 | Calendar Month |
| AGS08 |  | AGSXX |  | CURR | 15 | 2 | Gross Total of Cleared Items without Cash Discount Loss |
| VZS08 |  | VZSXX |  | DEC | 3 | 0 | Average arrears with cash discount payments |
| AGN08 |  | AGNXX |  | CURR | 15 | 2 | Gross Total of Cleared Items with Cash Discount Not Taken |
| VZN08 |  | VZNXX |  | DEC | 3 | 0 | Average arrears with payments without cash discount taken |
| ANZ08 |  | ANZXX |  | DEC | 3 | 0 | Number of Incoming Payments during the Period |
| JAH09 |  | KALJAHR |  | NUMC | 4 | 0 | Calendar Year |
| MON09 |  | KMONA_FI |  | NUMC | 2 | 0 | Calendar Month |
| AGS09 |  | AGSXX |  | CURR | 15 | 2 | Gross Total of Cleared Items without Cash Discount Loss |
| VZS09 |  | VZSXX |  | DEC | 3 | 0 | Average arrears with cash discount payments |
| AGN09 |  | AGNXX |  | CURR | 15 | 2 | Gross Total of Cleared Items with Cash Discount Not Taken |
| VZN09 |  | VZNXX |  | DEC | 3 | 0 | Average arrears with payments without cash discount taken |
| ANZ09 |  | ANZXX |  | DEC | 3 | 0 | Number of Incoming Payments during the Period |
| JAH10 |  | KALJAHR |  | NUMC | 4 | 0 | Calendar Year |
| MON10 |  | KMONA_FI |  | NUMC | 2 | 0 | Calendar Month |
| AGS10 |  | AGSXX |  | CURR | 15 | 2 | Gross Total of Cleared Items without Cash Discount Loss |
| VZS10 |  | VZSXX |  | DEC | 3 | 0 | Average arrears with cash discount payments |
| AGN10 |  | AGNXX |  | CURR | 15 | 2 | Gross Total of Cleared Items with Cash Discount Not Taken |
| VZN10 |  | VZNXX |  | DEC | 3 | 0 | Average arrears with payments without cash discount taken |
| ANZ10 |  | ANZXX |  | DEC | 3 | 0 | Number of Incoming Payments during the Period |
| JAH11 |  | KALJAHR |  | NUMC | 4 | 0 | Calendar Year |
| MON11 |  | KMONA_FI |  | NUMC | 2 | 0 | Calendar Month |
| AGS11 |  | AGSXX |  | CURR | 15 | 2 | Gross Total of Cleared Items without Cash Discount Loss |
| VZS11 |  | VZSXX |  | DEC | 3 | 0 | Average arrears with cash discount payments |
| AGN11 |  | AGNXX |  | CURR | 15 | 2 | Gross Total of Cleared Items with Cash Discount Not Taken |
| VZN11 |  | VZNXX |  | DEC | 3 | 0 | Average arrears with payments without cash discount taken |
| ANZ11 |  | ANZXX |  | DEC | 3 | 0 | Number of Incoming Payments during the Period |
| JAH12 |  | KALJAHR |  | NUMC | 4 | 0 | Calendar Year |
| MON12 |  | KMONA_FI |  | NUMC | 2 | 0 | Calendar Month |
| AGS12 |  | AGSXX |  | CURR | 15 | 2 | Gross Total of Cleared Items without Cash Discount Loss |
| VZS12 |  | VZSXX |  | DEC | 3 | 0 | Average arrears with cash discount payments |
| AGN12 |  | AGNXX |  | CURR | 15 | 2 | Gross Total of Cleared Items with Cash Discount Not Taken |
| VZN12 |  | VZNXX |  | DEC | 3 | 0 | Average arrears with payments without cash discount taken |
| ANZ12 |  | ANZXX |  | DEC | 3 | 0 | Number of Incoming Payments during the Period |
| JAH13 |  | KALJAHR |  | NUMC | 4 | 0 | Calendar Year |
| MON13 |  | KMONA_FI |  | NUMC | 2 | 0 | Calendar Month |
| AGS13 |  | AGSXX |  | CURR | 15 | 2 | Gross Total of Cleared Items without Cash Discount Loss |
| VZS13 |  | VZSXX |  | DEC | 3 | 0 | Average arrears with cash discount payments |
| AGN13 |  | AGNXX |  | CURR | 15 | 2 | Gross Total of Cleared Items with Cash Discount Not Taken |
| VZN13 |  | VZNXX |  | DEC | 3 | 0 | Average arrears with payments without cash discount taken |
| ANZ13 |  | ANZXX |  | DEC | 3 | 0 | Number of Incoming Payments during the Period |
| JAH14 |  | KALJAHR |  | NUMC | 4 | 0 | Calendar Year |
| MON14 |  | KMONA_FI |  | NUMC | 2 | 0 | Calendar Month |
| AGS14 |  | AGSXX |  | CURR | 15 | 2 | Gross Total of Cleared Items without Cash Discount Loss |
| VZS14 |  | VZSXX |  | DEC | 3 | 0 | Average arrears with cash discount payments |
| AGN14 |  | AGNXX |  | CURR | 15 | 2 | Gross Total of Cleared Items with Cash Discount Not Taken |
| VZN14 |  | VZNXX |  | DEC | 3 | 0 | Average arrears with payments without cash discount taken |
| ANZ14 |  | ANZXX |  | DEC | 3 | 0 | Number of Incoming Payments during the Period |
| JAH15 |  | KALJAHR |  | NUMC | 4 | 0 | Calendar Year |
| MON15 |  | KMONA_FI |  | NUMC | 2 | 0 | Calendar Month |
| AGS15 |  | AGSXX |  | CURR | 15 | 2 | Gross Total of Cleared Items without Cash Discount Loss |
| VZS15 |  | VZSXX |  | DEC | 3 | 0 | Average arrears with cash discount payments |
| AGN15 |  | AGNXX |  | CURR | 15 | 2 | Gross Total of Cleared Items with Cash Discount Not Taken |
| VZN15 |  | VZNXX |  | DEC | 3 | 0 | Average arrears with payments without cash discount taken |
| ANZ15 |  | ANZXX |  | DEC | 3 | 0 | Number of Incoming Payments during the Period |
| JAH16 |  | KALJAHR |  | NUMC | 4 | 0 | Calendar Year |
| MON16 |  | KMONA_FI |  | NUMC | 2 | 0 | Calendar Month |
| AGS16 |  | AGSXX |  | CURR | 15 | 2 | Gross Total of Cleared Items without Cash Discount Loss |
| VZS16 |  | VZSXX |  | DEC | 3 | 0 | Average arrears with cash discount payments |
| AGN16 |  | AGNXX |  | CURR | 15 | 2 | Gross Total of Cleared Items with Cash Discount Not Taken |
| VZN16 |  | VZNXX |  | DEC | 3 | 0 | Average arrears with payments without cash discount taken |
| ANZ16 |  | ANZXX |  | DEC | 3 | 0 | Number of Incoming Payments during the Period |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| BUKRS | KNB4 | MANDT | T001 | MANDT |
| BUKRS | KNB4 | BUKRS | T001 | BUKRS |
| KUNNR | KNB4 | MANDT | KNA1 | MANDT |
| KUNNR | KNB4 | KUNNR | KNA1 | KUNNR |
| MANDT | KNB4 | MANDT | T000 | MANDT |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/knb4.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
