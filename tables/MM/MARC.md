---
table_name: MARC
module: MM
short_description: "Plant Data for Material"
source_url: https://leanx.eu/en/sap/table/marc.html
scraped_date: 2026-07-27
field_count: 229
key_field_count: 3
fk_relationship_count: 191
---

# MARC — Plant Data for Material

## Overview
MARC (Plant Data for Material) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link MARC to other SAP tables.

Table MARC contains material master data specific to a given plant. In SAP a plant is an organizational unit that an enterprise according to production, procurement, maintenance, and materials planning aspects. It is a place where either materials are produced or goods and services provided.

System wide material master data is stored in table MARA

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| MATNR | Y | MATNR | MARA | CHAR | 18 | 0 | Material Number |
| WERKS | Y | WERKS_D | T001W | CHAR | 4 | 0 | Plant |
| PSTAT |  | PSTAT_D |  | CHAR | 15 | 0 | Maintenance status |
| LVORM |  | LVOWK |  | CHAR | 1 | 0 | Flag Material for Deletion at Plant Level |
| BWTTY |  | BWTTY_D | T149C | CHAR | 1 | 0 | Valuation Category |
| XCHAR |  | XCHAR |  | CHAR | 1 | 0 | Batch management indicator (internal) |
| MMSTA |  | MMSTA | T141 | CHAR | 2 | 0 | Plant-Specific Material Status |
| MMSTD |  | MMSTD |  | DATS | 8 | 0 | Date from which the plant-specific material status is valid |
| MAABC |  | MAABC | TMABC | CHAR | 1 | 0 | ABC Indicator |
| KZKRI |  | KZKRI |  | CHAR | 1 | 0 | Indicator: Critical part |
| EKGRP |  | EKGRP | T024 | CHAR | 3 | 0 | Purchasing Group |
| AUSME |  | AUSME | T006 | UNIT | 3 | 0 | Unit of issue |
| DISPR |  | DISPR | MDIP | CHAR | 4 | 0 | Material: MRP profile |
| DISMM |  | DISMM | T438A | CHAR | 2 | 0 | MRP Type |
| DISPO |  | DISPO | T024D | CHAR | 3 | 0 | MRP Controller (Materials Planner) |
| KZDIE |  | KZDIE |  | CHAR | 1 | 0 | Indicator: MRP controller is buyer (deactivated) |
| PLIFZ |  | PLIFZ |  | DEC | 3 | 0 | Planned Delivery Time in Days |
| WEBAZ |  | WEBAZ |  | DEC | 3 | 0 | Goods Receipt Processing Time in Days |
| PERKZ |  | PERKZ |  | CHAR | 1 | 0 | Period Indicator |
| AUSSS |  | AUSSS |  | DEC | 5 | 2 | Assembly scrap in percent |
| DISLS |  | DISLS | T439A | CHAR | 2 | 0 | Lot size (materials planning) |
| BESKZ |  | BESKZ |  | CHAR | 1 | 0 | Procurement Type |
| SOBSL |  | SOBSL | T460A | CHAR | 2 | 0 | Special procurement type |
| MINBE |  | MINBE |  | QUAN | 13 | 3 | Reorder Point |
| EISBE |  | EISBE |  | QUAN | 13 | 3 | Safety Stock |
| BSTMI |  | BSTMI |  | QUAN | 13 | 3 | Minimum Lot Size |
| BSTMA |  | BSTMA |  | QUAN | 13 | 3 | Maximum Lot Size |
| BSTFE |  | BSTFE |  | QUAN | 13 | 3 | Fixed lot size |
| BSTRF |  | BSTRF |  | QUAN | 13 | 3 | Rounding value for purchase order quantity |
| MABST |  | MABST |  | QUAN | 13 | 3 | Maximum stock level |
| LOSFX |  | LOSFX |  | CURR | 11 | 2 | Ordering costs |
| SBDKZ |  | SBDKZ |  | CHAR | 1 | 0 | Dependent requirements ind. for individual and coll. reqmts |
| LAGPR |  | LAGPR | T439L | CHAR | 1 | 0 | Storage costs indicator |
| ALTSL |  | ALTSL |  | CHAR | 1 | 0 | Method for Selecting Alternative Bills of Material |
| KZAUS |  | KZAUS |  | CHAR | 1 | 0 | Discontinuation indicator |
| AUSDT |  | AUSDT |  | DATS | 8 | 0 | Effective-Out Date |
| NFMAT |  | NFMAT | MARA | CHAR | 18 | 0 | Follow-Up Material |
| KZBED |  | KZBED |  | CHAR | 1 | 0 | Indicator for Requirements Grouping |
| MISKZ |  | MISKZ |  | CHAR | 1 | 0 | Mixed MRP indicator |
| FHORI |  | FHORI | T436A | CHAR | 3 | 0 | Scheduling Margin Key for Floats |
| PFREI |  | PFREI |  | CHAR | 1 | 0 | Indicator: automatic fixing of planned orders |
| FFREI |  | FFREI |  | CHAR | 1 | 0 | Release indicator for production orders |
| RGEKZ |  | RGEKM |  | CHAR | 1 | 0 | Indicator: Backflush |
| FEVOR |  | FEVOR | T024F | CHAR | 3 | 0 | Production Supervisor |
| BEARZ |  | BEARZ |  | DEC | 5 | 2 | Processing time |
| RUEZT |  | RUEZT |  | DEC | 5 | 2 | Setup and teardown time |
| TRANZ |  | TRANZ |  | DEC | 5 | 2 | Interoperation time |
| BASMG |  | BASMG |  | QUAN | 13 | 3 | Base quantity |
| DZEIT |  | DZEIT |  | DEC | 3 | 0 | In-house production time |
| MAXLZ |  | MAXLZ |  | DEC | 5 | 0 | Maximum Storage Period |
| LZEIH |  | LZEIH | T006 | UNIT | 3 | 0 | Unit for maximum storage period |
| KZPRO |  | KZPRO |  | CHAR | 1 | 0 | Indicator: withdrawal of stock from production bin |
| GPMKZ |  | GPMKZ |  | CHAR | 1 | 0 | Indicator: Material Included in Rough-Cut Planning |
| UEETO |  | UEETO |  | DEC | 3 | 1 | Overdelivery tolerance limit |
| UEETK |  | UEETK |  | CHAR | 1 | 0 | Indicator: Unlimited Overdelivery Allowed |
| UNETO |  | UNETO |  | DEC | 3 | 1 | Underdelivery tolerance limit |
| WZEIT |  | WZEIT |  | DEC | 3 | 0 | Total replenishment lead time (in workdays) |
| ATPKZ |  | ATPKZ |  | CHAR | 1 | 0 | Replacement part |
| VZUSL |  | VZUSL |  | DEC | 5 | 2 | Surcharge factor for cost in percent |
| HERBL |  | HERBL |  | CHAR | 2 | 0 | State of manufacture |
| INSMK |  | INSMK_MAT |  | CHAR | 1 | 0 | Post to Inspection Stock |
| SPROZ |  | SPROZ |  | DEC | 3 | 1 | Sample for quality inspection (in %) (deactivated) |
| QUAZT |  | QUAZT |  | DEC | 3 | 0 | Quarantine period (deactivated) |
| SSQSS |  | QSSPUR | TQ08 | CHAR | 8 | 0 | Control Key for Quality Management in Procurement |
| MPDAU |  | MPDAU |  | DEC | 5 | 0 | Mean inspection duration (deactivated) |
| KZPPV |  | KZPPV |  | CHAR | 1 | 0 | Indicator for inspection plan (deactivated) |
| KZDKZ |  | KZDKZ |  | CHAR | 1 | 0 | Documentation required indicator |
| WSTGH |  | WSTGH |  | DEC | 9 | 0 | Active substance content (deactivated) |
| PRFRQ |  | PRFRQ |  | DEC | 5 | 0 | Interval until next recurring inspection |
| NKMPR |  | NKMPR |  | DATS | 8 | 0 | Date according to check sampling inspection (deactivated) |
| UMLMC |  | UMLME |  | QUAN | 13 | 3 | Stock in Transfer (Plant to Plant) |
| LADGR |  | LADGR | TLGR | CHAR | 4 | 0 | Loading Group |
| XCHPF |  | XCHPF |  | CHAR | 1 | 0 | Batch management requirement indicator |
| USEQU |  | USEQU | TMQ2 | CHAR | 1 | 0 | Quota arrangement usage |
| LGRAD |  | LGRAD |  | DEC | 3 | 1 | Service level |
| AUFTL |  | AUFTL | T439P | CHAR | 1 | 0 | Splitting Indicator |
| PLVAR |  | PLVAR | T778P | CHAR | 2 | 0 | Plan Version |
| OTYPE |  | OTYPE | T778O | CHAR | 2 | 0 | Object Type |
| OBJID |  | OBJEKTID |  | NUMC | 8 | 0 | Object ID |
| MTVFP |  | MTVFP | TMVF | CHAR | 2 | 0 | Checking Group for Availability Check |
| PERIV |  | PERIV | T009 | CHAR | 2 | 0 | Fiscal Year Variant |
| KZKFK |  | KZKFK |  | CHAR | 1 | 0 | Indicator: take correction factors into account |
| VRVEZ |  | VRVEZ |  | DEC | 5 | 2 | Shipping setup time |
| VBAMG |  | VBAMG |  | QUAN | 13 | 3 | Base quantity for capacity planning in shipping |
| VBEAZ |  | VBEAZ |  | DEC | 5 | 2 | Shipping processing time |
| LIZYK |  | DUMMYLIZYK |  | CHAR | 4 | 0 | Deactivated |
| BWSCL |  | BWSCL | TMBW1 | CHAR | 1 | 0 | Source of Supply |
| KAUTB |  | KAUTB |  | CHAR | 1 | 0 | Indicator: "automatic purchase order allowed" |
| KORDB |  | KORDB |  | CHAR | 1 | 0 | Indicator: Source list requirement |
| STAWN |  | STAWN | T604 | CHAR | 17 | 0 | Commodity Code/Import Code Number for Foreign Trade |
| HERKL |  | HERKL | T005 | CHAR | 3 | 0 | Country of origin of the material |
| HERKR |  | HERKR | T005S | CHAR | 3 | 0 | Region of origin of material (non-preferential origin) |
| EXPME |  | EXPME | T006 | UNIT | 3 | 0 | Unit of measure for commodity code (foreign trade) |
| MTVER |  | MTVER | TVFM | CHAR | 4 | 0 | Export/import material group |
| PRCTR |  | PRCTR |  | CHAR | 10 | 0 | Profit Center |
| TRAME |  | TRAME |  | QUAN | 13 | 3 | Stock in Transit |
| MRPPP |  | MRPPP | T439G | CHAR | 3 | 0 | PPC planning calendar |
| SAUFT |  | SA_SAUFT |  | CHAR | 1 | 0 | Ind.: Repetitive mfg allowed |
| FXHOR |  | FXHOR |  | NUMC | 3 | 0 | Planning time fence |
| VRMOD |  | VRMOD |  | CHAR | 1 | 0 | Consumption mode |
| VINT1 |  | VINT1 |  | NUMC | 3 | 0 | Consumption period: backward |
| VINT2 |  | VINT2 |  | NUMC | 3 | 0 | Consumption period: forward |
| VERKZ |  | CK_VERK1 |  | CHAR | 1 | 0 | Version Indicator |
| STLAL |  | STALT |  | CHAR | 2 | 0 | Alternative BOM |
| STLAN |  | STLAN | T416 | CHAR | 1 | 0 | BOM Usage |
| PLNNR |  | PLNNR |  | CHAR | 8 | 0 | Key for Task List Group |
| APLAL |  | PLNAL |  | CHAR | 2 | 0 | Group Counter |
| LOSGR |  | CK_LOSGR |  | QUAN | 13 | 3 | Lot Size for Product Costing |
| SOBSK |  | CK_SOBSL | T460A | CHAR | 2 | 0 | Special Procurement Type for Costing |
| FRTME |  | FRTME | T006 | UNIT | 3 | 0 | Production unit |
| LGPRO |  | LGPRO | T001L | CHAR | 4 | 0 | Issue Storage Location |
| DISGR |  | DISGR | T438M | CHAR | 4 | 0 | MRP Group |
| KAUSF |  | KAUSF |  | DEC | 5 | 2 | Component scrap in percent |
| QZGTP |  | QZGTYP | TQ05 | CHAR | 4 | 0 | Certificate Type |
| QMATV |  | QMATV |  | CHAR | 1 | 0 | Inspection Setup Exists for Material/Plant |
| TAKZT |  | TAKZT |  | DEC | 3 | 0 | Takt time |
| RWPRO |  | RWPRO | T438R | CHAR | 3 | 0 | Range of coverage profile |
| COPAM |  | COPAM |  | CHAR | 10 | 0 | Local field name for CO/PA link to SOP |
| ABCIN |  | ABCIN | T159C | CHAR | 1 | 0 | Physical inventory indicator for cycle counting |
| AWSLS |  | AWSLS | TKV01 | CHAR | 6 | 0 | Variance Key |
| SERNP |  | SERAIL | T377P | CHAR | 4 | 0 | Serial Number Profile |
| CUOBJ |  | CUOBM |  | NUMC | 18 | 0 | Internal object number |
| STDPD |  | STDPD | MARA | CHAR | 18 | 0 | Configurable material |
| SFEPR |  | SFEPR | T437S | CHAR | 4 | 0 | Repetitive manufacturing profile |
| XMCNG |  | XMCNG |  | CHAR | 1 | 0 | Negative stocks allowed in plant |
| QSSYS |  | QSSYS_SOLL | TQ02 | CHAR | 4 | 0 | Required QM System for Vendor |
| LFRHY |  | LFRHY | T439G | CHAR | 3 | 0 | Planning cycle |
| RDPRF |  | RDPRF | RDPR | CHAR | 4 | 0 | Rounding Profile |
| VRBMT |  | VRBMT | MARA | CHAR | 18 | 0 | Reference material for consumption |
| VRBWK |  | VRBWK | T001W | CHAR | 4 | 0 | Reference plant for consumption |
| VRBDT |  | VRBDT |  | DATS | 8 | 0 | To date of the material to be copied for consumption |
| VRBFK |  | VRBFK |  | DEC | 4 | 2 | Multiplier for reference material for consumption |
| AUTRU |  | AUTRU |  | CHAR | 1 | 0 | Reset Forecast Model Automatically |
| PREFE |  | PREFE |  | CHAR | 1 | 0 | Preference indicator in export/import |
| PRENC |  | PRENC |  | CHAR | 1 | 0 | Exemption certificate: Indicator for legal control |
| PRENO |  | PRENN |  | CHAR | 8 | 0 | Exemption certificate number for legal control |
| PREND |  | PREND |  | DATS | 8 | 0 | Exemption certificate: Issue date of exemption certificate |
| PRENE |  | PRENE |  | CHAR | 1 | 0 | Indicator: Vendor declaration exists |
| PRENG |  | PRENG |  | DATS | 8 | 0 | Validity date of vendor declaration |
| ITARK |  | ITARK |  | CHAR | 1 | 0 | Indicator: Military goods |
| SERVG |  | W_SERVGRD | TWSG | CHAR | 1 | 0 | IS-R service level |
| KZKUP |  | KZKUPMAT |  | CHAR | 1 | 0 | Indicator: Material can be co-product |
| STRGR |  | STRGR | T461P | CHAR | 2 | 0 | Planning strategy group |
| CUOBV |  | CUOBV |  | NUMC | 18 | 0 | Internal object number of configurable material for planning |
| LGFSB |  | LGFSB | T001L | CHAR | 4 | 0 | Default storage location for external procurement |
| SCHGT |  | SCHGT |  | CHAR | 1 | 0 | Indicator: Bulk Material |
| CCFIX |  | CCFIX |  | CHAR | 1 | 0 | CC indicator is fixed |
| EPRIO |  | BF_GROUP | T434G | CHAR | 4 | 0 | Stock determination group |
| QMATA |  | QMATAUTH | TQ01B | CHAR | 6 | 0 | Material Authorization Group for Activities in QM |
| RESVP |  | RESVP |  | DEC | 3 | 0 | Period of adjustment for planned independent requirements |
| PLNTY |  | PLNTY | TCA01 | CHAR | 1 | 0 | Task List Type |
| UOMGR |  | OIB_UOMGR | OIB06 | CHAR | 3 | 0 | Unit of Mearsure Group (Oil, Natural Gas,...) |
| UMRSL |  | OIB_UMRSL | OIB01 | CHAR | 4 | 0 | Conversion Group (Oil, Natural Gas,..) |
| ABFAC |  | OIL_ABFAC |  | DEC | 2 | 1 | Air Bouyancy Factor |
| SFCPF |  | CO_PRODPRF | TCO43 | CHAR | 6 | 0 | Production Scheduling Profile |
| SHFLG |  | SHFLG |  | CHAR | 1 | 0 | Safety time indicator (with or without safety time) |
| SHZET |  | SHZET |  | NUMC | 2 | 0 | Safety time (in workdays) |
| MDACH |  | MDACH | T46AC | CHAR | 2 | 0 | Action control: planned order processing |
| KZECH |  | KZECH |  | CHAR | 1 | 0 | Determination of batch entry in the production/process order |
| MEGRU |  | MEGRU | TWMEG | CHAR | 4 | 0 | Unit of Measure Group |
| MFRGR |  | MFRGR | TMFG | CHAR | 8 | 0 | Material freight group |
| VKUMC |  | VKUMC |  | CURR | 13 | 2 | Stock transfer sales value (plant to plant) for VO material |
| VKTRW |  | VKTRW |  | CURR | 13 | 2 | Transit value at sales price for value-only material |
| KZAGL |  | KZAGL |  | CHAR | 1 | 0 | Indicator: smooth promotion consumption |
| FVIDK |  | CK_VERID |  | CHAR | 4 | 0 | Production Version To Be Costed |
| FXPRU |  | CK_FIXPRKU |  | CHAR | 1 | 0 | Fixed-Price Co-Product |
| LOGGR |  | LOGGR | TLOG | CHAR | 4 | 0 | Logistics handling group for workload calculation |
| FPRFM |  | FPRFM | TMFPF | CHAR | 3 | 0 | Distribution profile of material in plant |
| GLGMG |  | GLGMG |  | QUAN | 13 | 3 | Tied Empties Stock |
| VKGLG |  | VKGLG |  | CURR | 13 | 2 | Sales value of tied empties stock |
| INDUS |  | J_1BINDUS3 |  | CHAR | 2 | 0 | Material CFOP category |
| MOWNR |  | MOWNR | T618M | CHAR | 12 | 0 | CAP: Number of CAP products list |
| MOGRU |  | MOGRU | T618G | CHAR | 6 | 0 | Common Agricultural Policy: CAP products group-Foreign Trade |
| CASNR |  | CASNR | T610C | CHAR | 15 | 0 | CAS number for pharmaceutical products in foreign trade |
| GPNUM |  | GPNUM | T609G | CHAR | 9 | 0 | Production statistics: PRODCOM number for foreign trade |
| STEUC |  | STEUC | T604F | CHAR | 16 | 0 | Control code for consumption taxes in foreign trade |
| FABKZ |  | FABKZ |  | CHAR | 1 | 0 | Indicator: Item Relevant to JIT Delivery Schedules |
| MATGR |  | MATNRGROUP |  | CHAR | 20 | 0 | Group of Materials for Transition Matrix |
| VSPVB |  | VSPVB | PVBE | CHAR | 10 | 0 | Proposed Supply Area in Material Master Record |
| DPLFS |  | DPLFS |  | CHAR | 2 | 0 | Fair share rule |
| DPLPU |  | DPLPU |  | CHAR | 1 | 0 | Indicator: push distribution |
| DPLHO |  | DPLHO |  | DEC | 3 | 0 | Deployment horizon in days |
| MINLS |  | CSCP_MINLOTSIZE |  | QUAN | 13 | 3 | Minimum lot size for Supply Demand Match |
| MAXLS |  | CSCP_MAXLOTSIZE |  | QUAN | 13 | 3 | Maximum lot size for Supply Demand Match |
| FIXLS |  | CSCP_FIXLOTSIZE |  | QUAN | 13 | 3 | Fixed lot size for Supply Demand Match |
| LTINC |  | CSCP_LOTINCREMENT |  | QUAN | 13 | 3 | Lot size increment for Supply Demand Match |
| COMPL |  | CSCP_DUMMY | TCSCP_COMP_LVL | NUMC | 2 | 0 | This field is no longer used |
| CONVT |  | CSCP_CONV_TYPE | TCSCP_CONV_TYPE | CHAR | 2 | 0 | Conversion types for production figures |
| SHPRO |  | SHPRO | T438V | CHAR | 3 | 0 | Period Profile for Safety Time |
| AHDIS |  | AHDIS |  | CHAR | 1 | 0 | MRP relevancy for dependent requirements |
| DIBER |  | DIBER |  | CHAR | 1 | 0 | Indicator: MRP area exists |
| KZPSP |  | KZPSP |  | CHAR | 1 | 0 | Indicator for cross-project material |
| OCMPF |  | OCM_GPROFILE | TCO48 | CHAR | 6 | 0 | Overall profile for order change management |
| APOKZ |  | APOKZ |  | CHAR | 1 | 0 | Indicator: Is material relevant for APO |
| MCRUE |  | MCRUE |  | CHAR | 1 | 0 | MARDH rec. already exists for per. before last of MARD per. |
| LFMON |  | LFMON |  | NUMC | 2 | 0 | Current period (posting period) |
| LFGJA |  | LFGJA |  | NUMC | 4 | 0 | Fiscal Year of Current Period |
| EISLO |  | EISLO |  | QUAN | 13 | 3 | Minimum Safety Stock |
| NCOST |  | CK_NO_COSTING |  | CHAR | 1 | 0 | Do Not Cost |
| ROTATION_DATE |  | ROTATION_DATE |  | CHAR | 1 | 0 | Strategy for Putaway and Stock Removal |
| UCHKZ |  | UCHKZ |  | CHAR | 1 | 0 | Indicator for Original Batch Management |
| UCMAT |  | VBOB_OB_RFMAT | MARA | CHAR | 18 | 0 | Reference Material for Original Batches |
| BWESB |  | BWESB |  | QUAN | 13 | 3 | Valuated Goods Receipt Blocked Stock |
| /MRSS/PROF_GUID |  | GUID_32 |  | CHAR | 32 | 0 | GUID in 'CHAR' Format in Uppercase |
| /MRSS/PROF_KEY |  | /MRSS/T_RSG_REQUID |  | CHAR | 10 | 0 | Profile Key |
| /MRSS/DATACHANGE |  | /MRSS/T_USCREENCTL_DATACHANGED |  | CHAR | 1 | 0 | Data was changed in the controls on the user screen |
| /SAPMP/TOLPRPL |  | /SAPMP/TOLPRPL |  | DEC | 3 | 1 | Percentage Tolerance Plus |
| /SAPMP/TOLPRMI |  | /SAPMP/TOLPRMI |  | DEC | 3 | 1 | Percentage Tolerance Minus |
| /VSO/R_PKGRP |  | /VSO/M_PKGRP | /VSO/M_PKG | CHAR | 18 | 0 | Packing Group of the Material (VSO) |
| /VSO/R_LANE_NUM |  | /VSO/M_LANE_NUM |  | CHAR | 3 | 0 | Line within the Automatic Picking Zone (VSO) |
| /VSO/R_PAL_VEND |  | /VSO/R_MATNR_PAL_VEND |  | CHAR | 18 | 0 | Material No. of the Packaging Material of the Vendor (VSO) |
| /VSO/R_FORK_DIR |  | /VSO/M_FORK_DIR |  | CHAR | 1 | 0 | Pick Packaging Materials only Lengthwise (VSO) |
| IUID_RELEVANT |  | IUID_RELEVANT |  | CHAR | 1 | 0 | IUID-Relevant |
| IUID_TYPE |  | IUID_TYPE | TIUID_TYPE | CHAR | 10 | 0 | Structure Type of UII |
| UID_IEA |  | UID_IEA |  | CHAR | 1 | 0 | External Allocation of UII |
| CONS_PROCG |  | WRF_CONS_PROCG | WRFT_CONS_PROCG | CHAR | 1 | 0 | Consignment Control |
| GI_PR_TIME |  | WRF_PSCD_WABAZ |  | DEC | 3 | 0 | Goods Issue Processing Time in Days |
| MULTIPLE_EKGRP |  | WRF_POHF_OTHER_EKGRP_ALLOW |  | CHAR | 1 | 0 | Purchasing Across Purchasing Group |
| REF_SCHEMA |  | WRF_REF_SCHEMA | WRF_REF_RFS | CHAR | 2 | 0 | Reference Determination Schema |
| MIN_TROC |  | WRF_FRE_TROC_MIN |  | NUMC | 3 | 0 | Minimum Target Range of Coverage |
| MAX_TROC |  | WRF_FRE_TROC_MAX |  | NUMC | 3 | 0 | Maximum Target Range of Coverage |
| TARGET_STOCK |  | WRF_FRE_TARGET_STOCK |  | QUAN | 13 | 3 | Target Stock |
| /CWM/XLOSGRBAS |  | /CWM/CK_VALORBAS |  | CHAR | 1 | 0 | Costing Lot Size to be Interpreted in Base Unit of Measure |
| OITAXGRP |  | OIH_TAXGRP | OIH2 | CHAR | 2 | 0 | Excise Duty Group |
| OIOILCON |  | OIH_OILCON |  | DEC | 5 | 2 | Oil content in a material as a percentage |
| OIEDCODE |  | OIH_EDCODE |  | CHAR | 12 | 0 | Customs tariff number |
| FDICH |  | OIB_FDICH |  | FLTP | 16 | 16 | Fixed Density |
| COEFF |  | OIB_COEFF |  | FLTP | 16 | 16 | Quantity Conversion Coefficient |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| /VSO/R_PKGRP | SYST | MANDT | /VSO/M_PKG | MANDT |
| /VSO/R_PKGRP | * |  | /VSO/M_PKG | WERKS |
| /VSO/R_PKGRP | MARC | /VSO/R_PKGRP | /VSO/M_PKG | PKGRP |
| ABCIN | MARC | MANDT | T159C | MANDT |
| ABCIN | MARC | WERKS | T159C | WERKS |
| ABCIN | MARC | ABCIN | T159C | ABCIN |
| AUFTL | MARC | MANDT | T439P | MANDT |
| AUFTL | MARC | WERKS | T439P | WERKS |
| AUFTL | MARC | PERKZ | T439P | PERKZ |
| AUFTL | MARC | AUFTL | T439P | AUFTL |
| AUSME | MARC | MANDT | T006 | MANDT |
| AUSME | MARC | AUSME | T006 | MSEHI |
| AWSLS | MARC | AWSLS | TKV01 | AWSLS |
| AWSLS | MARC | MANDT | TKV01 | MANDT |
| AWSLS | 'OR' |  | TKV01 | AWOBA |
| BWSCL | SYST | MANDT | TMBW1 | MANDT |
| BWSCL | MARC | BWSCL | TMBW1 | BWSCL |
| BWTTY | MARC | MANDT | T149C | MANDT |
| BWTTY | MARC | BWTTY | T149C | BWTTY |
| CASNR | SYST | MANDT | T610C | MANDT |
| CASNR | T001W | LAND1 | T610C | LAND1 |
| CASNR | MARC | CASNR | T610C | CASNR |
| COMPL | SYST | MANDT | TCSCP_COMP_LVL | MANDT |
| COMPL | MARC | COMPL | TCSCP_COMP_LVL | COMP_LEVEL |
| CONS_PROCG | SYST | MANDT | WRFT_CONS_PROCG | MANDT |
| CONS_PROCG | MARC | CONS_PROCG | WRFT_CONS_PROCG | WRF_CONS_PROCG |
| CONVT | SYST | MANDT | TCSCP_CONV_TYPE | MANDT |
| CONVT | MARC | CONVT | TCSCP_CONV_TYPE | CONV_TYPE |
| DISGR | MARC | MANDT | T438M | MANDT |
| DISGR | MARC | WERKS | T438M | WERKS |
| DISGR | MARC | DISGR | T438M | MTART |
| DISLS | MARC | MANDT | T439A | MANDT |
| DISLS | MARC | DISLS | T439A | DISLS |
| DISMM | MARC | MANDT | T438A | MANDT |
| DISMM | MARC | DISMM | T438A | DISMM |
| DISPO | MARC | MANDT | T024D | MANDT |
| DISPO | MARC | WERKS | T024D | WERKS |
| DISPO | MARC | DISPO | T024D | DISPO |
| DISPR | MARC | MANDT | MDIP | MANDT |
| DISPR | MARC | DISPR | MDIP | DISPR |
| EKGRP | MARC | MANDT | T024 | MANDT |
| EKGRP | MARC | EKGRP | T024 | EKGRP |
| EPRIO | MARC | EPRIO | T434G | EPRIO |
| EPRIO | SYST | MANDT | T434G | MANDT |
| EPRIO | MARC | WERKS | T434G | WERKS |
| EXPME | MARC | MANDT | T006 | MANDT |
| EXPME | MARC | EXPME | T006 | MSEHI |
| FEVOR | SYST | MANDT | T024F | MANDT |
| FEVOR | MARC | WERKS | T024F | WERKS |
| FEVOR | MARC | FEVOR | T024F | FEVOR |
| FHORI | MARC | MANDT | T436A | MANDT |
| FHORI | MARC | WERKS | T436A | WERKS |
| FHORI | MARC | FHORI | T436A | FHORI |
| FPRFM | MARC | MANDT | TMFPF | MANDT |
| FPRFM | MARC | FPRFM | TMFPF | FPRFM |
| FRTME | MARC | MANDT | T006 | MANDT |
| FRTME | MARC | FRTME | T006 | MSEHI |
| GPNUM | SYST | MANDT | T609G | MANDT |
| GPNUM | T001W | LAND1 | T609G | LAND1 |
| GPNUM | MARC | GPNUM | T609G | GPNUM |
| HERKL | MARC | MANDT | T005 | MANDT |
| HERKL | MARC | HERKL | T005 | LAND1 |
| HERKR | MARC | HERKR | T005S | BLAND |
| HERKR | MARC | MANDT | T005S | MANDT |
| HERKR | MARC | HERKL | T005S | LAND1 |
| IUID_TYPE | MARC | IUID_TYPE | TIUID_TYPE | IUID_TYPE |
| LADGR | MARC | MANDT | TLGR | MANDT |
| LADGR | MARC | LADGR | TLGR | LADGR |
| LAGPR | MARC | LAGPR | T439L | LAGPR |
| LAGPR | MARC | MANDT | T439L | MANDT |
| LAGPR | MARC | WERKS | T439L | WERKS |
| LFRHY | MARC | LFRHY | T439G | MRPPP |
| LFRHY | SY | MANDT | T439G | MANDT |
| LFRHY | MARC | VRBWK | T439G | WERKS |
| LGFSB | SYST | MANDT | T001L | MANDT |
| LGFSB | MARC | WERKS | T001L | WERKS |
| LGFSB | MARC | LGFSB | T001L | LGORT |
| LGPRO | MARC | MANDT | T001L | MANDT |
| LGPRO | MARC | WERKS | T001L | WERKS |
| LGPRO | MARC | LGPRO | T001L | LGORT |
| LOGGR | SYST | MANDT | TLOG | MANDT |
| LOGGR | MARC | LOGGR | TLOG | LOGGR |
| LZEIH | MARC | MANDT | T006 | MANDT |
| LZEIH | MARC | LZEIH | T006 | MSEHI |
| MAABC | SYST | MANDT | TMABC | MANDT |
| MAABC | MARC | MAABC | TMABC | MAABC |
| MANDT | MARC | MANDT | T000 | MANDT |
| MATNR | MARC | MANDT | MARA | MANDT |
| MATNR | MARC | MATNR | MARA | MATNR |
| MDACH | * |  | T46AC | ACCTO |
| MDACH | SY | MANDT | T46AC | MANDT |
| MDACH | MARC | MDACH | T46AC | MDACH |
| MDACH | * |  | T46AC | ACCFM |
| MEGRU | MARC | MANDT | TWMEG | MANDT |
| MEGRU | MARC | MEGRU | TWMEG | MEGRU |
| MEGRU | * |  | TWMEG | MEINS |
| MFRGR | SYST | MANDT | TMFG | MANDT |
| MFRGR | MARC | MFRGR | TMFG | MFRGR |
| MMSTA | MARC | MANDT | T141 | MANDT |
| MMSTA | MARC | MMSTA | T141 | MMSTA |
| MOGRU | SYST | MANDT | T618G | MANDT |
| MOGRU | T001W | LAND1 | T618G | LAND1 |
| MOGRU | MARC | MOGRU | T618G | MOGRU |
| MOWNR | SYST | MANDT | T618M | MANDT |
| MOWNR | T001W | LAND1 | T618M | LAND1 |
| MOWNR | MARC | MOWNR | T618M | MOWNR |
| MRPPP | MARC | MANDT | T439G | MANDT |
| MRPPP | MARC | WERKS | T439G | WERKS |
| MRPPP | MARC | MRPPP | T439G | MRPPP |
| MTVER | MARC | MANDT | TVFM | MANDT |
| MTVER | MARC | MTVER | TVFM | MTVER |
| MTVFP | MARC | MTVFP | TMVF | MTVFP |
| MTVFP | MARC | MANDT | TMVF | MANDT |
| NFMAT | MARC | NFMAT | MARA | MATNR |
| NFMAT | MARC | MANDT | MARA | MANDT |
| OCMPF | MARC | MANDT | TCO48 | MANDT |
| OCMPF | MARC | OCMPF | TCO48 | GPROFILE |
| OITAXGRP | MARC | MANDT | OIH2 | MANDT |
| OITAXGRP | MARC | OITAXGRP | OIH2 | TAXGRP |
| OTYPE | MARC | MANDT | T778O | MANDT |
| OTYPE | MARC | OTYPE | T778O | OTYPE |
| PERIV | MARC | MANDT | T009 | MANDT |
| PERIV | MARC | PERIV | T009 | PERIV |
| PLNTY | SYST | MANDT | TCA01 | MANDT |
| PLNTY | MARC | PLNTY | TCA01 | PLNTY |
| PLVAR | MARC | MANDT | T778P | MANDT |
| PLVAR | MARC | PLVAR | T778P | PLVAR |
| QMATA | SY | MANDT | TQ01B | MANDT |
| QMATA | MARC | QMATA | TQ01B | QMATAUTH |
| QSSYS | MARC | MANDT | TQ02 | MANDT |
| QSSYS | MARC | QSSYS | TQ02 | QSSYS |
| QZGTP | MARC | MANDT | TQ05 | MANDT |
| QZGTP | MARC | QZGTP | TQ05 | ZGTYP |
| RDPRF | * |  | RDPR | RDZAE |
| RDPRF | SYST | MANDT | RDPR | MANDT |
| RDPRF | * |  | RDPR | WERKS |
| RDPRF | MARC | RDPRF | RDPR | RDPRF |
| REF_SCHEMA | SYST | MANDT | WRF_REF_RFS | MANDT |
| REF_SCHEMA | MARC | REF_SCHEMA | WRF_REF_RFS | REF_SCHEMA |
| RWPRO | MARC | MANDT | T438R | MANDT |
| RWPRO | MARC | WERKS | T438R | WERKS |
| RWPRO | MARC | RWPRO | T438R | RWPRO |
| SERNP | MARC | SERNP | T377P | SERAIL |
| SERNP | MARC | MANDT | T377P | MANDT |
| SERVG | SY | MANDT | TWSG | MANDT |
| SERVG | MARC | SERVG | TWSG | SERVG |
| SFCPF | MARC | WERKS | TCO43 | WERKS |
| SFCPF | MARC | SFCPF | TCO43 | CO_PRODPRF |
| SFCPF | SY | MANDT | TCO43 | MANDT |
| SFEPR | MARC | SFEPR | T437S | SFPRO |
| SFEPR | MARC | MANDT | T437S | MANDT |
| SHPRO | MARC | SHPRO | T438V | SHPRO |
| SHPRO | MARC | MANDT | T438V | MANDT |
| SHPRO | MARC | WERKS | T438V | WERKS |
| SOBSK | MARC | MANDT | T460A | MANDT |
| SOBSK | MARC | WERKS | T460A | WERKS |
| SOBSK | MARC | SOBSK | T460A | SOBSL |
| SOBSL | MARC | SOBSL | T460A | SOBSL |
| SOBSL | MARC | MANDT | T460A | MANDT |
| SOBSL | MARC | WERKS | T460A | WERKS |
| SSQSS | MARC | MANDT | TQ08 | MANDT |
| SSQSS | MARC | SSQSS | TQ08 | QM_PUR |
| STAWN | MARC | MANDT | T604 | MANDT |
| STAWN | T001W | LAND1 | T604 | LAND1 |
| STAWN | MARC | STAWN | T604 | STAWN |
| STDPD | MARC | MANDT | MARA | MANDT |
| STDPD | MARC | STDPD | MARA | MATNR |
| STEUC | T001W | LAND1 | T604F | LAND1 |
| STEUC | MARC | STEUC | T604F | STEUC |
| STEUC | SYST | MANDT | T604F | MANDT |
| STLAN | MARC | MANDT | T416 | MANDT |
| STLAN | MARC | STLAN | T416 | STLAN |
| STRGR | SY | MANDT | T461P | MANDT |
| STRGR | MARC | STRGR | T461P | STRGR |
| UCMAT | SYST | MANDT | MARA | MANDT |
| UCMAT | MARC | UCMAT | MARA | MATNR |
| UMRSL | MARC | UMRSL | OIB01 | UMRSL |
| UMRSL | SYST | MANDT | OIB01 | MANDT |
| UOMGR | SYST | MANDT | OIB06 | MANDT |
| UOMGR | MARC | UOMGR | OIB06 | UOMGR |
| USEQU | MARC | MANDT | TMQ2 | MANDT |
| USEQU | MARC | USEQU | TMQ2 | USEQU |
| VRBMT | SY | MANDT | MARA | MANDT |
| VRBMT | MARC | VRBMT | MARA | MATNR |
| VRBWK | SY | MANDT | T001W | MANDT |
| VRBWK | MARC | VRBWK | T001W | WERKS |
| VSPVB | MARC | WERKS | PVBE | WERKS |
| VSPVB | MARC | VSPVB | PVBE | PRVBE |
| VSPVB | SYST | MANDT | PVBE | MANDT |
| WERKS | MARC | WERKS | T001W | WERKS |
| WERKS | MARC | MANDT | T001W | MANDT |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/marc.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
