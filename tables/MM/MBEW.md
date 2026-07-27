---
table_name: MBEW
module: MM
short_description: "Material Valuation"
source_url: https://leanx.eu/en/sap/table/mbew.html
scraped_date: 2026-07-27
field_count: 124
key_field_count: 4
fk_relationship_count: 42
---

# MBEW — Material Valuation

## Overview
MBEW (Material Valuation) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link MBEW to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| MATNR | Y | MATNR | MARA | CHAR | 18 | 0 | Material Number |
| BWKEY | Y | BWKEY | T001K | CHAR | 4 | 0 | Valuation Area |
| BWTAR | Y | BWTAR_D |  | CHAR | 10 | 0 | Valuation Type |
| LVORM |  | LVOBA |  | CHAR | 1 | 0 | Deletion flag for all material data of a valuation type |
| LBKUM |  | LBKUM |  | QUAN | 13 | 3 | Total Valuated Stock |
| SALK3 |  | SALK3 |  | CURR | 13 | 2 | Value of Total Valuated Stock |
| VPRSV |  | VPRSV |  | CHAR | 1 | 0 | Price control indicator |
| VERPR |  | VERPR |  | CURR | 11 | 2 | Moving Average Price/Periodic Unit Price |
| STPRS |  | STPRS |  | CURR | 11 | 2 | Standard price |
| PEINH |  | PEINH |  | DEC | 5 | 0 | Price Unit |
| BKLAS |  | BKLAS | T025 | CHAR | 4 | 0 | Valuation Class |
| SALKV |  | SALKV |  | CURR | 13 | 2 | Value based on moving average price (only with price ctrl S) |
| VMKUM |  | VMKUM |  | QUAN | 13 | 3 | Total valuated stock in previous period |
| VMSAL |  | VMSAL |  | CURR | 13 | 2 | Value of total valuated stock in previous period |
| VMVPR |  | VMVPR |  | CHAR | 1 | 0 | Price Control Indicator in Previous Period |
| VMVER |  | VMVER |  | CURR | 11 | 2 | Moving Average Price/Periodic Unit Price in Previous Period |
| VMSTP |  | VMSTP |  | CURR | 11 | 2 | Standard price in the previous period |
| VMPEI |  | VMPEI |  | DEC | 5 | 0 | Price unit of previous period |
| VMBKL |  | VMBKL | T025 | CHAR | 4 | 0 | Valuation Class in Previous Period |
| VMSAV |  | VMSAV |  | CURR | 13 | 2 | Value based on moving average price (previous period) |
| VJKUM |  | VJKUM |  | QUAN | 13 | 3 | Total Valuated Stock in Previous Year |
| VJSAL |  | VJSAL |  | CURR | 13 | 2 | Value of total valuated stock in previous year |
| VJVPR |  | VJVPR |  | CHAR | 1 | 0 | Price Control Indicator in Previous Year |
| VJVER |  | VJVER |  | CURR | 11 | 2 | Moving Average Price/Periodic Unit Price in Previous Year |
| VJSTP |  | VJSTP |  | CURR | 11 | 2 | Standard price in previous year |
| VJPEI |  | VJPEI |  | DEC | 5 | 0 | Price unit of previous year |
| VJBKL |  | VJBKL | T025 | CHAR | 4 | 0 | Valuation Class in Previous Year |
| VJSAV |  | VJSAV |  | CURR | 13 | 2 | Value based on moving average price (previous year) |
| LFGJA |  | LFGJA |  | NUMC | 4 | 0 | Fiscal Year of Current Period |
| LFMON |  | LFMON |  | NUMC | 2 | 0 | Current period (posting period) |
| BWTTY |  | BWTTY_D | T149 | CHAR | 1 | 0 | Valuation Category |
| STPRV |  | STPRV |  | CURR | 11 | 2 | Previous price |
| LAEPR |  | LAEPR |  | DATS | 8 | 0 | Date of the last price change |
| ZKPRS |  | DZKPRS |  | CURR | 11 | 2 | Future price |
| ZKDAT |  | DZKDAT |  | DATS | 8 | 0 | Date as of which the price is valid |
| TIMESTAMP |  | TIMESTAMP |  | DEC | 15 | 0 | UTC Time Stamp in Short Form (YYYYMMDDhhmmss) |
| BWPRS |  | BWPRS |  | CURR | 11 | 2 | Valuation price based on tax law: level 1 |
| BWPRH |  | BWPRH |  | CURR | 11 | 2 | Valuation price based on commercial law: level 1 |
| VJBWS |  | VJBWS |  | CURR | 11 | 2 | Valuation price based on tax law: level 3 |
| VJBWH |  | VJBWH |  | CURR | 11 | 2 | Valuation price based on commercial law: level 3 |
| VVJSL |  | VVJSL |  | CURR | 13 | 2 | Value of total valuated stock in year before last |
| VVJLB |  | VVJLB |  | QUAN | 13 | 3 | Total valuated stock in year before last |
| VVMLB |  | VVMLB |  | QUAN | 13 | 3 | Total valuated stock in period before last |
| VVSAL |  | VVSAL |  | CURR | 13 | 2 | Value of total valuated stock in period before last |
| ZPLPR |  | DZPLPR |  | CURR | 11 | 2 | Future planned price |
| ZPLP1 |  | DZPLP1 |  | CURR | 11 | 2 | Future Planned Price 1 |
| ZPLP2 |  | DZPLP2 |  | CURR | 11 | 2 | Future Planned Price 2 |
| ZPLP3 |  | DZPLP3 |  | CURR | 11 | 2 | Future Planned Price 3 |
| ZPLD1 |  | DZPLD1 |  | DATS | 8 | 0 | Date from Which Future Planned Price 1 Is Valid |
| ZPLD2 |  | DZPLD2 |  | DATS | 8 | 0 | Date from Which Future Planned Price 2 Is Valid |
| ZPLD3 |  | DZPLD3 |  | DATS | 8 | 0 | Date from Which Future Planned Price 3 Is Valid |
| PPERZ |  | PPERZ |  | ACCP | 6 | 0 | Period for future standard cost estimate (deactivated) |
| PPERL |  | PPERL |  | ACCP | 6 | 0 | Period for current standard cost estimate (deactivated) |
| PPERV |  | PPERV |  | ACCP | 6 | 0 | Period for previous standard cost estimate (deactivated) |
| KALKZ |  | KAXKZ |  | CHAR | 1 | 0 | Indicator: standard cost estimate for future period |
| KALKL |  | KALKL |  | CHAR | 1 | 0 | Standard Cost Estimate for Current Period |
| KALKV |  | KALKV |  | CHAR | 1 | 0 | Indicator: standard cost estimate for previous period |
| KALSC |  | KALSC |  | CHAR | 6 | 0 | Overhead key (deactivated) |
| XLIFO |  | XLIFO |  | CHAR | 1 | 0 | LIFO/FIFO-Relevant |
| MYPOL |  | MYPOOL | TPOOL | CHAR | 4 | 0 | Pool number for LIFO valuation |
| BWPH1 |  | BWPH1 |  | CURR | 11 | 2 | Valuation price based on commercial law: level 2 |
| BWPS1 |  | BWPS1 |  | CURR | 11 | 2 | Valuation price based on tax law: level 2 |
| ABWKZ |  | ABWKZ |  | NUMC | 2 | 0 | Lowest value: devaluation indicator |
| PSTAT |  | PSTAT_D |  | CHAR | 15 | 0 | Maintenance status |
| KALN1 |  | CK_KALNR1 |  | NUMC | 12 | 0 | Cost Estimate Number - Product Costing |
| KALNR |  | CK_KALNR |  | NUMC | 12 | 0 | Cost Estimate Number for Cost Est. w/o Qty Structure |
| BWVA1 |  | CK_BWVA1 | TCK05 | CHAR | 3 | 0 | Valuation Variant for Future Standard Cost Estimate |
| BWVA2 |  | CK_BWVA2 | TCK05 | CHAR | 3 | 0 | Valuation Variant for Current Standard Cost Estimate |
| BWVA3 |  | CK_BWVA3 | TCK05 | CHAR | 3 | 0 | Valuation Variant for Previous Standard Cost Estimate |
| VERS1 |  | CK_TVERS1 |  | NUMC | 2 | 0 | Costing Version of Future Standard Cost Estimate |
| VERS2 |  | CK_TVERS2 |  | NUMC | 2 | 0 | Costing Version of Current Standard Cost Estimate |
| VERS3 |  | CK_TVERS3 |  | NUMC | 2 | 0 | Costing Version of Previous Standard Cost Estimate |
| HRKFT |  | HRKFT | TKKH1 | CHAR | 4 | 0 | Origin Group as Subdivision of Cost Element |
| KOSGR |  | CK_KOSGR | TCK14 | CHAR | 10 | 0 | Costing Overhead Group |
| PPRDZ |  | CK_PPRDZ |  | NUMC | 3 | 0 | Period of Future Standard Cost Estimate |
| PPRDL |  | CK_PPRDL |  | NUMC | 3 | 0 | Period of Current Standard Cost Estimate |
| PPRDV |  | CK_PPRDV |  | NUMC | 3 | 0 | Period of Previous Standard Cost Estimate |
| PDATZ |  | CK_PDATZ |  | NUMC | 4 | 0 | Fiscal Year of Future Standard Cost Estimate |
| PDATL |  | CK_PDATL |  | NUMC | 4 | 0 | Fiscal Year of Current Standard Cost Estimate |
| PDATV |  | CK_PDATV |  | NUMC | 4 | 0 | Fiscal Year of Previous Standard Cost Estimate |
| EKALR |  | CK_EKALREL |  | CHAR | 1 | 0 | Material Is Costed with Quantity Structure |
| VPLPR |  | VPLPR |  | CURR | 11 | 2 | Previous planned price |
| MLMAA |  | CK_ML_MAAC |  | CHAR | 1 | 0 | Material ledger activated at material level |
| MLAST |  | CK_ML_ABST |  | CHAR | 1 | 0 | Material Price Determination: Control |
| LPLPR |  | CK_LPLPR |  | CURR | 11 | 2 | Current Planned Price |
| VKSAL |  | VKSAL |  | CURR | 13 | 2 | Value of Total Valuated Stock at Sales Price |
| HKMAT |  | HKMAT |  | CHAR | 1 | 0 | Material-related origin |
| SPERW |  | SPERR |  | CHAR | 1 | 0 | Physical Inventory Blocking Indicator |
| KZIWL |  | KZIWL |  | CHAR | 3 | 0 | Phys. inventory indicator for value-only material |
| WLINL |  | DLINL |  | DATS | 8 | 0 | Date of Last Posted Count for Unrestricted-Use Stock |
| ABCIW |  | ABCIN |  | CHAR | 1 | 0 | Physical inventory indicator for cycle counting |
| BWSPA |  | BWSPA |  | DEC | 6 | 2 | Valuation margin |
| LPLPX |  | CK_LPLPX |  | CURR | 11 | 2 | Fixed Portion of Current Planned Price |
| VPLPX |  | CK_VPLPX |  | CURR | 11 | 2 | Fixed Portion of Previous Planned Price |
| FPLPX |  | CK_ZPLPX |  | CURR | 11 | 2 | Fixed Portion of Future Planned Price |
| LBWST |  | CK_LBWST |  | CHAR | 1 | 0 | Val. Strat. for Current Plan Price, Sales Order/Proj. Stock |
| VBWST |  | CK_VBWST |  | CHAR | 1 | 0 | Valuation Strategy for Previous Plan Price, Special Stock |
| FBWST |  | CK_ZBWST |  | CHAR | 1 | 0 | Valuation Strategy for Future Planned Price, Special Stock |
| EKLAS |  | EKLAS | T025 | CHAR | 4 | 0 | Valuation Class for Sales Order Stock |
| QKLAS |  | QKLAS | T025 | CHAR | 4 | 0 | Valuation Class for Project Stock |
| MTUSE |  | J_1BMATUSE |  | CHAR | 1 | 0 | Usage of the material |
| MTORG |  | J_1BMATORG |  | CHAR | 1 | 0 | Origin of the material |
| OWNPR |  | J_1BOWNPRO |  | CHAR | 1 | 0 | Produced in-house |
| XBEWM |  | XBEWW |  | CHAR | 1 | 0 | Valuation based on the batch-specific unit of measure |
| BWPEI |  | BWPEI |  | DEC | 5 | 0 | Price unit for valuation prices based on tax/commercial law |
| MBRUE |  | MBRUE |  | CHAR | 1 | 0 | MBEWH rec. already exists for per. before last of MBEW per. |
| OKLAS |  | OKLAS | T025 | CHAR | 4 | 0 | Valuation Class for Special Stock at the Vendor |
| OICURVAL |  | OIH_CURVAL |  | CURR | 13 | 2 | Current value |
| OICURDATE |  | OIH_CURDAT |  | DATS | 8 | 0 | Current date |
| OICURQTY |  | OIH_CURQTY |  | QUAN | 13 | 3 | Current quantity |
| OICURUT |  | OIH_CURUT |  | UNIT | 3 | 0 | Current unit of measure |
| OIFUTVAL |  | OIH_FUTVAL |  | CURR | 13 | 2 | Future value |
| OIFUTDATE |  | OIH_FUTDAT |  | DATS | 8 | 0 | Future date |
| OIFUTQTY |  | OIH_FUTQTY |  | QUAN | 13 | 3 | Future quantity |
| OIFUTUT |  | OIH_FUTUT |  | UNIT | 3 | 0 | Future unit of measure |
| OINVALQTY |  | OIH_NVALQT |  | QUAN | 13 | 3 | Not to be used!!! (non valuated quantity) |
| OIREQUAT |  | OIH_REQUAT |  | QUAN | 13 | 3 | Quantity to be revaluated |
| OITAXKEY |  | OIH_TAXKEY | OIH4 | CHAR | 2 | 0 | Excise Duty Status |
| OIHANTYP |  | OIH_HANTYP | OIH5 | CHAR | 2 | 0 | Excise Duty Handling Type |
| OIHMTXGR |  | OIH_J1B_MTXGR | OIH2M_J1B | CHAR | 4 | 0 | Material tax group |
| OIPPINV |  | JV_PPINV |  | CHAR | 1 | 0 | Prepaid Inventory Flag for Material Valuation Type Segment |
| CON_FIN_VALLEVEL |  | CON_FIN_VALLEVEL |  | CHAR | 3 | 0 | Valuation Level |
| CON_FIN_VALPROC |  | CON_FIN_VALPROC |  | CHAR | 3 | 0 | Valuation Procedure |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| BKLAS | MBEW | MANDT | T025 | MANDT |
| BKLAS | MBEW | BKLAS | T025 | BKLAS |
| BWKEY | MBEW | MANDT | T001K | MANDT |
| BWKEY | MBEW | BWKEY | T001K | BWKEY |
| BWTTY | MBEW | MANDT | T149 | MANDT |
| BWTTY | MBEW | BWKEY | T149 | BWKEY |
| BWTTY | MBEW | BWTTY | T149 | BWTTY |
| BWVA1 | MBEW | BWVA1 | TCK05 | BWVAR |
| BWVA1 | MBEW | MANDT | TCK05 | MANDT |
| BWVA2 | MBEW | MANDT | TCK05 | MANDT |
| BWVA2 | MBEW | BWVA2 | TCK05 | BWVAR |
| BWVA3 | MBEW | MANDT | TCK05 | MANDT |
| BWVA3 | MBEW | BWVA3 | TCK05 | BWVAR |
| EKLAS | SYST | MANDT | T025 | MANDT |
| EKLAS | MBEW | EKLAS | T025 | BKLAS |
| HRKFT | MBEW | HRKFT | TKKH1 | HRKFT |
| HRKFT | MBEW | MANDT | TKKH1 | MANDT |
| HRKFT | RM03M | KOKRS | TKKH1 | KOKRS |
| HRKFT | '02' |  | TKKH1 | KOATY |
| KOSGR | MBEW | MANDT | TCK14 | MANDT |
| KOSGR | MBEW | BWKEY | TCK14 | BWKEY |
| KOSGR | MBEW | KOSGR | TCK14 | KOSGR |
| MANDT | MBEW | MANDT | T000 | MANDT |
| MATNR | MBEW | MANDT | MARA | MANDT |
| MATNR | MBEW | MATNR | MARA | MATNR |
| MYPOL | MBEW | MANDT | TPOOL | MANDT |
| MYPOL | MYMS | MYKEY | TPOOL | MYKEY |
| MYPOL | MBEW | MYPOL | TPOOL | MYPOOL |
| OIHANTYP | SYST | MANDT | OIH5 | MANDT |
| OIHANTYP | MBEW | OIHANTYP | OIH5 | HANTYP |
| OIHMTXGR | SYST | MANDT | OIH2M_J1B | MANDT |
| OIHMTXGR | MBEW | OIHMTXGR | OIH2M_J1B | OIHMTXGR |
| OITAXKEY | SYST | MANDT | OIH4 | MANDT |
| OITAXKEY | MBEW | OITAXKEY | OIH4 | TAXKEY |
| OKLAS | MBEW | OKLAS | T025 | BKLAS |
| OKLAS | SYST | MANDT | T025 | MANDT |
| QKLAS | SYST | MANDT | T025 | MANDT |
| QKLAS | MBEW | QKLAS | T025 | BKLAS |
| VJBKL | MBEW | MANDT | T025 | MANDT |
| VJBKL | MBEW | VJBKL | T025 | BKLAS |
| VMBKL | MBEW | VMBKL | T025 | BKLAS |
| VMBKL | MBEW | MANDT | T025 | MANDT |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/mbew.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
