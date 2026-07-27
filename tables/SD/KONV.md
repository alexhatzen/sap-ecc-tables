---
table_name: KONV
module: SD
short_description: "Conditions (Transaction Data)"
source_url: https://leanx.eu/en/sap/table/konv.html
scraped_date: 2026-07-27
field_count: 89
key_field_count: 5
fk_relationship_count: 28
---

# KONV — Conditions (Transaction Data)

## Overview
KONV (Conditions (Transaction Data)) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link KONV to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| KNUMV | Y | KNUMV |  | CHAR | 10 | 0 | Number of the document condition |
| KPOSN | Y | KPOSN |  | NUMC | 6 | 0 | Condition item number |
| STUNR | Y | STUNR |  | NUMC | 3 | 0 | Step number |
| ZAEHK | Y | DZAEHK |  | NUMC | 2 | 0 | Condition counter |
| KAPPL |  | KAPPL | T681A | CHAR | 2 | 0 | Application |
| KSCHL |  | KSCHA |  | CHAR | 4 | 0 | Condition type |
| KDATU |  | KDATU |  | DATS | 8 | 0 | Condition pricing date |
| KRECH |  | KRECH |  | CHAR | 1 | 0 | Calculation type for condition |
| KAWRT |  | KAWRT |  | CURR | 15 | 2 | Condition base value |
| KBETR |  | KBETR |  | CURR | 11 | 2 | Rate (condition amount or percentage) |
| WAERS |  | WAERS | TCURC | CUKY | 5 | 0 | Currency Key |
| KKURS |  | KKURS |  | DEC | 9 | 5 | Condition exchange rate for conversion to local currency |
| KPEIN |  | KPEIN |  | DEC | 5 | 0 | Condition pricing unit |
| KMEIN |  | KVMEI | T006 | UNIT | 3 | 0 | Condition unit in the document |
| KUMZA |  | KUMZA |  | DEC | 5 | 0 | Numerator for converting condition units to base units |
| KUMNE |  | KUMNE |  | DEC | 5 | 0 | Denominator for converting condition units to base units |
| KNTYP |  | KNTYP |  | CHAR | 1 | 0 | Condition category (examples: tax, freight, price, cost) |
| KSTAT |  | KSTAT |  | CHAR | 1 | 0 | Condition is used for statistics |
| KNPRS |  | STFKZ |  | CHAR | 1 | 0 | Scale Type |
| KRUEK |  | KRUEK |  | CHAR | 1 | 0 | Condition is Relevant for Accrual (e.g. Freight) |
| KRELI |  | KRELI |  | CHAR | 1 | 0 | Condition for invoice list |
| KHERK |  | KHERK |  | CHAR | 1 | 0 | Origin of the condition |
| KGRPE |  | KGRPE |  | CHAR | 1 | 0 | Group condition |
| KOUPD |  | KOUPD |  | CHAR | 1 | 0 | Condition update |
| KOLNR |  | KOLNR |  | NUMC | 2 | 0 | Access sequence - Access number |
| KNUMH |  | KNUMH |  | CHAR | 10 | 0 | Condition record number |
| KOPOS |  | KOPOS |  | NUMC | 2 | 0 | Sequential number of the condition |
| KVSL1 |  | KVSL1 | T687 | CHAR | 3 | 0 | Account key |
| SAKN1 |  | SAKNR | SKA1 | CHAR | 10 | 0 | G/L Account Number |
| MWSK1 |  | MWSKZ |  | CHAR | 2 | 0 | Tax on sales/purchases code |
| KVSL2 |  | KVSL2 | T687 | CHAR | 3 | 0 | Account key - accruals / provisions |
| SAKN2 |  | SAKNR_ACCR | SKA1 | CHAR | 10 | 0 | Number of Provision Account |
| MWSK2 |  | WT_WITHCD |  | CHAR | 2 | 0 | Withholding tax code |
| LIFNR |  | LIFNR | LFA1 | CHAR | 10 | 0 | Account Number of Vendor or Creditor |
| KUNNR |  | KUNNR_KO | KNA1 | CHAR | 10 | 0 | Customer number (rebate recipient) |
| KDIFF |  | KDIFF |  | CURR | 5 | 2 | Rounding-off difference of the condition |
| KWERT |  | KWERT |  | CURR | 13 | 2 | Condition value |
| KSTEU |  | KSTEU |  | CHAR | 1 | 0 | Condition control |
| KINAK |  | KINAK |  | CHAR | 1 | 0 | Condition is inactive |
| KOAID |  | KOAID |  | CHAR | 1 | 0 | Condition class |
| ZAEKO |  | DZAEKO |  | NUMC | 2 | 0 | Condition counter for (header conditions) |
| KMXAW |  | KMXAW |  | CHAR | 1 | 0 | Indicator for maximum condition base value |
| KMXWR |  | KMXWR |  | CHAR | 1 | 0 | Indicator for maximum condition amount |
| KFAKTOR |  | KFAKTOR |  | FLTP | 16 | 16 | Factor for condition base value |
| KDUPL |  | KDUPL |  | CHAR | 1 | 0 | Structure condition |
| KFAKTOR1 |  | KFAKTOR1 |  | FLTP | 16 | 16 | Factor for condition basis (period) |
| KZBZG |  | KZBZG |  | CHAR | 1 | 0 | Scale basis indicator |
| KSTBS |  | KSTBS |  | CURR | 15 | 2 | Scale base value of the condition |
| KONMS |  | KONMS | T006 | UNIT | 3 | 0 | Condition scale unit of measure |
| KONWS |  | KONWS | TCURC | CUKY | 5 | 0 | Scale currency |
| KAWRT_K |  | KAWRT |  | CURR | 15 | 2 | Condition base value |
| KWAEH |  | KWAEH |  | CUKY | 5 | 0 | Condition currency (for cumulation fields) |
| KWERT_K |  | KWERT |  | CURR | 13 | 2 | Condition value |
| KFKIV |  | KFKIV |  | CHAR | 1 | 0 | Condition for inter-company billing |
| KVARC |  | KVARC |  | CHAR | 1 | 0 | Condition for configuration |
| KMPRS |  | KMPRS |  | CHAR | 1 | 0 | Condition changed manually |
| PRSQU |  | PRSQU1 |  | CHAR | 1 | 0 | Price source |
| VARCOND |  | VARCOND |  | CHAR | 26 | 0 | Variant condition |
| STUFE |  | HISTU |  | DEC | 2 | 0 | Level (in multi-level BOM explosions) |
| WEGXX |  | WEGXX |  | DEC | 4 | 0 | Path (for multi-level BOM explosions) |
| KTREL |  | KTREL |  | CHAR | 1 | 0 | Relevance for account assignment |
| MDFLG |  | MDFLG |  | CHAR | 1 | 0 | Indicator: Matrix maintenance |
| TXJLV |  | TXJCD_LEVEL |  | CHAR | 1 | 0 | Tax jurisdiction code level |
| KBFLAG |  | KBFLAG |  | RAW | 2 | 0 | Bit encrypted flags in Pricing |
| KOLNR3 |  | KOLNR3 |  | NUMC | 3 | 0 | Access Sequence - Access Number |
| CPF_GUID |  | CPF_GUID |  | CHAR | 32 | 0 | CPF GUID for Document |
| OIKOSTL |  | OIA_KOSTL |  | CHAR | 10 | 0 | Cost center for fee expense accounting |
| OIACPOL |  | OIA_ACPOL |  | CHAR | 1 | 0 | Fee accounting policy indicator |
| OIFEEMAN |  | OIA_FEEMAN |  | CHAR | 1 | 0 | Fee rate indicator |
| OIKWERT |  | OIA_KWERT |  | CURR | 13 | 2 | Fee detail clearing amount |
| OIFEEPRT |  | OIA_FEEPRT |  | CHAR | 1 | 0 | Condition is printed at item level |
| OIGRNET |  | OIC_GRNET |  | CHAR | 1 | 0 | Gross/net pricing indicator |
| OIGNSTRA |  | OIC_GNSTRA |  | CHAR | 1 | 0 | Gross/net pricing strategy used |
| OIGRCHK |  | OIC_GRCHK |  | CHAR | 1 | 0 | Carry out gross/net unit check |
| OIINVCYC |  | OIA_INVCYC | TOIA10 | NUMC | 1 | 0 | Invoice cycle |
| OIINVCYACT |  | OIA_INCYCI |  | CHAR | 1 | 0 | Invoice cycle included indicator active (X/ ) |
| OIINCYST |  | OIA_INCYST |  | CHAR | 1 | 0 | Cond. statistical due to invoicing cycle |
| OIA_SPLTIV |  | OIA_SPLTIV |  | CHAR | 1 | 0 | Indicator for split invoice verification |
| OIA_ZTERM |  | DZTERM |  | CHAR | 4 | 0 | Terms of Payment Key |
| OILICIN |  | OIH_LICIN |  | CHAR | 10 | 0 | Excise tax internal license number |
| OILICTP |  | OIH_LICTP |  | CHAR | 4 | 0 | License type |
| OIREPORT |  | OIC_REPORT |  | CHAR | 8 | 0 | Report number |
| OIDATA |  | OIC_DATA |  | NUMC | 3 | 0 | Routine number for data capture |
| OIHEAD |  | OIC_HEAD |  | NUMC | 3 | 0 | Header format routine for second level analysis report |
| OIITEM |  | OIC_ITEM |  | NUMC | 3 | 0 | Item routine for second level analysis report |
| OIERRHAN |  | OIC_SECERR |  | NUMC | 3 | 0 | Error handling routine for second level analysis |
| OIU_EP |  | OIU_EP |  | CHAR | 1 | 0 | Exploration and Production condition (PRA) |
| OIRCONDCL |  | OIRE_CONDCLA |  | CHAR | 1 | 0 | SSR PC: Condition classification |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| KAPPL | KONV | KAPPL | T681A | KAPPL |
| KMEIN | KONV | MANDT | T006 | MANDT |
| KMEIN | KONV | KMEIN | T006 | MSEHI |
| KONMS | KONV | MANDT | T006 | MANDT |
| KONMS | KONV | KONMS | T006 | MSEHI |
| KONWS | KONV | MANDT | TCURC | MANDT |
| KONWS | KONV | KONWS | TCURC | WAERS |
| KUNNR | KONV | MANDT | KNA1 | MANDT |
| KUNNR | KONV | KUNNR | KNA1 | KUNNR |
| KVSL1 | KONV | MANDT | T687 | MANDT |
| KVSL1 | KONV | KAPPL | T687 | KAPPL |
| KVSL1 | KONV | KVSL1 | T687 | KVSL1 |
| KVSL2 | KONV | MANDT | T687 | MANDT |
| KVSL2 | KONV | KAPPL | T687 | KAPPL |
| KVSL2 | KONV | KVSL2 | T687 | KVSL1 |
| LIFNR | KONV | MANDT | LFA1 | MANDT |
| LIFNR | KONV | LIFNR | LFA1 | LIFNR |
| MANDT | KONV | MANDT | T000 | MANDT |
| OIINVCYC | KONV | OIINVCYC | TOIA10 | OIINVCYC |
| OIINVCYC | KONV | MANDT | TOIA10 | MANDT |
| SAKN1 | KONV | SAKN1 | SKA1 | SAKNR |
| SAKN1 | KONV | MANDT | SKA1 | MANDT |
| SAKN1 | SKA1 | KTOPL | SKA1 | KTOPL |
| SAKN2 | KONV | MANDT | SKA1 | MANDT |
| SAKN2 | SKA1 | KTOPL | SKA1 | KTOPL |
| SAKN2 | KONV | SAKN2 | SKA1 | SAKNR |
| WAERS | KONV | MANDT | TCURC | MANDT |
| WAERS | KONV | WAERS | TCURC | WAERS |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/konv.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
