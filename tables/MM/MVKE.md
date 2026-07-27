---
table_name: MVKE
module: MM
short_description: "Sales Data for Material"
source_url: https://leanx.eu/en/sap/table/mvke.html
scraped_date: 2026-07-27
field_count: 68
key_field_count: 4
fk_relationship_count: 62
---

# MVKE — Sales Data for Material

## Overview
MVKE (Sales Data for Material) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link MVKE to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| MATNR | Y | MATNR | MARA | CHAR | 18 | 0 | Material Number |
| VKORG | Y | VKORG | TVKO | CHAR | 4 | 0 | Sales Organization |
| VTWEG | Y | VTWEG | TVTW | CHAR | 2 | 0 | Distribution Channel |
| LVORM |  | LVOVK |  | CHAR | 1 | 0 | Ind.: Flag material for deletion at distribution chain level |
| VERSG |  | STGMA | TVSM | CHAR | 1 | 0 | Material statistics group |
| BONUS |  | BONUS | TVBO | CHAR | 2 | 0 | Volume rebate group |
| PROVG |  | PROVG | TVPR | CHAR | 2 | 0 | Commission group |
| SKTOF |  | SKTOF |  | CHAR | 1 | 0 | Cash discount indicator |
| VMSTA |  | VMSTA | TVMS | CHAR | 2 | 0 | Distribution-chain-specific material status |
| VMSTD |  | VMSTD |  | DATS | 8 | 0 | Date from which distr.-chain-spec. material status is valid |
| AUMNG |  | MINAU |  | QUAN | 13 | 3 | Minimum order quantity in base unit of measure |
| LFMNG |  | MINLF |  | QUAN | 13 | 3 | Minimum delivery quantity in delivery note processing |
| EFMNG |  | MINEF |  | QUAN | 13 | 3 | Minimum make-to-order quantity |
| SCMNG |  | SCHRT |  | QUAN | 13 | 3 | Delivery unit |
| SCHME |  | SCHME | T006 | UNIT | 3 | 0 | Unit of measure of delivery unit |
| VRKME |  | VRKME | T006 | UNIT | 3 | 0 | Sales unit |
| MTPOS |  | MTPOS | TPTM | CHAR | 4 | 0 | Item category group from material master |
| DWERK |  | DWERK_EXT | TVKWZ | CHAR | 4 | 0 | Delivering Plant (Own or External) |
| PRODH |  | PRODH_D | T179 | CHAR | 18 | 0 | Product hierarchy |
| PMATN |  | PMATN | MARA | CHAR | 18 | 0 | Pricing Reference Material |
| KONDM |  | KONDM | T178 | CHAR | 2 | 0 | Material Pricing Group |
| KTGRM |  | KTGRM | TVKM | CHAR | 2 | 0 | Account assignment group for this material |
| MVGR1 |  | MVGR1 | TVM1 | CHAR | 3 | 0 | Material group 1 |
| MVGR2 |  | MVGR2 | TVM2 | CHAR | 3 | 0 | Material group 2 |
| MVGR3 |  | MVGR3 | TVM3 | CHAR | 3 | 0 | Material group 3 |
| MVGR4 |  | MVGR4 | TVM4 | CHAR | 3 | 0 | Material group 4 |
| MVGR5 |  | MVGR5 | TVM5 | CHAR | 3 | 0 | Material group 5 |
| SSTUF |  | SSTUF | TWSS | CHAR | 2 | 0 | Assortment grade |
| PFLKS |  | PFLKS | TWSP | CHAR | 1 | 0 | External assortment priority |
| LSTFL |  | LSTFL | TWLV | CHAR | 2 | 0 | Listing procedure for store or other assortment categories |
| LSTVZ |  | LSTVZ | TWLV | CHAR | 2 | 0 | Listing procedure for distr. center assortment categories |
| LSTAK |  | LSTAK |  | CHAR | 1 | 0 | Listing functions (assortments) are active |
| LDVFL |  | LDVFL |  | DATS | 8 | 0 | Date from which listed in the store |
| LDBFL |  | LDBFL |  | DATS | 8 | 0 | Date to which listed in the store |
| LDVZL |  | LDVZL |  | DATS | 8 | 0 | Date from which listed in the distribution center |
| LDBZL |  | LDBZL |  | DATS | 8 | 0 | Date to which listed in the central warehouse/distr. center |
| VDVFL |  | VDVFL |  | DATS | 8 | 0 | Date from which sold in the store |
| VDBFL |  | VDBFL |  | DATS | 8 | 0 | Date to which sold in the store |
| VDVZL |  | VDVZL |  | DATS | 8 | 0 | Date from which sold in the distribution center |
| VDBZL |  | VDBZL |  | DATS | 8 | 0 | Date to which sold in the distribution center |
| PRAT1 |  | PRAT1 |  | CHAR | 1 | 0 | ID for product attribute 1 |
| PRAT2 |  | PRAT2 |  | CHAR | 1 | 0 | ID for product attribute 2 |
| PRAT3 |  | PRAT3 |  | CHAR | 1 | 0 | ID for product attribute 3 |
| PRAT4 |  | PRAT4 |  | CHAR | 1 | 0 | ID for product attribute 4 |
| PRAT5 |  | PRAT5 |  | CHAR | 1 | 0 | ID for product attribute 5 |
| PRAT6 |  | PRAT6 |  | CHAR | 1 | 0 | ID for product attribute 6 |
| PRAT7 |  | PRAT7 |  | CHAR | 1 | 0 | ID for product attribute 7 |
| PRAT8 |  | PRAT8 |  | CHAR | 1 | 0 | ID for product attribute 8 |
| PRAT9 |  | PRAT9 |  | CHAR | 1 | 0 | ID for product attribute 9 |
| PRATA |  | PRATA |  | CHAR | 1 | 0 | ID for product attribute 10 |
| RDPRF |  | RDPRF | RDPR | CHAR | 4 | 0 | Rounding Profile |
| MEGRU |  | MEGRU | TWMEG | CHAR | 4 | 0 | Unit of Measure Group |
| LFMAX |  | MAXLF |  | QUAN | 13 | 3 | Maximum delivery quantity in store order processing |
| RJART |  | RJART |  | CHAR | 1 | 0 | Flag rackjobber material |
| PBIND |  | PBIND |  | CHAR | 1 | 0 | Indicator for price fixing |
| VAVME |  | VAVME |  | CHAR | 1 | 0 | Variable Sales Unit Not Allowed |
| MATKC |  | MATKC |  | CHAR | 1 | 0 | Competition characterization of a material |
| PVMSO |  | PVMSO |  | NUMC | 8 | 0 | Material sorting in product proposal |
| /BEV1/EMLGRP |  | /BEV1/EMLGGRP | /BEV1/EMGRP | CHAR | 4 | 0 | Empties Group |
| /BEV1/EMDRCKSPL |  | /BEV1/EMPRTCOL |  | NUMC | 1 | 0 | Print Column Empties Returns Block |
| /BEV1/RPBEZME |  | /BEV1/RPBEZME |  | UNIT | 3 | 0 | Base Unit of Measure for Statistics Totals List/Planning |
| /BEV1/RPSNS |  | /BEV1/RPSNS |  | CHAR | 1 | 0 | No Allocation to Totals Field (Do not Total) |
| /BEV1/RPSFA |  | /BEV1/RPSFA |  | CHAR | 1 | 0 | Assignment to Totals Field Category 1 |
| /BEV1/RPSKI |  | /BEV1/RPSKI |  | CHAR | 1 | 0 | Assignment to Totals Field Category 2 |
| /BEV1/RPSCO |  | /BEV1/RPSCO |  | CHAR | 1 | 0 | Assignment to Totals Field Category 3 |
| /BEV1/RPSSO |  | /BEV1/RPSSO |  | CHAR | 1 | 0 | Assignment to Totals Field Category 4 |
| PLGTP |  | WRF_PLGTP | TWPT | CHAR | 2 | 0 | Price Band Category |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| /BEV1/EMLGRP | SYST | MANDT | /BEV1/EMGRP | MANDT |
| /BEV1/EMLGRP | MVKE | /BEV1/EMLGRP | /BEV1/EMGRP | LGGRP |
| BONUS | MVKE | BONUS | TVBO | BONUS |
| BONUS | MVKE | MANDT | TVBO | MANDT |
| DWERK | MVKE | MANDT | TVKWZ | MANDT |
| DWERK | MVKE | VKORG | TVKWZ | VKORG |
| DWERK | MVKE | VTWEG | TVKWZ | VTWEG |
| DWERK | MVKE | DWERK | TVKWZ | WERKS |
| KONDM | MVKE | KONDM | T178 | KONDM |
| KONDM | MVKE | MANDT | T178 | MANDT |
| KTGRM | MVKE | MANDT | TVKM | MANDT |
| KTGRM | MVKE | KTGRM | TVKM | KTGRM |
| LSTFL | SY | MANDT | TWLV | MANDT |
| LSTFL | MVKE | LSTFL | TWLV | LSTFL |
| LSTVZ | SY | MANDT | TWLV | MANDT |
| LSTVZ | MVKE | LSTVZ | TWLV | LSTFL |
| MANDT | MVKE | MANDT | T000 | MANDT |
| MATNR | MVKE | MANDT | MARA | MANDT |
| MATNR | MVKE | MATNR | MARA | MATNR |
| MEGRU | MVKE | MEGRU | TWMEG | MEGRU |
| MEGRU | * |  | TWMEG | MEINS |
| MEGRU | MVKE | MANDT | TWMEG | MANDT |
| MTPOS | MVKE | MANDT | TPTM | MANDT |
| MTPOS | MVKE | MTPOS | TPTM | MTPOS |
| MVGR1 | MVKE | MVGR1 | TVM1 | MVGR1 |
| MVGR1 | MVKE | MANDT | TVM1 | MANDT |
| MVGR2 | MVKE | MANDT | TVM2 | MANDT |
| MVGR2 | MVKE | MVGR2 | TVM2 | MVGR2 |
| MVGR3 | MVKE | MANDT | TVM3 | MANDT |
| MVGR3 | MVKE | MVGR3 | TVM3 | MVGR3 |
| MVGR4 | MVKE | MVGR4 | TVM4 | MVGR4 |
| MVGR4 | MVKE | MANDT | TVM4 | MANDT |
| MVGR5 | MVKE | MANDT | TVM5 | MANDT |
| MVGR5 | MVKE | MVGR5 | TVM5 | MVGR5 |
| PFLKS | MVKE | PFLKS | TWSP | PFLKS |
| PFLKS | SY | MANDT | TWSP | MANDT |
| PLGTP | SYST | MANDT | TWPT | MANDT |
| PLGTP | MVKE | PLGTP | TWPT | PLGTP |
| PMATN | MVKE | MANDT | MARA | MANDT |
| PMATN | MVKE | PMATN | MARA | MATNR |
| PRODH | MVKE | MANDT | T179 | MANDT |
| PRODH | MVKE | PRODH | T179 | PRODH |
| PROVG | MVKE | MANDT | TVPR | MANDT |
| PROVG | MVKE | PROVG | TVPR | PROVG |
| RDPRF | MVKE | MANDT | RDPR | MANDT |
| RDPRF | MVKE | DWERK | RDPR | WERKS |
| RDPRF | MVKE | RDPRF | RDPR | RDPRF |
| RDPRF | * |  | RDPR | RDZAE |
| SCHME | MVKE | MANDT | T006 | MANDT |
| SCHME | MVKE | SCHME | T006 | MSEHI |
| SSTUF | SY | MANDT | TWSS | MANDT |
| SSTUF | MVKE | SSTUF | TWSS | SSTUF |
| VERSG | MVKE | MANDT | TVSM | MANDT |
| VERSG | MVKE | VERSG | TVSM | STGMA |
| VKORG | MVKE | MANDT | TVKO | MANDT |
| VKORG | MVKE | VKORG | TVKO | VKORG |
| VMSTA | MVKE | MANDT | TVMS | MANDT |
| VMSTA | MVKE | VMSTA | TVMS | VMSTA |
| VRKME | MVKE | MANDT | T006 | MANDT |
| VRKME | MVKE | VRKME | T006 | MSEHI |
| VTWEG | MVKE | VTWEG | TVTW | VTWEG |
| VTWEG | MVKE | MANDT | TVTW | MANDT |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/mvke.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
