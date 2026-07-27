---
table_name: EQUI
module: PM
short_description: "Equipment master data"
source_url: https://leanx.eu/en/sap/table/equi.html
scraped_date: 2026-07-27
field_count: 90
key_field_count: 2
fk_relationship_count: 45
---

# EQUI — Equipment master data

## Overview
EQUI (Equipment master data) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link EQUI to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| EQUNR | Y | EQUNR |  | CHAR | 18 | 0 | Equipment Number |
| ERDAT |  | ERDAT |  | DATS | 8 | 0 | Date on Which Record Was Created |
| ERNAM |  | ERNAM |  | CHAR | 12 | 0 | Name of Person who Created the Object |
| EQASP |  | EQASP | T002 | LANG | 1 | 0 | Language in Which the Piece of Equipment was Entered |
| AEDAT |  | AEDAT |  | DATS | 8 | 0 | Changed On |
| AENAM |  | AENAM |  | CHAR | 12 | 0 | Name of Person Who Changed Object |
| BEGRU |  | IAUTG | T370B | CHAR | 4 | 0 | Technical object authorization group |
| EQTYP |  | EQTYP | T370T | CHAR | 1 | 0 | Equipment category |
| EQART |  | EQART | T370K | CHAR | 10 | 0 | Type of Technical Object |
| LVORM |  | RESERVE_CHAR_001 |  | CHAR | 1 | 0 | SAP Development Reserve: Format CHAR, Length 1 |
| INVNR |  | INVNR |  | CHAR | 25 | 0 | Inventory number |
| GROES |  | GROSS |  | CHAR | 18 | 0 | Size/dimension |
| BRGEW |  | OBJ_WEIGHT |  | QUAN | 13 | 3 | Weight of object |
| GEWEI |  | WEIGHT_UNIT | T006 | UNIT | 3 | 0 | Unit of weight |
| ANSDT |  | ANDTI |  | DATS | 8 | 0 | Acquisition date |
| ANSWT |  | ANSWT |  | CURR | 13 | 2 | Acquisition Value |
| WAERS |  | WAERS | TCURC | CUKY | 5 | 0 | Currency Key |
| ELIEF |  | ELIEF | LFA1 | CHAR | 10 | 0 | Vendor number |
| GWLEN |  | GWLEN |  | DATS | 8 | 0 | Date on which the warranty ends |
| GWLDT |  | GWLDT |  | DATS | 8 | 0 | Warranty Date |
| WDBWT |  | WDBWT |  | CURR | 13 | 2 | Equipment replacement value |
| HERST |  | HERST |  | CHAR | 30 | 0 | Manufacturer of asset |
| HERLD |  | HERLD | T005 | CHAR | 3 | 0 | Country of manufacture |
| HZEIN |  | HZEIN |  | CHAR | 30 | 0 | Manufacturer drawing number |
| SERGE |  | SERGE |  | CHAR | 30 | 0 | Manufacturer serial number |
| TYPBZ |  | TYPBZ |  | CHAR | 20 | 0 | Manufacturer model number |
| BAUJJ |  | BAUJJ |  | CHAR | 4 | 0 | Year of construction |
| BAUMM |  | BAUMM |  | CHAR | 2 | 0 | Month of construction |
| APLKZ |  | APLKZ |  | CHAR | 1 | 0 | Indicator: Task List Exists |
| AULDT |  | AULDT |  | DATS | 8 | 0 | First delivery date of the equipment |
| INBDT |  | ILOM_DATAB |  | DATS | 8 | 0 | Start-up Date of the Technical Object |
| GERNR |  | GERNR |  | CHAR | 18 | 0 | Serial Number |
| EQLFN |  | EQLFN |  | NUMC | 3 | 0 | Consecutive numbering of EquipUsagePeriods on same day |
| GWLDV |  | GWLDV |  | DATS | 8 | 0 | Warranty date for Sales and Distribution |
| EQDAT |  | EQDAT |  | DATS | 8 | 0 | Date, intended for SAP internal use |
| EQBER |  | EQBER |  | CHAR | 30 | 0 | Technical information, intended for SAP internal use |
| EQNUM |  | EQNUM |  | NUMC | 9 | 0 | Numerical field, intended for SAP internal use |
| OBJNR |  | J_OBJNR |  | CHAR | 22 | 0 | Object number |
| EQSNR |  | EQSNR | EQSE | CHAR | 18 | 0 | EQSE Number |
| CUOBJ |  | CUOBJ |  | NUMC | 18 | 0 | Configuration (internal object number) |
| KRFKZ |  | KRFKZ |  | CHAR | 1 | 0 | Referenced Configuration |
| KMATN |  | KMATN | MARA | CHAR | 18 | 0 | Configurable Material |
| MATNR |  | MATNR | MARA | CHAR | 18 | 0 | Material Number |
| SERNR |  | GERNR |  | CHAR | 18 | 0 | Serial Number |
| WERK |  | WERKS_D | T001W | CHAR | 4 | 0 | Plant |
| LAGER |  | LGORT_D | T001L | CHAR | 4 | 0 | Storage Location |
| CHARGE |  | CHARG_D | MCH1 | CHAR | 10 | 0 | Batch Number |
| KUNDE |  | KUNDSE | KNA1 | CHAR | 10 | 0 | Customer to Whom Serial Number was Delivered |
| WARPL |  | WARPL | MPLA | CHAR | 12 | 0 | Maintenance Plan |
| IMRC_POINT |  | IMRC_POINT | IMPTT | CHAR | 12 | 0 | Measuring Point |
| REVLV |  | REVLV |  | CHAR | 2 | 0 | Revision Level |
| MGANR |  | MGANR | BGMK | CHAR | 20 | 0 | Master warranty number |
| BEGRUI |  | INH_BEGRUI |  | CHAR | 1 | 0 | Data origin for authorization group field |
| S_EQUI |  | EQUIP_KNZ |  | CHAR | 1 | 0 | Equipment data exists |
| S_SERIAL |  | KZKSD |  | CHAR | 1 | 0 | Serial data when maintaining equipment |
| S_KONFI |  | KONFKNZ |  | CHAR | 1 | 0 | Configuration supported |
| S_SALE |  | SDKNZ |  | CHAR | 1 | 0 | Sales equipment |
| S_FHM |  | FHMKZ |  | CHAR | 1 | 0 | Equip. category relevant to production resources and tools |
| S_ELSE |  | ELSE_KNZ |  | CHAR | 1 | 0 | Indicator: Other Data Active |
| S_ISU |  | ISU_KNZ |  | CHAR | 1 | 0 | IS-U data |
| S_EQBS |  | KZEQBS |  | CHAR | 1 | 0 | EQSI Exists |
| S_FLEET |  | FLEET_KNZ |  | CHAR | 1 | 0 | Indicator: Fleet object active |
| BSTVP |  | BSTVP |  | CHAR | 1 | 0 | Stock Check for Serial Numbers |
| SPARTE |  | SPARTE | TSPA | CHAR | 2 | 0 | Division |
| HANDLE |  | ITOBTMP_TSEGGUID |  | CHAR | 22 | 0 | SAP Development Reserve: Integration of Date Segment (Key) |
| TSEGTP |  | ITOBTMP_TSEGTEMPLA |  | CHAR | 10 | 0 | SAP Development Reserve: Integration Date Segment (Tempate) |
| EMATN |  | EMATN |  | CHAR | 18 | 0 | Material Number Corresponding to Manufacturer Part Number |
| ACT_CHANGE_AA |  | AAPM_ACT_CHANGE_AA |  | CHAR | 1 | 0 | Change Equipment Master when Changing Asset |
| S_CC |  | CCC_KNZ |  | CHAR | 1 | 0 | Configuration Control Data |
| DATLWB |  | DATLWB |  | DATS | 8 | 0 | Date of Last Goods Movement |
| UII |  | UII_CHAR72 |  | CHAR | 72 | 0 | Unique Item Identifier |
| IUID_TYPE |  | IUID_TYPE | TIUID_TYPE | CHAR | 10 | 0 | Structure Type of UII |
| UII_PLANT |  | UII_PLANT |  | CHAR | 4 | 0 | Plant Responsible for UII |
| /GEP/PASSENGER |  | /GEP/FLEET_D_PASSENGER |  | NUMC | 2 | 0 | Number of Passengers |
| /GEP/AUTOM |  | /GEP/FLEET_D_AUTOM |  | CHAR | 1 | 0 | Vehicle Equipment: Automatic Transmission |
| /GEP/KLIMA |  | /GEP/FLEET_D_KLIMA |  | CHAR | 1 | 0 | Vehicle Equipment: Air Conditioning |
| /GEP/DACHG |  | /GEP/FLEET_D_DACHG |  | CHAR | 1 | 0 | Vehicle Equipment: Roof Rack |
| /GEP/SCHNEEK |  | /GEP/FLEET_D_SCHNEEK |  | CHAR | 1 | 0 | Vehicle Equipment: Snow Chains |
| /GEP/WINTERR |  | /GEP/FLEET_D_WINTERR |  | CHAR | 1 | 0 | Vehicle Equipment: Snow Tyres |
| /GEP/VHCAT |  | /GEP/FLEET_D_VHCAT |  | CHAR | 2 | 0 | Vehicle Type |
| EQEXT_ACTIVE |  | /ISDFPS/DE_LM_DB_EQEXT_ACTIVE |  | CHAR | 1 | 0 | Backpack Table /isdfps/lmeqext Active |
| /MRSS/ID_PROFILE |  | /MRSS/T_REQU_UPD |  | CHAR | 1 | 0 | Requirements Profile Was Changed Manually |
| /MRSS/PROF_GUID |  | /MRSS/T_RSG_GUID |  | RAW | 16 | 0 | GUID |
| /MRSS/PROF_KEY |  | /MRSS/T_RSG_REQUID |  | CHAR | 10 | 0 | Profile Key |
| /MRSS/DATACHANGE |  | /MRSS/T_USCREENCTL_DATACHANGED |  | CHAR | 1 | 0 | Data was changed in the controls on the user screen |
| EQUI_SRTYPE |  | COCF_SR_SRTYPE | COCF_CU_SRTYPE | CHAR | 10 | 0 | Shift Report Type |
| EQUI_SNTYPE |  | COCF_SN_SNTYPE | TQ80 | CHAR | 2 | 0 | Shift Note Type |
| EQLB_DUTY |  | DIACL_DUTY |  | CHAR | 1 | 0 | Logbook Duty |
| EQLB_HIDE |  | DIACL_HIDE |  | CHAR | 1 | 0 | Hide Logbook Display |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| BEGRU | EQUI | MANDT | T370B | MANDT |
| BEGRU | EQUI | BEGRU | T370B | BEGRU |
| CHARGE | EQUI | MANDT | MCH1 | MANDT |
| CHARGE | EQUI | MATNR | MCH1 | MATNR |
| CHARGE | EQUI | CHARGE | MCH1 | CHARG |
| ELIEF | EQUI | ELIEF | LFA1 | LIFNR |
| ELIEF | EQUI | MANDT | LFA1 | MANDT |
| EQART | EQUI | MANDT | T370K | MANDT |
| EQART | EQUI | EQART | T370K | EQART |
| EQASP | EQUI | EQASP | T002 | SPRAS |
| EQSNR | EQUI | MANDT | EQSE | MANDT |
| EQSNR | EQUI | EQSNR | EQSE | EQSNR |
| EQTYP | EQUI | MANDT | T370T | MANDT |
| EQTYP | EQUI | EQTYP | T370T | EQTYP |
| EQUI_SNTYPE | EQUI | MANDT | TQ80 | MANDT |
| EQUI_SNTYPE | EQUI | EQUI_SNTYPE | TQ80 | QMART |
| EQUI_SRTYPE | EQUI | MANDT | COCF_CU_SRTYPE | MANDT |
| EQUI_SRTYPE | EQUI | EQUI_SRTYPE | COCF_CU_SRTYPE | SRTYPE |
| GEWEI | EQUI | MANDT | T006 | MANDT |
| GEWEI | EQUI | GEWEI | T006 | MSEHI |
| HERLD | EQUI | MANDT | T005 | MANDT |
| HERLD | EQUI | HERLD | T005 | LAND1 |
| IMRC_POINT | EQUI | MANDT | IMPTT | MANDT |
| IMRC_POINT | EQUI | IMRC_POINT | IMPTT | POINT |
| IUID_TYPE | EQUI | IUID_TYPE | TIUID_TYPE | IUID_TYPE |
| KMATN | EQUI | MANDT | MARA | MANDT |
| KMATN | EQUI | KMATN | MARA | MATNR |
| KUNDE | EQUI | MANDT | KNA1 | MANDT |
| KUNDE | EQUI | KUNDE | KNA1 | KUNNR |
| LAGER | EQUI | MANDT | T001L | MANDT |
| LAGER | EQUI | WERK | T001L | WERKS |
| LAGER | EQUI | LAGER | T001L | LGORT |
| MANDT | EQUI | MANDT | T000 | MANDT |
| MATNR | EQUI | MANDT | MARA | MANDT |
| MATNR | EQUI | MATNR | MARA | MATNR |
| MGANR | EQUI | MANDT | BGMK | MANDT |
| MGANR | EQUI | MGANR | BGMK | MGANR |
| SPARTE | EQUI | MANDT | TSPA | MANDT |
| SPARTE | EQUI | SPARTE | TSPA | SPART |
| WAERS | EQUI | MANDT | TCURC | MANDT |
| WAERS | EQUI | WAERS | TCURC | WAERS |
| WARPL | EQUI | MANDT | MPLA | MANDT |
| WARPL | EQUI | WARPL | MPLA | WARPL |
| WERK | EQUI | MANDT | T001W | MANDT |
| WERK | EQUI | WERK | T001W | WERKS |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/equi.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
