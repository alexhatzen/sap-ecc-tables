---
table_name: LTAP
module: WM
short_description: "Transfer order item"
source_url: https://leanx.eu/en/sap/table/ltap.html
scraped_date: 2026-07-27
field_count: 171
key_field_count: 4
fk_relationship_count: 57
---

# LTAP — Transfer order item

## Overview
LTAP (Transfer order item) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link LTAP to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT |  | CLNT | 3 | 0 | Client |
| LGNUM | Y | LGNUM | T300 | CHAR | 3 | 0 | Warehouse Number / Warehouse Complex |
| TANUM | Y | TANUM |  | NUMC | 10 | 0 | Transfer Order Number |
| TAPOS | Y | TAPOS |  | NUMC | 4 | 0 | Transfer order item |
| TBPOS |  | TBPOS |  | NUMC | 4 | 0 | Transfer Requirement Item |
| POSNR |  | POSNR |  | NUMC | 6 | 0 | Item number of the SD document |
| MATNR |  | MATNR | MARA | CHAR | 18 | 0 | Material Number |
| WERKS |  | WERKS_D | T001W | CHAR | 4 | 0 | Plant |
| CHARG |  | CHARG_D |  | CHAR | 10 | 0 | Batch Number |
| BESTQ |  | BESTQ |  | CHAR | 1 | 0 | Stock Category in the Warehouse Management System |
| SOBKZ |  | SOBKZ | T148 | CHAR | 1 | 0 | Special Stock Indicator |
| SONUM |  | LVS_SONUM |  | CHAR | 16 | 0 | Special Stock Number |
| STOFF |  | STOFF |  | CHAR | 18 | 0 | Hazardous material number |
| MEINS |  | MEINS | T006 | UNIT | 3 | 0 | Base Unit of Measure |
| ALTME |  | LRMEI | T006 | UNIT | 3 | 0 | Alternative Unit of Measure for Stockkeeping Unit |
| UMREZ |  | UMREZ |  | DEC | 5 | 0 | Numerator for Conversion to Base Units of Measure |
| UMREN |  | UMREN |  | DEC | 5 | 0 | Denominator for conversion to base units of measure |
| LETYP |  | LVS_LETYP | T307 | CHAR | 3 | 0 | Storage Unit Type |
| KZFEH |  | LTAP_KZFEH |  | CHAR | 1 | 0 | Indicator: pre-allocated stock |
| LANUM |  | T310_LANUM |  | NUMC | 3 | 0 | Sequence number |
| KZQUI |  | LTAP_KZQUI |  | CHAR | 1 | 0 | Indicator: confirmation required |
| KZNKO |  | LVS_KZNKO |  | CHAR | 1 | 0 | Indicator: Execute Zero Stock Check |
| NULKO |  | LTAP_NULKO |  | NUMC | 1 | 0 | Status of zero stock check in transfer order item |
| KZINV |  | LTAP_KZINV |  | CHAR | 2 | 0 | Inventory indicators |
| IVNUM |  | LVS_IVNUM |  | CHAR | 10 | 0 | Number of system inventory record |
| PQUIT |  | LTAP_PQUIT |  | CHAR | 1 | 0 | Indicator: confirmation complete |
| QDATU |  | LTAP_QDATU |  | DATS | 8 | 0 | Date of confirmation |
| QZEIT |  | LTAP_QZEIT |  | TIMS | 6 | 0 | Time of confirmation |
| QNAME |  | LTAP_QNAME |  | CHAR | 12 | 0 | User name |
| BRGEW |  | LTAP_BRGEW |  | DEC | 11 | 3 | Gross weight of transfer order item |
| GEWEI |  | GEWEI |  | UNIT | 3 | 0 | Weight Unit |
| MBPOS |  | MBLPO |  | NUMC | 4 | 0 | Item in Material Document |
| WEMPF |  | WEMPF |  | CHAR | 12 | 0 | Goods Recipient/Ship-To Party |
| ABLAD |  | ABLAD |  | CHAR | 25 | 0 | Unloading Point |
| WDATU |  | LVS_WDATU |  | DATS | 8 | 0 | Date of Goods Receipt |
| WENUM |  | LVS_WENUM |  | CHAR | 10 | 0 | Goods Receipt Number |
| WEPOS |  | LVS_WEPOS |  | NUMC | 4 | 0 | Goods receipt item |
| ZEUGN |  | LVS_ZEUGN |  | CHAR | 10 | 0 | Certificate Number |
| LDEST |  | LVS_LDEST | TSP03 | CHAR | 4 | 0 | Name of printer |
| VORGA |  | LTAP_VORGA |  | CHAR | 2 | 0 | Transfer procedure |
| VLTYP |  | LTAP_VLTYP | T301 | CHAR | 3 | 0 | Source Storage Type |
| VLBER |  | LTAP_VLBER | T302 | CHAR | 3 | 0 | Source storage section |
| VLPLA |  | LTAP_VLPLA |  | CHAR | 10 | 0 | Source Storage Bin |
| VKDYN |  | LVS_KZDYN |  | CHAR | 1 | 0 | Indicator: dynamic storage bin |
| VPPOS |  | LTAP_VPPOS |  | CHAR | 2 | 0 | Position in source storage bin |
| VANZL |  | LTAP_VANZL |  | DEC | 9 | 3 | Number of storage units to be transferred from bulk storage |
| VANBR |  | LTAP_VANBR |  | CHAR | 1 | 0 | Indicator: partial pallet quantity exists |
| VSOLM |  | LTAP_VSOLM |  | QUAN | 13 | 3 | Source target quantity in stockkeeping unit |
| VISTM |  | LTAP_VISTM |  | QUAN | 13 | 3 | Source actual quantity in stockkeeping unit |
| VDIFM |  | LTAP_VDIFM |  | QUAN | 13 | 3 | Difference in source storage bin in stockkeeping unit |
| VSOLA |  | LTAP_VSOLA |  | QUAN | 13 | 3 | Source target quantity in alternate unit |
| VISTA |  | LTAP_VISTA |  | QUAN | 13 | 3 | Source actual quantity in alternative unit of measure |
| VDIFA |  | LTAP_VDIFA |  | QUAN | 13 | 3 | Difference in source storage bin in alternative unit |
| VLQNR |  | LVS_LQNUM |  | NUMC | 10 | 0 | Quant |
| VAPPC |  | LTAP_VAPPC |  | CHAR | 1 | 0 | Ind.: Pass on source item to APPC interface |
| NLTYP |  | LTAP_NLTYP | T301 | CHAR | 3 | 0 | Destination Storage Type |
| NLBER |  | LTAP_NLBER | T302 | CHAR | 3 | 0 | Destination storage section |
| NLPLA |  | LTAP_NLPLA |  | CHAR | 10 | 0 | Destination Storage Bin |
| NKDYN |  | LVS_KZDYN |  | CHAR | 1 | 0 | Indicator: dynamic storage bin |
| NPPOS |  | LTAP_NPPOS |  | CHAR | 2 | 0 | Position in destination storage bin |
| NANZL |  | LTAP_NANZL |  | DEC | 9 | 3 | Number of storage units to be transferred to bulk storage |
| NANBR |  | LTAP_NANBR |  | CHAR | 1 | 0 | Indicator: partial pallet quantity exists |
| NSOLM |  | LTAP_NSOLM |  | QUAN | 13 | 3 | Destination target quantity in stockkeeping unit |
| NISTM |  | LTAP_NISTM |  | QUAN | 13 | 3 | Destination actual quantity in stockkeeping unit |
| NDIFM |  | LTAP_NDIFM |  | QUAN | 13 | 3 | Destination difference quantity in stockkeeping unit |
| NSOLA |  | LTAP_NSOLA |  | QUAN | 13 | 3 | Destination target quantity in alternative unit |
| NISTA |  | LTAP_NISTA |  | QUAN | 13 | 3 | Actual destination quantity in alternative unit |
| NDIFA |  | LTAP_NDIFA |  | QUAN | 13 | 3 | Destination difference qty. in alternative unit |
| NLQNR |  | LVS_LQNUM |  | NUMC | 10 | 0 | Quant |
| NAPPC |  | LTAP_NAPPC |  | CHAR | 1 | 0 | Indicator: pass on destination item to APPC interface |
| RLTYP |  | LTAP_RLTYP | T301 | CHAR | 3 | 0 | Return storage type |
| RLBER |  | LTAP_RLBER | T302 | CHAR | 3 | 0 | Return storage area |
| RLPLA |  | LTAP_RLPLA |  | CHAR | 10 | 0 | Return storage bin |
| RPPOS |  | LTAP_RPPOS |  | CHAR | 2 | 0 | Position in return storage bin |
| RSOLM |  | LTAP_RSOLM |  | QUAN | 13 | 3 | Return target quantity in stockkeeping unit |
| RISTM |  | LTAP_RISTM |  | QUAN | 13 | 3 | Actual returned quantity in stockkeeping unit |
| RDIFM |  | LTAP_RDIFM |  | QUAN | 13 | 3 | Return difference quantity in stockkeeping unit |
| RSOLA |  | LTAP_RSOLA |  | QUAN | 13 | 3 | Return target quantity in alternative unit |
| RISTA |  | LTAP_RISTA |  | QUAN | 13 | 3 | Actual return quantity in alternate unit of measure |
| RDIFA |  | LTAP_RDIFA |  | QUAN | 13 | 3 | Return difference quantity in alternative unit |
| RLQNR |  | LVS_LQNUM |  | NUMC | 10 | 0 | Quant |
| RAPPC |  | LTAP_RAPPC |  | CHAR | 1 | 0 | Indicator: pass on return item to APPC interface |
| DLTYP |  | LTAP_DLTYP |  | CHAR | 3 | 0 | Difference storage type |
| DLPLA |  | LTAP_DLPLA |  | CHAR | 10 | 0 | Difference storage bin |
| DLQNR |  | LTAP_DLQNR |  | NUMC | 10 | 0 | Difference quant |
| DMENG |  | LTAP_DMENG |  | QUAN | 13 | 3 | Quantity of difference posting in stockkeeping unit |
| DMENA |  | LTAP_DMENA |  | QUAN | 13 | 3 | Difference quantity in alternate unit of measure |
| KZDIF |  | LVS_KZDIF | T336 | CHAR | 1 | 0 | Difference indicator |
| MAKTX |  | MAKTX |  | CHAR | 40 | 0 | Material Description (Short Text) |
| DRUCK |  | LVS_DRUCK |  | CHAR | 1 | 0 | Indicator: transfer order item is printed |
| VLENR |  | LTAP_VLENR | LEIN | CHAR | 20 | 0 | Source storage unit number |
| NLENR |  | LTAP_NLENR | LEIN | CHAR | 20 | 0 | Destination storage unit number |
| DLENR |  | LTAP_DLENR | LEIN | CHAR | 20 | 0 | Number of storage unit for difference quantities |
| VLEST |  | LTAP_VLEST |  | CHAR | 1 | 0 | Status of source storage unit |
| NLEST |  | LTAP_NLEST |  | CHAR | 1 | 0 | Status of destination storage unit |
| LELAS |  | LTAP_LELAS |  | CHAR | 1 | 0 | Indicator: print storage unit contents |
| HOMVE |  | LTAP_HOMVE |  | CHAR | 1 | 0 | Indicator: stock removal of a total, homogenous storage unit |
| POSTY |  | LTAP_POSTY |  | CHAR | 1 | 0 | Type of transfer order item |
| ORPOS |  | LTAP_ORPOS |  | NUMC | 4 | 0 | TO item from which current TO item was generated |
| VSUMM |  | LTAP_VSUMM |  | CHAR | 1 | 0 | Level of totals information SOURCE |
| VBLCH |  | LTAP_VBLCH |  | CHAR | 1 | 0 | Blocks with mixed batches SOURCE |
| NSUMM |  | LTAP_NSUMM |  | CHAR | 1 | 0 | Level of totals information DEST. |
| NBLCH |  | LTAP_NBLCH |  | CHAR | 1 | 0 | Blocks with mixed batches DEST |
| RSPOS |  | RSPOS |  | NUMC | 4 | 0 | Item Number of Reservation/Dependent Requirement |
| VFDAT |  | VFDAT |  | DATS | 8 | 0 | Shelf Life Expiration or Best-Before Date |
| VKAPV |  | LTAP_VKAPV |  | DEC | 11 | 3 | Capacity usage of transferred material |
| VKAPA |  | LTAP_VKAPA |  | CHAR | 1 | 0 | Capacity check for source storage type |
| NKAPA |  | LTAP_NKAPA |  | CHAR | 1 | 0 | Capacity check for destination storage type |
| RKAPA |  | LTAP_RKAPA |  | CHAR | 1 | 0 | Capacity check return storage type |
| KZSUB |  | LTAP_KZSUB |  | CHAR | 1 | 0 | Indicator: pass on TO item to subsystem |
| QPLOS |  | QPLOS |  | NUMC | 12 | 0 | Inspection Lot Number |
| QPLOA |  | QPLOA |  | NUMC | 12 | 0 | Inspection Lot on Which the Usage Decision is Based |
| KZSTI |  | LTAP_KZSTI |  | CHAR | 1 | 0 | Indicator: transfer of insp.sample |
| RSART |  | RSART |  | CHAR | 1 | 0 | Record type |
| KZECH |  | LVS_KZECH |  | CHAR | 1 | 0 | Indicator: Confirm Batch to PP |
| KOBER |  | KOBER |  | CHAR | 3 | 0 | Picking Area |
| LGORT |  | LGORT_D | T001L | CHAR | 4 | 0 | Storage Location |
| SOLPO |  | LTAP_SOLPO |  | QUAN | 13 | 3 | Planned proc.time in transfer order item |
| ZEIEI |  | LVS_ZEIEI | T006 | UNIT | 3 | 0 | Time unit for performance data |
| L2SKR |  | LVS_2SKREL |  | CHAR | 1 | 0 | Relevance for 2-step picking |
| VOLUM |  | VOLUM |  | QUAN | 13 | 3 | Volume |
| VOLEH |  | VOLEH |  | UNIT | 3 | 0 | Volume unit |
| KZBEF |  | LVS_KZBEF |  | CHAR | 1 | 0 | Indicator Inventory Management active |
| IMREL |  | LVS_IMREL |  | CHAR | 1 | 0 | Trigger posting in Inventory Management |
| NWIRM |  | LTAP_NWIRM |  | QUAN | 13 | 3 | Transferred ingredient qty |
| WIRME |  | LTAP_WIRME | T006 | UNIT | 3 | 0 | Active ingredient unit of measure |
| NPLEI |  | LVS_NPLEI |  | CHAR | 1 | 0 | Dest.stor.bin changeable during confirmation |
| KBNKZ |  | KBNKZ |  | CHAR | 1 | 0 | Kanban Indicator |
| STOAN |  | LVS_STOAN |  | CHAR | 1 | 0 | Cancellation req. for TO item (currently only from Kanban) |
| KGVNQ |  | LVS_KGVNQ |  | CHAR | 1 | 0 | Indicator: Separate confirmation possible |
| PVQUI |  | LTAP_PVQUI |  | CHAR | 1 | 0 | Indicator: Material pick has been confirmed |
| EDATU |  | LTAP_EDATU |  | DATS | 8 | 0 | Date of Pick Confirmation (First Step) |
| EZEIT |  | LTAP_EZEIT |  | TIMS | 6 | 0 | Time of Pick Confirmation (First Step) |
| ENAME |  | LTAP_ENAME |  | CHAR | 12 | 0 | User Name in Pick Confirmation (First Step) |
| KZFME |  | KZFME |  | CHAR | 1 | 0 | ID: Leading unit of measure for completing a transaction |
| QUSUB |  | LTAP_QUSUB |  | CHAR | 1 | 0 | Confirmation ind.: Two-step confirmation for external system |
| FHUTA |  | LTAP_FHUTA |  | CHAR | 1 | 0 | Flag: Transfer order item is HU TO item |
| VNEST |  | VLEIN_NEST |  | CHAR | 1 | 0 | Indicates whether the source storage unit is a nested HU |
| VHILM |  | VHILM |  | CHAR | 18 | 0 | Packaging Materials |
| VDUMM |  | LTAP_VDUMM |  | CHAR | 1 | 0 | Indicator: Source SU is pseudo SU (only HUs) |
| NDUMM |  | LTAP_NDUMM |  | CHAR | 1 | 0 | Indicator: Destination SU is pseudo SU (only HUs) |
| VSERI |  | LTAP_VSERI |  | CHAR | 1 | 0 | Indicator: Source SU is a HU with serial numbers |
| HUPIK |  | LTAP_HUPIK |  | CHAR | 1 | 0 | Indicator: source HU suggested as pick HU at confirmation |
| NXIDV |  | EXIDV |  | CHAR | 20 | 0 | External Handling Unit Identification |
| NOLIS |  | LTAP_NOLIS |  | CHAR | 1 | 0 | Flag: Do not update whse controlling during TO creation |
| NPIPO |  | LTAP_NPIPO |  | CHAR | 1 | 0 | Flag: Do not transfer SU to pick point (for SU block stor.) |
| PIPAR |  | LTAP_PIPAR |  | CHAR | 1 | 0 | Assignment of TO item to handling unit is required |
| PCKPF |  | PCKPF |  | CHAR | 1 | 0 | Packing control |
| KZTRM |  | LTAP_KZTRM |  | CHAR | 1 | 0 | TRM Interface Active |
| PASSD |  | LTAP_PASSD |  | CHAR | 1 | 0 | Confirmation Data Transferred To Delivery |
| VBELN |  | VBELN_VL |  | CHAR | 10 | 0 | Delivery |
| KZXDK |  | LTAP_KZXDK |  | CHAR | 1 | 0 | Cross dock interface |
| KZVAS |  | LTAP_KZVAS |  | CHAR | 1 | 0 | Value added service interface |
| FROM_INSP_GUID |  | MSR_INSP_GUID |  | RAW | 16 | 0 | Inspection GUID |
| TO_INSP_GUID |  | MSR_INSP_GUID |  | RAW | 16 | 0 | Inspection GUID |
| DIFF_INSP_GUID |  | MSR_INSP_GUID |  | RAW | 16 | 0 | Inspection GUID |
| RETURN_INSP_GUID |  | MSR_INSP_GUID |  | RAW | 16 | 0 | Inspection GUID |
| /CWM/IND_CATCH |  | /CWM/IND_CATCH |  | CHAR | 1 | 0 | Control Indicator for Entry of Parallel Quantity in TO |
| /CWM/ACT_QTY |  | /CWM/ACT_QTY |  | QUAN | 13 | 3 | Parallel Quantity of Transfer Order Item |
| /CWM/ACT_UOM |  | /CWM/ACT_UOM | T006 | UNIT | 3 | 0 | Unit of Measure of Parallel Quantity of Transfer Order Item |
| /CWM/TGT_QTY |  | /CWM/TGT_QTY |  | QUAN | 13 | 3 | Target Parallel Quantity of Transfer Order Item |
| /CWM/TGT_UOM |  | /CWM/TGT_UOM | T006 | UNIT | 3 | 0 | Unit of Measure for Target PQ for Transfer Order Item |
| /CWM/HU_NEW_QTY |  | /CWM/HU_NEW_QTY |  | QUAN | 13 | 3 | New Parallel Quantity of HU Item |
| /CWM/HU_OLD_QTY |  | /CWM/HU_OLD_QTY |  | QUAN | 13 | 3 | Old Parallel Quantity of HU Item |
| /CWM/VEMEH |  | /CWM/VEMEH |  | UNIT | 3 | 0 | Parallel Unit of Measure |
| /CWM/XCWMAT |  | /CWM/XCWMAT |  | CHAR | 1 | 0 | Material Is Activated for Catch Weight |
| /CWM/MEINS |  | /CWM/MEINS |  | UNIT | 3 | 0 | Parallel Unit of Measure |
| /CWM/IND_DELUPD |  | /CWM/IND_DELUPD |  | CHAR | 1 | 0 | Indicator: Update Parallel Quantity in Delivery |
| DCNUM |  | LXDCK_DCNUM |  | NUMC | 14 | 0 | Cross-Docking Decision Number |
| ZRSTG |  | FLAG |  | CHAR | 1 | 0 | General Flag |
| TOVAS |  | FLAG |  | CHAR | 1 | 0 | General Flag |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| /CWM/ACT_UOM | LTAP | MANDT | T006 | MANDT |
| /CWM/ACT_UOM | LTAP | /CWM/ACT_UOM | T006 | MSEHI |
| /CWM/TGT_UOM | LTAP | /CWM/TGT_UOM | T006 | MSEHI |
| /CWM/TGT_UOM | LTAP | MANDT | T006 | MANDT |
| ALTME | LTAP | MANDT | T006 | MANDT |
| ALTME | LTAP | ALTME | T006 | MSEHI |
| DLENR | LTAP | MANDT | LEIN | MANDT |
| DLENR | LTAP | DLENR | LEIN | LENUM |
| KZDIF | LTAP | LGNUM | T336 | LGNUM |
| KZDIF | LTAP | KZDIF | T336 | KZDIF |
| KZDIF | LTAP | MANDT | T336 | MANDT |
| LDEST | LTAP | LDEST | TSP03 | PADEST |
| LETYP | LTAP | MANDT | T307 | MANDT |
| LETYP | LTAP | LGNUM | T307 | LGNUM |
| LETYP | LTAP | LETYP | T307 | LETYP |
| LGNUM | LTAP | MANDT | T300 | MANDT |
| LGNUM | LTAP | LGNUM | T300 | LGNUM |
| LGORT | LTAP | MANDT | T001L | MANDT |
| LGORT | LTAP | WERKS | T001L | WERKS |
| LGORT | LTAP | LGORT | T001L | LGORT |
| MATNR | LTAP | MANDT | MARA | MANDT |
| MATNR | LTAP | MATNR | MARA | MATNR |
| MEINS | LTAP | MANDT | T006 | MANDT |
| MEINS | LTAP | MEINS | T006 | MSEHI |
| NLBER | LTAP | MANDT | T302 | MANDT |
| NLBER | LTAP | LGNUM | T302 | LGNUM |
| NLBER | LTAP | NLTYP | T302 | LGTYP |
| NLBER | LTAP | NLBER | T302 | LGBER |
| NLENR | LTAP | MANDT | LEIN | MANDT |
| NLENR | LTAP | NLENR | LEIN | LENUM |
| NLTYP | LTAP | MANDT | T301 | MANDT |
| NLTYP | LTAP | LGNUM | T301 | LGNUM |
| NLTYP | LTAP | NLTYP | T301 | LGTYP |
| RLBER | LTAP | LGNUM | T302 | LGNUM |
| RLBER | LTAP | RLTYP | T302 | LGTYP |
| RLBER | LTAP | RLBER | T302 | LGBER |
| RLBER | LTAP | MANDT | T302 | MANDT |
| RLTYP | LTAP | MANDT | T301 | MANDT |
| RLTYP | LTAP | LGNUM | T301 | LGNUM |
| RLTYP | LTAP | RLTYP | T301 | LGTYP |
| SOBKZ | LTAP | MANDT | T148 | MANDT |
| SOBKZ | LTAP | SOBKZ | T148 | SOBKZ |
| VLBER | LTAP | VLTYP | T302 | LGTYP |
| VLBER | LTAP | VLBER | T302 | LGBER |
| VLBER | LTAP | MANDT | T302 | MANDT |
| VLBER | LTAP | LGNUM | T302 | LGNUM |
| VLENR | LTAP | MANDT | LEIN | MANDT |
| VLENR | LTAP | VLENR | LEIN | LENUM |
| VLTYP | LTAP | MANDT | T301 | MANDT |
| VLTYP | LTAP | LGNUM | T301 | LGNUM |
| VLTYP | LTAP | VLTYP | T301 | LGTYP |
| WERKS | LTAP | MANDT | T001W | MANDT |
| WERKS | LTAP | WERKS | T001W | WERKS |
| WIRME | LTAP | WIRME | T006 | MSEHI |
| WIRME | LTAP | MANDT | T006 | MANDT |
| ZEIEI | LTAP | MANDT | T006 | MANDT |
| ZEIEI | LTAP | ZEIEI | T006 | MSEHI |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/ltap.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
