---
table_name: MARA
module: MM
short_description: "General Material Data"
source_url: https://leanx.eu/en/sap/table/mara.html
scraped_date: 2026-07-27
field_count: 232
key_field_count: 2
fk_relationship_count: 176
---

# MARA — General Material Data

## Overview
MARA (General Material Data) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link MARA to other SAP tables.

Table MARA contains material master data that is applicable system wide. Plant specific master data and settings can be found in table MARC

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| MATNR | Y | MATNR |  | CHAR | 18 | 0 | Material Number |
| ERSDA |  | ERSDA |  | DATS | 8 | 0 | Created On |
| ERNAM |  | ERNAM |  | CHAR | 12 | 0 | Name of Person who Created the Object |
| LAEDA |  | LAEDA |  | DATS | 8 | 0 | Date of Last Change |
| AENAM |  | AENAM |  | CHAR | 12 | 0 | Name of Person Who Changed Object |
| VPSTA |  | VPSTA |  | CHAR | 15 | 0 | Maintenance status of complete material |
| PSTAT |  | PSTAT_D |  | CHAR | 15 | 0 | Maintenance status |
| LVORM |  | LVOMA |  | CHAR | 1 | 0 | Flag Material for Deletion at Client Level |
| MTART |  | MTART | T134 | CHAR | 4 | 0 | Material Type |
| MBRSH |  | MBRSH | T137 | CHAR | 1 | 0 | Industry sector |
| MATKL |  | MATKL | T023 | CHAR | 9 | 0 | Material Group |
| BISMT |  | BISMT |  | CHAR | 18 | 0 | Old material number |
| MEINS |  | MEINS | T006 | UNIT | 3 | 0 | Base Unit of Measure |
| BSTME |  | BSTME | T006 | UNIT | 3 | 0 | Purchase Order Unit of Measure |
| ZEINR |  | DZEINR |  | CHAR | 22 | 0 | Document number (without document management system) |
| ZEIAR |  | DZEIAR |  | CHAR | 3 | 0 | Document type (without Document Management system) |
| ZEIVR |  | DZEIVR |  | CHAR | 2 | 0 | Document version (without Document Management system) |
| ZEIFO |  | DZEIFO |  | CHAR | 4 | 0 | Page format of document (without Document Management system) |
| AESZN |  | AESZN |  | CHAR | 6 | 0 | Document change number (without document management system) |
| BLATT |  | BLATT |  | CHAR | 3 | 0 | Page number of document (without Document Management system) |
| BLANZ |  | BLANZ |  | NUMC | 3 | 0 | Number of sheets (without Document Management system) |
| FERTH |  | FERTH |  | CHAR | 18 | 0 | Production/inspection memo |
| FORMT |  | FORMT |  | CHAR | 4 | 0 | Page Format of Production Memo |
| GROES |  | GROES |  | CHAR | 32 | 0 | Size/dimensions |
| WRKST |  | WRKST | TWSPR | CHAR | 48 | 0 | Basic Material |
| NORMT |  | NORMT |  | CHAR | 18 | 0 | Industry Standard Description (such as ANSI or ISO) |
| LABOR |  | LABOR | T024L | CHAR | 3 | 0 | Laboratory/design office |
| EKWSL |  | EKWSL | T405 | CHAR | 4 | 0 | Purchasing Value Key |
| BRGEW |  | BRGEW |  | QUAN | 13 | 3 | Gross Weight |
| NTGEW |  | NTGEW |  | QUAN | 13 | 3 | Net Weight |
| GEWEI |  | GEWEI | T006 | UNIT | 3 | 0 | Weight Unit |
| VOLUM |  | VOLUM |  | QUAN | 13 | 3 | Volume |
| VOLEH |  | VOLEH | T006 | UNIT | 3 | 0 | Volume unit |
| BEHVO |  | BEHVO | T144 | CHAR | 2 | 0 | Container requirements |
| RAUBE |  | RAUBE | T142 | CHAR | 2 | 0 | Storage conditions |
| TEMPB |  | TEMPB | T143 | CHAR | 2 | 0 | Temperature conditions indicator |
| DISST |  | DISST |  | CHAR | 3 | 0 | Low-Level Code |
| TRAGR |  | TRAGR | TTGR | CHAR | 4 | 0 | Transportation Group |
| STOFF |  | STOFF | MGEF | CHAR | 18 | 0 | Hazardous material number |
| SPART |  | SPART | TSPA | CHAR | 2 | 0 | Division |
| KUNNR |  | WETTB | V_KNA1WETT | CHAR | 10 | 0 | Competitor |
| EANNR |  | EANNR |  | CHAR | 13 | 0 | European Article Number (EAN) - obsolete!!!!! |
| WESCH |  | WESCH |  | QUAN | 13 | 3 | Quantity: Number of GR/GI slips to be printed |
| BWVOR |  | BWVOR | T6WP1 | CHAR | 1 | 0 | Procurement rule |
| BWSCL |  | BWSCL | TMBW1 | CHAR | 1 | 0 | Source of Supply |
| SAISO |  | SAISO | T6WSP | CHAR | 4 | 0 | Season Category |
| ETIAR |  | ETIAR | T6WP3 | CHAR | 2 | 0 | Label type |
| ETIFO |  | ETIFO | T6WP4 | CHAR | 2 | 0 | Label form |
| ENTAR |  | DUMMYENTAR |  | CHAR | 1 | 0 | Deactivated |
| EAN11 |  | EAN11 |  | CHAR | 18 | 0 | International Article Number (EAN/UPC) |
| NUMTP |  | NUMTP | TNTP | CHAR | 2 | 0 | Category of International Article Number (EAN) |
| LAENG |  | LAENG |  | QUAN | 13 | 3 | Length |
| BREIT |  | BREIT |  | QUAN | 13 | 3 | Width |
| HOEHE |  | HOEHE |  | QUAN | 13 | 3 | Height |
| MEABM |  | MEABM | T006 | UNIT | 3 | 0 | Unit of Dimension for Length/Width/Height |
| PRDHA |  | PRODH_D | T179 | CHAR | 18 | 0 | Product hierarchy |
| AEKLK |  | CK_AEKLK |  | CHAR | 1 | 0 | Stock Transfer Net Change Costing |
| CADKZ |  | CADKZ |  | CHAR | 1 | 0 | CAD Indicator |
| QMPUR |  | QMPUR |  | CHAR | 1 | 0 | QM in Procurement is Active |
| ERGEW |  | ERGEW |  | QUAN | 13 | 3 | Allowed packaging weight |
| ERGEI |  | ERGEI | T006 | UNIT | 3 | 0 | Unit of weight (allowed packaging weight) |
| ERVOL |  | ERVOL |  | QUAN | 13 | 3 | Allowed packaging volume |
| ERVOE |  | ERVOE | T006 | UNIT | 3 | 0 | Volume unit (allowed packaging volume) |
| GEWTO |  | GEWTO |  | DEC | 3 | 1 | Excess Weight Tolerance for Handling unit |
| VOLTO |  | VOLTO |  | DEC | 3 | 1 | Excess Volume Tolerance of the Handling Unit |
| VABME |  | VABME |  | CHAR | 1 | 0 | Variable Purchase Order Unit Active |
| KZREV |  | KZREV |  | CHAR | 1 | 0 | Revision Level Has Been Assigned to the Material |
| KZKFG |  | KZKFG |  | CHAR | 1 | 0 | Configurable Material |
| XCHPF |  | XCHPF |  | CHAR | 1 | 0 | Batch management requirement indicator |
| VHART |  | VHIART | TVTY | CHAR | 4 | 0 | Packaging Material Type |
| FUELG |  | FUELG |  | DEC | 3 | 0 | Maximum level (by volume) |
| STFAK |  | STFAK |  | INT2 | 5 | 0 | Stacking factor |
| MAGRV |  | MAGRV | TVEGR | CHAR | 4 | 0 | Material Group: Packaging Materials |
| BEGRU |  | BEGRU |  | CHAR | 4 | 0 | Authorization Group |
| DATAB |  | DATAB |  | DATS | 8 | 0 | Valid-From Date |
| LIQDT |  | LIQDT |  | DATS | 8 | 0 | Deletion date |
| SAISJ |  | SAISJ |  | CHAR | 4 | 0 | Season Year |
| PLGTP |  | PLGTP | TWPT | CHAR | 2 | 0 | Price Band Category |
| MLGUT |  | W_MITLEERG |  | CHAR | 1 | 0 | Empties Bill of Material |
| EXTWG |  | EXTWG | TWEW | CHAR | 18 | 0 | External Material Group |
| SATNR |  | SATNR | MARA | CHAR | 18 | 0 | Cross-Plant Configurable Material |
| ATTYP |  | ATTYP |  | CHAR | 2 | 0 | Material Category |
| KZKUP |  | KZKUPMAT |  | CHAR | 1 | 0 | Indicator: Material can be co-product |
| KZNFM |  | KZNFM |  | CHAR | 1 | 0 | Indicator: The material has a follow-up material |
| PMATA |  | PMATN | MARA | CHAR | 18 | 0 | Pricing Reference Material |
| MSTAE |  | MSTAE | T141 | CHAR | 2 | 0 | Cross-Plant Material Status |
| MSTAV |  | MSTAV | TVMS | CHAR | 2 | 0 | Cross-distribution-chain material status |
| MSTDE |  | MSTDE |  | DATS | 8 | 0 | Date from which the cross-plant material status is valid |
| MSTDV |  | MSTDV |  | DATS | 8 | 0 | Date from which the X-distr.-chain material status is valid |
| TAKLV |  | TAKLV | TSKM | CHAR | 1 | 0 | Tax classification of the material |
| RBNRM |  | RBNR | T352B | CHAR | 9 | 0 | Catalog Profile |
| MHDRZ |  | MHDRZ |  | DEC | 4 | 0 | Minimum Remaining Shelf Life |
| MHDHB |  | MHDHB |  | DEC | 4 | 0 | Total shelf life |
| MHDLP |  | MHDLP |  | DEC | 3 | 0 | Storage percentage |
| INHME |  | INHME | T006 | UNIT | 3 | 0 | Content unit |
| INHAL |  | INHAL |  | QUAN | 13 | 3 | Net contents |
| VPREH |  | VPREH |  | DEC | 5 | 0 | Comparison price unit |
| ETIAG |  | ETIAG | TWEA | CHAR | 18 | 0 | IS-R Labeling: material grouping (deactivated in 4.0) |
| INHBR |  | INHBR |  | QUAN | 13 | 3 | Gross contents |
| CMETH |  | OIB_CMETH |  | CHAR | 1 | 0 | Quantity Conversion Method |
| CUOBF |  | CUOBM |  | NUMC | 18 | 0 | Internal object number |
| KZUMW |  | KZUMW |  | CHAR | 1 | 0 | Environmentally Relevant |
| KOSCH |  | KOSCH | T190S | CHAR | 18 | 0 | Product allocation determination procedure |
| SPROF |  | SPROF |  | CHAR | 1 | 0 | Pricing profile for variants |
| NRFHG |  | NRFHG |  | CHAR | 1 | 0 | Material qualifies for discount in kind |
| MFRPN |  | MFRPN |  | CHAR | 40 | 0 | Manufacturer Part Number |
| MFRNR |  | MFRNR | LFA1 | CHAR | 10 | 0 | Number of a Manufacturer |
| BMATN |  | MPMAT | MARA | CHAR | 18 | 0 | Number of firm's own (internal) inventory-managed material |
| MPROF |  | MPROF | TMPPF | CHAR | 4 | 0 | Manufacturer Part Profile |
| KZWSM |  | KZWSO |  | CHAR | 1 | 0 | Units of measure usage |
| SAITY |  | SAITY | T6WSA | CHAR | 2 | 0 | Rollout in a Season |
| PROFL |  | ADGE_PROFL | TDG41 | CHAR | 3 | 0 | Dangerous Goods Indicator Profile |
| IHIVI |  | ADGE_IHIVI |  | CHAR | 1 | 0 | Indicator: Highly Viscous |
| ILOOS |  | ADGE_ILOOS |  | CHAR | 1 | 0 | Indicator: In Bulk/Liquid |
| SERLV |  | SERLV |  | CHAR | 1 | 0 | Level of Explicitness for Serial Number |
| KZGVH |  | KZGVH |  | CHAR | 1 | 0 | Packaging Material is Closed Packaging |
| XGCHP |  | XGCHP |  | CHAR | 1 | 0 | Indicator: Approved batch record required |
| KZEFF |  | CC_MTEFF |  | CHAR | 1 | 0 | Assign effectivity parameter values/ override change numbers |
| COMPL |  | CSCP_COMP_LVL | TCSCP_COMP_LVL | NUMC | 2 | 0 | Material completion level |
| IPRKZ |  | DATTP |  | CHAR | 1 | 0 | Period Indicator for Shelf Life Expiration Date |
| RDMHD |  | RDMHD |  | CHAR | 1 | 0 | Rounding rule for calculation of SLED |
| PRZUS |  | PRZUS |  | CHAR | 1 | 0 | Indicator: Product composition printed on packaging |
| MTPOS_MARA |  | MTPOS_MARA | TPTM | CHAR | 4 | 0 | General item category group |
| BFLME |  | BFLME |  | CHAR | 1 | 0 | Generic Material with Logistical Variants |
| MATFI |  | MATFI |  | CHAR | 1 | 0 | Material Is Locked |
| CMREL |  | DE_CM_RELEVANCE_FLAG |  | CHAR | 1 | 0 | Relevant for Configuration Management |
| BBTYP |  | BBTYP |  | CHAR | 1 | 0 | Assortment List Type |
| SLED_BBD |  | SLED_BBD |  | CHAR | 1 | 0 | Expiration Date |
| GTIN_VARIANT |  | GTIN_VARIANT |  | CHAR | 2 | 0 | Global Trade Item Number Variant |
| GENNR |  | WSTR_SATNR_PP | MARA | CHAR | 18 | 0 | Material Number of the Generic Material in Prepack Materials |
| RMATP |  | PL_RMATP | MARA | CHAR | 18 | 0 | Reference material for materials packed in same way |
| GDS_RELEVANT |  | GDS_RELEVANT |  | CHAR | 1 | 0 | Indicator: Global Data Synchronization-Relevant |
| WEORA |  | WEORA |  | CHAR | 1 | 0 | Acceptance At Origin |
| HUTYP_DFLT |  | CIFHUTYPDF | THUTYP | CHAR | 4 | 0 | Standard HU Type |
| PILFERABLE |  | CIFPILFRBL |  | CHAR | 1 | 0 | Pilferable |
| WHSTC |  | CIFWHSTC | TWHSTC | CHAR | 2 | 0 | Warehouse Storage Condition |
| WHMATGR |  | CIFWHMATGR | TWHMATGR | CHAR | 4 | 0 | Warehouse Material Group |
| HNDLCODE |  | CIFHDLCODE | THNDLCD | CHAR | 4 | 0 | Handling Indicator |
| HAZMAT |  | CIFHAZMAT |  | CHAR | 1 | 0 | Relevant for Hazardous Substances |
| HUTYP |  | CIFHUTYP | THUTYP | CHAR | 4 | 0 | Handling Unit Type |
| TARE_VAR |  | CIFTAREVAR |  | CHAR | 1 | 0 | Variable Tare Weight |
| MAXC |  | CIFMAXC |  | DEC | 15 | 3 | Maximum Allowed Capacity of Packaging Material |
| MAXC_TOL |  | CIFMAXCTOL |  | DEC | 3 | 1 | Overcapacity Tolerance of the Handling Unit |
| MAXL |  | CIFMAXL |  | QUAN | 15 | 3 | Maximum Packing Length of Packaging Material |
| MAXB |  | CIFMAXB |  | QUAN | 15 | 3 | Maximum Packing Width of Packaging Material |
| MAXH |  | CIFMAXH |  | QUAN | 15 | 3 | Maximum Packing Height of Packaging Material |
| MAXDIM_UOM |  | CIFMAXDUOM | T006 | UNIT | 3 | 0 | Unit of Measure for Maximum Packing Length/Width/Height |
| HERKL |  | HERKL | T005 | CHAR | 3 | 0 | Country of origin of the material |
| MFRGR |  | MFRGR | TMFG | CHAR | 8 | 0 | Material freight group |
| QQTIME |  | CIFQQTIME |  | QUAN | 3 | 0 | Quarantine Period |
| QQTIMEUOM |  | CIFQQTIMEUOM | T006 | UNIT | 3 | 0 | Time Unit for Quarantine Period |
| QGRP |  | CIFQGRP | TQGRP | CHAR | 4 | 0 | Quality Inspection Group |
| SERIAL |  | CIFSERIAL | TSERIAL | CHAR | 4 | 0 | Serial Number Profile |
| PS_SMARTFORM |  | CIFPSSFNAME | STXFADM | CHAR | 30 | 0 | Form Name |
| LOGUNIT |  | CIFLOGUNIT | MARM | UNIT | 3 | 0 | EWM CW: Logistics Unit of Measure |
| CWQREL |  | CIFCWQREL |  | CHAR | 1 | 0 | EWM CW: Material Is a Catch Weight Material |
| CWQPROC |  | CIFCWQPROC | TCWQPROC | CHAR | 2 | 0 | EWM CW: Catch Weight Profile for Entering CW Quantity |
| CWQTOLGR |  | CIFCWQTOLGR | TCWQTOLGR | CHAR | 9 | 0 | EWM-CW: Catch Weight Tolerance Group for EWM |
| ADPROF |  | CIFADPROF | TAPROF | CHAR | 3 | 0 | Adjustment Profile |
| IPMIPPRODUCT |  | CRM_PRODUCT_ID_IP |  | CHAR | 40 | 0 | ID for an Intellectual Property (CRM Product) |
| ALLOW_PMAT_IGNO |  | WPM_ALLOW_PMAT_IGNO_MAT |  | CHAR | 1 | 0 | Variant Price Allowed (for Material Master) |
| MEDIUM |  | MEDIU | T372M | CHAR | 6 | 0 | Medium |
| COMMODITY |  | TBA_STOEFFCHEN | TBAC_PHYSCOMM | CHAR | 18 | 0 | Physical Commodity |
| ANIMAL_ORIGIN |  | WRF_ANIMAL_ORIGIN_FLAG |  | CHAR | 1 | 0 | Indicator: Contains Non-Textile Parts of Animal Origin |
| TEXTILE_COMP_IND |  | WRF_TEXTL_COMP_IND |  | CHAR | 1 | 0 | Indicator: New Textile Composition Function |
| ANP |  | J_1BANP | J_1BTANP | NUMC | 9 | 0 | ANP Code |
| /BEV1/LULEINH |  | /BEV1/LULEINH |  | NUMC | 8 | 0 | Loading Units |
| /BEV1/LULDEGRP |  | /BEV1/LULDEGRP | /BEV1/LUT906 | CHAR | 3 | 0 | Loading Unit Group: IS Beverage |
| /BEV1/NESTRUCCAT |  | /BEV1/NESTRUC_CAT |  | CHAR | 1 | 0 | Structure Category for Material Relationship |
| /CWM/XCWMAT |  | /CWM/XCWMAT |  | CHAR | 1 | 0 | Material Is Activated for Catch Weight |
| /CWM/VALUM |  | /CWM/VALUM |  | UNIT | 3 | 0 | Valuation Unit of Measure |
| /CWM/TOLGR |  | /CWM/TOLGR | /CWM/TOLGROUP | CHAR | 9 | 0 | Tolerance Group for Catch Weight Management |
| /CWM/TARA |  | /CWM/TARA |  | CHAR | 1 | 0 | Consider Complete Tare for each Reference Unit of Measure |
| /CWM/TARUM |  | /CWM/TARUM | T006 | UNIT | 3 | 0 | Reference Unit of Measure for the TARE Calculation |
| /DSD/SL_TOLTYP |  | /DSD/SL_TOLTYP_ID | /DSD/SL_TGTYP | CHAR | 4 | 0 | Tolerance Type ID |
| /DSD/SV_CNT_GRP |  | /DSD/SV_COUNT_GROUP | /DSD/SV_CNTGR | CHAR | 10 | 0 | Counting Group |
| /DSD/VC_GROUP |  | /DSD/VC_GROUP | /DSD/VC_GRP | CHAR | 6 | 0 | DSD Grouping |
| /VSO/R_TILT_IND |  | /VSO/M_TILT_IND |  | CHAR | 1 | 0 | Material may be Tilted (Vehicle Space Optimization) |
| /VSO/R_STACK_IND |  | /VSO/M_STACK_IND |  | CHAR | 1 | 0 | Stacking not Allowed (VSO) |
| /VSO/R_BOT_IND |  | /VSO/M_BOTTOM_IND |  | CHAR | 1 | 0 | Bottom Layer (Vehicle Space Optimization) |
| /VSO/R_TOP_IND |  | /VSO/M_TOP_IND |  | CHAR | 1 | 0 | Top Layer (VSO) |
| /VSO/R_STACK_NO |  | /VSO/M_STACK_NO |  | NUMC | 3 | 0 | Stacking Factor (Vehicle Space Optimization) |
| /VSO/R_PAL_IND |  | /VSO/M_PALLET_IND |  | CHAR | 1 | 0 | Load without Packaging Material (VSO) |
| /VSO/R_PAL_OVR_D |  | /VSO/R_PAL_OVR_D |  | QUAN | 13 | 3 | Permissible Overhang (Depth) of Packaging Material (VSO) |
| /VSO/R_PAL_OVR_W |  | /VSO/R_PAL_OVR_W |  | QUAN | 13 | 3 | Permissible Overhang (Width) of Shipping Material (VSO) |
| /VSO/R_PAL_B_HT |  | /VSO/R_PAL_BIN_HGT |  | QUAN | 13 | 3 | Maximum Stacking Height of the Packaging Material (VSO) |
| /VSO/R_PAL_MIN_H |  | /VSO/R_PAL_MIN_HT |  | QUAN | 13 | 3 | Minimum Stacking Height of the Packaging Material (VSO) |
| /VSO/R_TOL_B_HT |  | /VSO/R_TOL_BIN_HT |  | QUAN | 13 | 3 | Tolerance to Exceed the Max. Stacking Height (VSO) |
| /VSO/R_NO_P_GVH |  | /VSO/M_ANZ_PER_GVH |  | NUMC | 2 | 0 | Number of Materials for each Closed PKM (VSO) |
| /VSO/R_QUAN_UNIT |  | /VSO/R_QUAN_UNIT |  | UNIT | 3 | 0 | Unit of Measure Vehicle Space Optimization |
| /VSO/R_KZGVH_IND |  | /VSO/M_KZGVH_IND |  | CHAR | 1 | 0 | Closed Packaging Material Required (VSO) |
| PACKCODE |  | CBUNE_PACODE | CCUNC121 | CHAR | 10 | 0 | Packaging Code |
| DG_PACK_STATUS |  | ADGE_DG_PACK_STATUS | TDG101 | CHAR | 10 | 0 | Dangerous Goods Packaging Status |
| MCOND |  | DFPS_MCOND |  | CHAR | 1 | 0 | Material Condition Management |
| RETDELC |  | DFPS_RETDELC |  | CHAR | 1 | 0 | Return Code |
| LOGLEV_RETO |  | DFPS_LOGLEV_RETO |  | CHAR | 1 | 0 | Return to Logistics Level |
| NSNID |  | DFPS_NSNID |  | CHAR | 9 | 0 | NATO Stock Number |
| ADSPC_SPC |  | ADSPC_SPC |  | NUMC | 1 | 0 | Spare Part Class Code |
| IMATN |  | IMATN |  | CHAR | 18 | 0 | FFF class |
| PICNUM |  | PIC_PICNUM_SUS |  | CHAR | 18 | 0 | Supersession chain number |
| BSTAT |  | WRFBSTAT | WRFMATBSTAT | CHAR | 2 | 0 | Creation Status - Seasonal Procurement |
| COLOR_ATINN |  | WRF_COLOR_ATINN |  | NUMC | 10 | 0 | Internal Charactieristic Number for Color Characteristics |
| SIZE1_ATINN |  | WRF_SIZE1_ATINN |  | NUMC | 10 | 0 | Internal Char. Number for Characteristics for Main Sizes |
| SIZE2_ATINN |  | WRF_SIZE2_ATINN |  | NUMC | 10 | 0 | Internal Char. Number for Characteristics for Second Sizes |
| COLOR |  | WRF_COLOR |  | CHAR | 18 | 0 | Characteristic Value for Colors of Variants |
| SIZE1 |  | WRF_SIZE1 |  | CHAR | 18 | 0 | Characteristic Value for Main Sizes of Variants |
| SIZE2 |  | WRF_SIZE2 |  | CHAR | 18 | 0 | Characteristic Value for Second Size for Variants |
| FREE_CHAR |  | WRF_FREE_CHAR |  | CHAR | 18 | 0 | Characteristic Value for Evaluation Purposes |
| CARE_CODE |  | WRF_CARE_CODE |  | CHAR | 16 | 0 | Care Codes (such as Washing Code, Ironing Code, etc.) |
| BRAND_ID |  | WRF_BRAND_ID | WRF_BRANDS | CHAR | 4 | 0 | Brand |
| FIBER_CODE1 |  | WRF_FIBER_CODE_1 | WRF_FIBER_CODES | CHAR | 3 | 0 | Fiber Code for Textiles (Component 1) |
| FIBER_PART1 |  | WRF_FIBER_PART_1 |  | NUMC | 3 | 0 | Percentage Share of Fiber (Component 1) |
| FIBER_CODE2 |  | WRF_FIBER_CODE_2 | WRF_FIBER_CODES | CHAR | 3 | 0 | Fiber Code for Textiles (Component 2) |
| FIBER_PART2 |  | WRF_FIBER_PART_2 |  | NUMC | 3 | 0 | Percentage Share of Fiber (Component 2) |
| FIBER_CODE3 |  | WRF_FIBER_CODE_3 | WRF_FIBER_CODES | CHAR | 3 | 0 | Fiber Code for Textiles (Component 3) |
| FIBER_PART3 |  | WRF_FIBER_PART_3 |  | NUMC | 3 | 0 | Percentage Share of Fiber (Component 3) |
| FIBER_CODE4 |  | WRF_FIBER_CODE_4 | WRF_FIBER_CODES | CHAR | 3 | 0 | Fiber Code for Textiles (Component 4) |
| FIBER_PART4 |  | WRF_FIBER_PART_4 |  | NUMC | 3 | 0 | Percentage Share of Fiber (Component 4) |
| FIBER_CODE5 |  | WRF_FIBER_CODE_5 | WRF_FIBER_CODES | CHAR | 3 | 0 | Fiber Code for Textiles (Component 5) |
| FIBER_PART5 |  | WRF_FIBER_PART_5 |  | NUMC | 3 | 0 | Percentage Share of Fiber (Component 5) |
| FASHGRD |  | FASHGRD | T6WFG | CHAR | 4 | 0 | Fashion Grade |
| COBJID |  | HROBJID |  | NUMC | 8 | 0 | Object ID |
| COTYPE |  | OTYPE |  | CHAR | 2 | 0 | Object Type |
| OIGROUPNAM |  | OIG_PCG | TOIGAP | CHAR | 8 | 0 | TD product group |
| OITRIND |  | OIH_TRIND |  | CHAR | 1 | 0 | Transfer sign for plant-to-plant transfers |
| OIHMTXGR |  | OIH_J1B_MTXGR | OIH2M_J1B | CHAR | 4 | 0 | Material tax group |
| ZFDB_NDC |  | ZFDB_NDC |  | CHAR | 11 | 0 | SMX: FDB National Drug Code (NDC) Stored Raw |
| ZSMX_CMATN |  | ZSMX_CMATN |  | CHAR | 18 | 0 | SMX: Clinical System MedID |
| ZSMX_FMLKZ |  | ZSMX_FMLKZ |  | CHAR | 1 | 0 | SMX: Formulary Indicator |
| ZSMX_KNSKZ |  | ZSMX_KNSKZ |  | CHAR | 1 | 0 | SMX: Preservative Free Indicator |
| ZSMX_VRTKZ |  | ZSMX_VRTKZ |  | CHAR | 1 | 0 | SMX: On Contract Indicator |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| /BEV1/LULDEGRP | MARA | MANDT | /BEV1/LUT906 | MANDT |
| /BEV1/LULDEGRP | MARA | /BEV1/LULDEGRP | /BEV1/LUT906 | /BEV1/LULDEGRP |
| /CWM/TARUM | SYST | MANDT | T006 | MANDT |
| /CWM/TARUM | MARA | /CWM/TARUM | T006 | MSEHI |
| /CWM/TOLGR | SYST | MANDT | /CWM/TOLGROUP | MANDT |
| /CWM/TOLGR | MARA | /CWM/TOLGR | /CWM/TOLGROUP | /CWM/TOLGR |
| /DSD/SL_TOLTYP | SYST | MANDT | /DSD/SL_TGTYP | CLIENT |
| /DSD/SL_TOLTYP | MARA | /DSD/SL_TOLTYP | /DSD/SL_TGTYP | TOLTYP_ID |
| /DSD/SV_CNT_GRP | SYST | MANDT | /DSD/SV_CNTGR | CLIENT |
| /DSD/SV_CNT_GRP | MARA | /DSD/SV_CNT_GRP | /DSD/SV_CNTGR | COUNT_GROUP |
| /DSD/VC_GROUP | SYST | MANDT | /DSD/VC_GRP | MANDT |
| /DSD/VC_GROUP | MARA | /DSD/VC_GROUP | /DSD/VC_GRP | GRP |
| ADPROF | SYST | MANDT | TAPROF | MANDT |
| ADPROF | MARA | ADPROF | TAPROF | ADPROF |
| ANP | SYST | MANDT | J_1BTANP | MANDT |
| ANP | MARA | ANP | J_1BTANP | J_1BANP |
| BEHVO | MARA | MANDT | T144 | MANDT |
| BEHVO | MARA | BEHVO | T144 | BEHVO |
| BMATN | SYST | MANDT | MARA | MANDT |
| BMATN | MARA | BMATN | MARA | MATNR |
| BRAND_ID | SYST | MANDT | WRF_BRANDS | MANDT |
| BRAND_ID | MARA | BRAND_ID | WRF_BRANDS | BRAND_ID |
| BSTAT | SYST | MANDT | WRFMATBSTAT | MANDT |
| BSTAT | MARA | BSTAT | WRFMATBSTAT | BSTAT |
| BSTME | MARA | MANDT | T006 | MANDT |
| BSTME | MARA | BSTME | T006 | MSEHI |
| BWSCL | SY | MANDT | TMBW1 | MANDT |
| BWSCL | MARA | BWSCL | TMBW1 | BWSCL |
| BWVOR | SYST | MANDT | T6WP1 | MANDT |
| BWVOR | MARA | BWVOR | T6WP1 | BWVOR |
| COMMODITY | MARA | COMMODITY | TBAC_PHYSCOMM | COMMODITY |
| COMMODITY | SYST | MANDT | TBAC_PHYSCOMM | CLIENT |
| COMPL | MARA | MANDT | TCSCP_COMP_LVL | MANDT |
| COMPL | MARA | COMPL | TCSCP_COMP_LVL | COMP_LEVEL |
| CWQPROC | SYST | MANDT | TCWQPROC | MANDT |
| CWQPROC | MARA | CWQPROC | TCWQPROC | CWQPROC |
| CWQTOLGR | SYST | MANDT | TCWQTOLGR | MANDT |
| CWQTOLGR | MARA | CWQTOLGR | TCWQTOLGR | CWQTOLGR |
| DG_PACK_STATUS | SYST | MANDT | TDG101 | MANDT |
| DG_PACK_STATUS | MARA | DG_PACK_STATUS | TDG101 | DG_PACK_STATUS |
| EKWSL | MARA | EKWSL | T405 | EKWSL |
| EKWSL | MARA | MANDT | T405 | MANDT |
| ERGEI | MARA | MANDT | T006 | MANDT |
| ERGEI | MARA | ERGEI | T006 | MSEHI |
| ERVOE | MARA | MANDT | T006 | MANDT |
| ERVOE | MARA | ERVOE | T006 | MSEHI |
| ETIAG | SY | MANDT | TWEA | MANDT |
| ETIAG | MARA | ETIAG | TWEA | ARTGR |
| ETIAR | MARA | MANDT | T6WP3 | MANDT |
| ETIAR | MARA | ETIAR | T6WP3 | ETIAR |
| ETIFO | MARA | MANDT | T6WP4 | MANDT |
| ETIFO | MARA | ETIFO | T6WP4 | ETIFO |
| EXTWG | MARA | MANDT | TWEW | MANDT |
| EXTWG | MARA | EXTWG | TWEW | EXTWG |
| FASHGRD | MARA | MANDT | T6WFG | MANDT |
| FASHGRD | MARA | FASHGRD | T6WFG | FASHGRD |
| FIBER_CODE1 | SYST | MANDT | WRF_FIBER_CODES | MANDT |
| FIBER_CODE1 | MARA | FIBER_CODE1 | WRF_FIBER_CODES | FIBER_CODE |
| FIBER_CODE2 | SYST | MANDT | WRF_FIBER_CODES | MANDT |
| FIBER_CODE2 | MARA | FIBER_CODE2 | WRF_FIBER_CODES | FIBER_CODE |
| FIBER_CODE3 | MARA | FIBER_CODE3 | WRF_FIBER_CODES | FIBER_CODE |
| FIBER_CODE3 | SYST | MANDT | WRF_FIBER_CODES | MANDT |
| FIBER_CODE4 | SYST | MANDT | WRF_FIBER_CODES | MANDT |
| FIBER_CODE4 | MARA | FIBER_CODE4 | WRF_FIBER_CODES | FIBER_CODE |
| FIBER_CODE5 | SYST | MANDT | WRF_FIBER_CODES | MANDT |
| FIBER_CODE5 | MARA | FIBER_CODE5 | WRF_FIBER_CODES | FIBER_CODE |
| GENNR | SYST | MANDT | MARA | MANDT |
| GENNR | MARA | GENNR | MARA | MATNR |
| GEWEI | MARA | GEWEI | T006 | MSEHI |
| GEWEI | MARA | MANDT | T006 | MANDT |
| HERKL | MARA | HERKL | T005 | LAND1 |
| HERKL | SYST | MANDT | T005 | MANDT |
| HNDLCODE | SYST | MANDT | THNDLCD | MANDT |
| HNDLCODE | MARA | HNDLCODE | THNDLCD | HNDLCODE |
| HUTYP | SYST | MANDT | THUTYP | MANDT |
| HUTYP | MARA | HUTYP | THUTYP | HUTYP |
| HUTYP_DFLT | MARA | HUTYP_DFLT | THUTYP | HUTYP |
| HUTYP_DFLT | SYST | MANDT | THUTYP | MANDT |
| INHME | SY | MANDT | T006 | MANDT |
| INHME | MARA | INHME | T006 | MSEHI |
| KOSCH | MARA | KOSCH | T190S | KOSCH |
| KOSCH | SYST | MANDT | T190S | MANDT |
| KUNNR | MARA | MANDT | V_KNA1WETT | MANDT |
| KUNNR | MARA | KUNNR | V_KNA1WETT | KUNNR |
| LABOR | MARA | LABOR | T024L | LABOR |
| LABOR | MARA | MANDT | T024L | MANDT |
| LOGUNIT | SYST | MANDT | MARM | MANDT |
| LOGUNIT | MARA | MATNR | MARM | MATNR |
| LOGUNIT | MARA | LOGUNIT | MARM | MEINH |
| MAGRV | SYST | MANDT | TVEGR | MANDT |
| MAGRV | MARA | MAGRV | TVEGR | MAGRV |
| MANDT | MARA | MANDT | T000 | MANDT |
| MATKL | MARA | MANDT | T023 | MANDT |
| MATKL | MARA | MATKL | T023 | MATKL |
| MAXDIM_UOM | SYST | MANDT | T006 | MANDT |
| MAXDIM_UOM | MARA | MAXDIM_UOM | T006 | MSEHI |
| MBRSH | MARA | MANDT | T137 | MANDT |
| MBRSH | MARA | MBRSH | T137 | MBRSH |
| MEABM | MARA | MEABM | T006 | MSEHI |
| MEABM | MARA | MANDT | T006 | MANDT |
| MEDIUM | SYST | MANDT | T372M | MANDT |
| MEDIUM | MARA | MEDIUM | T372M | MEDIU |
| MEINS | MARA | MANDT | T006 | MANDT |
| MEINS | MARA | MEINS | T006 | MSEHI |
| MFRGR | SYST | MANDT | TMFG | MANDT |
| MFRGR | MARA | MFRGR | TMFG | MFRGR |
| MFRNR | MARA | MFRNR | LFA1 | LIFNR |
| MFRNR | SYST | MANDT | LFA1 | MANDT |
| MPROF | SYST | MANDT | TMPPF | MANDT |
| MPROF | MARA | MPROF | TMPPF | MPROF |
| MSTAE | MARA | MSTAE | T141 | MMSTA |
| MSTAE | SY | MANDT | T141 | MANDT |
| MSTAV | SY | MANDT | TVMS | MANDT |
| MSTAV | MARA | MSTAV | TVMS | VMSTA |
| MTART | MARA | MANDT | T134 | MANDT |
| MTART | MARA | MTART | T134 | MTART |
| MTPOS_MARA | SYST | MANDT | TPTM | MANDT |
| MTPOS_MARA | MARA | MTPOS_MARA | TPTM | MTPOS |
| NUMTP | MARA | MANDT | TNTP | MANDT |
| NUMTP | MARA | NUMTP | TNTP | NUMTP |
| OIGROUPNAM | MARA | OIGROUPNAM | TOIGAP | GROUPNAME |
| OIGROUPNAM | MARA | MANDT | TOIGAP | CLIENT |
| OIHMTXGR | SY | MANDT | OIH2M_J1B | MANDT |
| OIHMTXGR | MARA | OIHMTXGR | OIH2M_J1B | OIHMTXGR |
| PACKCODE | ' ' |  | CCUNC121 | LWDG |
| PACKCODE | MARA | PACKCODE | CCUNC121 | PACKCODE |
| PACKCODE | SYST | MANDT | CCUNC121 | MANDT |
| PLGTP | SY | MANDT | TWPT | MANDT |
| PLGTP | MARA | PLGTP | TWPT | PLGTP |
| PMATA | MARA | PMATA | MARA | MATNR |
| PMATA | SY | MANDT | MARA | MANDT |
| PRDHA | MARA | MANDT | T179 | MANDT |
| PRDHA | MARA | PRDHA | T179 | PRODH |
| PROFL | MARA | PROFL | TDG41 | PROFL |
| PROFL | SYST | MANDT | TDG41 | MANDT |
| PS_SMARTFORM | MARA | PS_SMARTFORM | STXFADM | FORMNAME |
| QGRP | SYST | MANDT | TQGRP | MANDT |
| QGRP | MARA | QGRP | TQGRP | QGRP |
| QQTIMEUOM | SYST | MANDT | T006 | MANDT |
| QQTIMEUOM | MARA | QQTIMEUOM | T006 | MSEHI |
| RAUBE | MARA | MANDT | T142 | MANDT |
| RAUBE | MARA | RAUBE | T142 | RAUBE |
| RBNRM | SY | MANDT | T352B | MANDT |
| RBNRM | MARA | RBNRM | T352B | RBNR |
| RMATP | SYST | MANDT | MARA | MANDT |
| RMATP | MARA | RMATP | MARA | MATNR |
| SAISO | MARA | MANDT | T6WSP | MANDT |
| SAISO | MARA | SAISO | T6WSP | SAISO |
| SAITY | MARA | SAITY | T6WSA | SAITY |
| SAITY | SYST | MANDT | T6WSA | MANDT |
| SATNR | SY | MANDT | MARA | MANDT |
| SATNR | MARA | SATNR | MARA | MATNR |
| SERIAL | MARA | SERIAL | TSERIAL | SERIAL |
| SERIAL | SYST | MANDT | TSERIAL | MANDT |
| SPART | MARA | SPART | TSPA | SPART |
| SPART | MARA | MANDT | TSPA | MANDT |
| STOFF | * |  | MGEF | REGKZ |
| STOFF | SY | MANDT | MGEF | MANDT |
| STOFF | MARA | STOFF | MGEF | STOFF |
| TAKLV | SY | MANDT | TSKM | MANDT |
| TAKLV | * |  | TSKM | TATYP |
| TAKLV | MARA | TAKLV | TSKM | TAXKM |
| TEMPB | MARA | MANDT | T143 | MANDT |
| TEMPB | MARA | TEMPB | T143 | TEMPB |
| TRAGR | MARA | MANDT | TTGR | MANDT |
| TRAGR | MARA | TRAGR | TTGR | TRAGR |
| VHART | SYST | MANDT | TVTY | MANDT |
| VHART | MARA | VHART | TVTY | TRATY |
| VOLEH | MARA | MANDT | T006 | MANDT |
| VOLEH | MARA | VOLEH | T006 | MSEHI |
| WHMATGR | SYST | MANDT | TWHMATGR | MANDT |
| WHMATGR | MARA | WHMATGR | TWHMATGR | WHMATGR |
| WHSTC | MARA | WHSTC | TWHSTC | WHSTC |
| WHSTC | SYST | MANDT | TWHSTC | MANDT |
| WRKST | SYST | MANDT | TWSPR | MANDT |
| WRKST | MARA | WRKST | TWSPR | WRKST |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/mara.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
