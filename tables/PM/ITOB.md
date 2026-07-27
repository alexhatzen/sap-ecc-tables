---
table_name: ITOB
module: PM
short_description: "Generated Table for View"
source_url: https://leanx.eu/en/sap/table/itob.html
scraped_date: 2026-07-27
field_count: 199
key_field_count: 135
fk_relationship_count: 133
---

# ITOB — Generated Table for View

## Overview
ITOB (Generated Table for View) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link ITOB to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| EQUNR | Y | EQUNR |  | CHAR | 18 | 0 | Equipment Number |
| ERDAT | Y | ERDAT |  | DATS | 8 | 0 | Date on Which Record Was Created |
| ERNAM | Y | ERNAM |  | CHAR | 12 | 0 | Name of Person who Created the Object |
| AEDAT | Y | AEDAT |  | DATS | 8 | 0 | Changed On |
| AENAM | Y | AENAM |  | CHAR | 12 | 0 | Name of Person Who Changed Object |
| BEGRU | Y | IAUTG | T370B | CHAR | 4 | 0 | Technical object authorization group |
| EQTYP | Y | EQTYP | T370T | CHAR | 1 | 0 | Equipment category |
| EQART | Y | EQART | T370K | CHAR | 10 | 0 | Type of Technical Object |
| LVORM | Y | RESERVE_CHAR_001 |  | CHAR | 1 | 0 | SAP Development Reserve: Format CHAR, Length 1 |
| INVNR | Y | INVNR |  | CHAR | 25 | 0 | Inventory number |
| GROES | Y | GROSS |  | CHAR | 18 | 0 | Size/dimension |
| BRGEW | Y | OBJ_WEIGHT |  | QUAN | 13 | 3 | Weight of object |
| GEWEI | Y | WEIGHT_UNIT | T006 | UNIT | 3 | 0 | Unit of weight |
| ANSDT | Y | ANDTI |  | DATS | 8 | 0 | Acquisition date |
| ANSWT | Y | ANSWT |  | CURR | 13 | 2 | Acquisition Value |
| WAERS | Y | WAERS | TCURC | CUKY | 5 | 0 | Currency Key |
| ELIEF | Y | ELIEF | LFA1 | CHAR | 10 | 0 | Vendor number |
| GWLEN | Y | GWLEN |  | DATS | 8 | 0 | Date on which the warranty ends |
| GWLDT | Y | GWLDT |  | DATS | 8 | 0 | Warranty Date |
| WDBWT | Y | WDBWT |  | CURR | 13 | 2 | Equipment replacement value |
| HERST | Y | HERST |  | CHAR | 30 | 0 | Manufacturer of asset |
| HERLD | Y | HERLD | T005 | CHAR | 3 | 0 | Country of manufacture |
| HZEIN | Y | HZEIN |  | CHAR | 30 | 0 | Manufacturer drawing number |
| SERGE | Y | SERGE |  | CHAR | 30 | 0 | Manufacturer serial number |
| TYPBZ | Y | TYPBZ |  | CHAR | 20 | 0 | Manufacturer model number |
| BAUJJ | Y | BAUJJ |  | CHAR | 4 | 0 | Year of construction |
| BAUMM | Y | BAUMM |  | CHAR | 2 | 0 | Month of construction |
| APLKZ | Y | APLKZ |  | CHAR | 1 | 0 | Indicator: Task List Exists |
| AULDT | Y | AULDT |  | DATS | 8 | 0 | First delivery date of the equipment |
| INBDT | Y | ILOM_DATAB |  | DATS | 8 | 0 | Start-up Date of the Technical Object |
| EQLFN | Y | EQLFN |  | NUMC | 3 | 0 | Consecutive numbering of EquipUsagePeriods on same day |
| GWLDV | Y | GWLDV |  | DATS | 8 | 0 | Warranty date for Sales and Distribution |
| EQDAT | Y | EQDAT |  | DATS | 8 | 0 | Date, intended for SAP internal use |
| EQBER | Y | EQBER |  | CHAR | 30 | 0 | Technical information, intended for SAP internal use |
| EQNUM | Y | EQNUM |  | NUMC | 9 | 0 | Numerical field, intended for SAP internal use |
| OBJNR | Y | J_OBJNR |  | CHAR | 22 | 0 | Object number |
| EQSNR | Y | EQSNR | EQSE | CHAR | 18 | 0 | EQSE Number |
| CUOBJ | Y | CUOBJ |  | NUMC | 18 | 0 | Configuration (internal object number) |
| KRFKZ | Y | KRFKZ |  | CHAR | 1 | 0 | Referenced Configuration |
| KMATN | Y | KMATN | MARA | CHAR | 18 | 0 | Configurable Material |
| MATNR | Y | MATNR | MARA | CHAR | 18 | 0 | Material Number |
| SERNR | Y | GERNR |  | CHAR | 18 | 0 | Serial Number |
| WERK | Y | WERKS_D | T001W | CHAR | 4 | 0 | Plant |
| LAGER | Y | LGORT_D | T001L | CHAR | 4 | 0 | Storage Location |
| CHARGE | Y | CHARG_D | MCH1 | CHAR | 10 | 0 | Batch Number |
| KUNDE | Y | KUNDSE | KNA1 | CHAR | 10 | 0 | Customer to Whom Serial Number was Delivered |
| WARPL | Y | WARPL | MPLA | CHAR | 12 | 0 | Maintenance Plan |
| IMRC_POINT | Y | IMRC_POINT | IMPTT | CHAR | 12 | 0 | Measuring Point |
| REVLV | Y | REVLV |  | CHAR | 2 | 0 | Revision Level |
| MGANR | Y | MGANR | BGMK | CHAR | 20 | 0 | Master warranty number |
| BEGRUI | Y | INH_BEGRUI |  | CHAR | 1 | 0 | Data origin for authorization group field |
| S_EQUI | Y | EQUIP_KNZ |  | CHAR | 1 | 0 | Equipment data exists |
| S_SERIAL | Y | KZKSD |  | CHAR | 1 | 0 | Serial data when maintaining equipment |
| S_KONFI | Y | KONFKNZ |  | CHAR | 1 | 0 | Configuration supported |
| S_SALE | Y | SDKNZ |  | CHAR | 1 | 0 | Sales equipment |
| S_FHM | Y | FHMKZ |  | CHAR | 1 | 0 | Equip. category relevant to production resources and tools |
| S_ELSE | Y | ELSE_KNZ |  | CHAR | 1 | 0 | Indicator: Other Data Active |
| S_ISU | Y | ISU_KNZ |  | CHAR | 1 | 0 | IS-U data |
| S_EQBS | Y | KZEQBS |  | CHAR | 1 | 0 | EQSI Exists |
| S_FLEET | Y | FLEET_KNZ |  | CHAR | 1 | 0 | Indicator: Fleet object active |
| BSTVP | Y | BSTVP |  | CHAR | 1 | 0 | Stock Check for Serial Numbers |
| SPARTE | Y | SPARTE | TSPA | CHAR | 2 | 0 | Division |
| HANDLE | Y | ITOBTMP_TSEGGUID |  | CHAR | 22 | 0 | SAP Development Reserve: Integration of Date Segment (Key) |
| TSEGTP | Y | ITOBTMP_TSEGTEMPLA |  | CHAR | 10 | 0 | SAP Development Reserve: Integration Date Segment (Tempate) |
| EMATN | Y | EMATN |  | CHAR | 18 | 0 | Material Number Corresponding to Manufacturer Part Number |
| ACT_CHANGE_AA | Y | AAPM_ACT_CHANGE_AA |  | CHAR | 1 | 0 | Change Equipment Master when Changing Asset |
| S_CC | Y | CCC_KNZ |  | CHAR | 1 | 0 | Configuration Control Data |
| DATLWB | Y | DATLWB |  | DATS | 8 | 0 | Date of Last Goods Movement |
| UII | Y | UII_CHAR72 |  | CHAR | 72 | 0 | Unique Item Identifier |
| IUID_TYPE | Y | IUID_TYPE | TIUID_TYPE | CHAR | 10 | 0 | Structure Type of UII |
| UII_PLANT | Y | UII_PLANT |  | CHAR | 4 | 0 | Plant Responsible for UII |
| /GEP/PASSENGER | Y | /GEP/FLEET_D_PASSENGER |  | NUMC | 2 | 0 | Number of Passengers |
| /GEP/AUTOM | Y | /GEP/FLEET_D_AUTOM |  | CHAR | 1 | 0 | Vehicle Equipment: Automatic Transmission |
| /GEP/KLIMA | Y | /GEP/FLEET_D_KLIMA |  | CHAR | 1 | 0 | Vehicle Equipment: Air Conditioning |
| /GEP/DACHG | Y | /GEP/FLEET_D_DACHG |  | CHAR | 1 | 0 | Vehicle Equipment: Roof Rack |
| /GEP/SCHNEEK | Y | /GEP/FLEET_D_SCHNEEK |  | CHAR | 1 | 0 | Vehicle Equipment: Snow Chains |
| /GEP/WINTERR | Y | /GEP/FLEET_D_WINTERR |  | CHAR | 1 | 0 | Vehicle Equipment: Snow Tyres |
| /GEP/VHCAT | Y | /GEP/FLEET_D_VHCAT |  | CHAR | 2 | 0 | Vehicle Type |
| EQEXT_ACTIVE | Y | /ISDFPS/DE_LM_DB_EQEXT_ACTIVE |  | CHAR | 1 | 0 | Backpack Table /isdfps/lmeqext Active |
| /MRSS/ID_PROFILE | Y | /MRSS/T_REQU_UPD |  | CHAR | 1 | 0 | Requirements Profile Was Changed Manually |
| /MRSS/PROF_GUID | Y | /MRSS/T_RSG_GUID |  | RAW | 16 | 0 | GUID |
| /MRSS/PROF_KEY | Y | /MRSS/T_RSG_REQUID |  | CHAR | 10 | 0 | Profile Key |
| /MRSS/DATACHANGE | Y | /MRSS/T_USCREENCTL_DATACHANGED |  | CHAR | 1 | 0 | Data was changed in the controls on the user screen |
| EQUI_SRTYPE | Y | COCF_SR_SRTYPE | COCF_CU_SRTYPE | CHAR | 10 | 0 | Shift Report Type |
| EQUI_SNTYPE | Y | COCF_SN_SNTYPE | TQ80 | CHAR | 2 | 0 | Shift Note Type |
| EQLB_DUTY | Y | DIACL_DUTY |  | CHAR | 1 | 0 | Logbook Duty |
| EQLB_HIDE | Y | DIACL_HIDE |  | CHAR | 1 | 0 | Hide Logbook Display |
| DATBI | Y | DATBI |  | DATS | 8 | 0 | Valid To Date |
| EQUZN | Y | EQNNR |  | NUMC | 3 | 0 | Number of next EquipUsagePeriod on same day |
| TIMBI | Y | TIMBI |  | TIMS | 6 | 0 | Equipment usage period time stamp |
| ESTAI | Y | RESERVE_CHAR_001 |  | CHAR | 1 | 0 | SAP Development Reserve: Format CHAR, Length 1 |
| ESTAE | Y | RESERVE_CHAR_004 |  | CHAR | 4 | 0 | SAP Development reserve: Format CHAR, length 4 |
| STNAM | Y | RESERVE_CHAR_012 |  | CHAR | 12 | 0 | SAP Development Reserve: Format CHAR, Length 12 |
| DATAB | Y | DATAB |  | DATS | 8 | 0 | Valid-From Date |
| IWERK | Y | IWERK | T399I | CHAR | 4 | 0 | Maintenance Planning Plant |
| IWERKI | Y | INHER |  | CHAR | 1 | 0 | Data origin indicator |
| SUBMT | Y | SUBMT | MARA | CHAR | 18 | 0 | Construction type material of the object |
| MAPAR | Y | MAPAR |  | CHAR | 30 | 0 | Manufacturer part number |
| HEQUI | Y | HEQUI | EQUI | CHAR | 18 | 0 | Superordinate Equipment |
| INGRP | Y | INGRP | T024I | CHAR | 3 | 0 | Planner Group for Customer Service and Plant Maintenance |
| INGRPI | Y | INHER |  | CHAR | 1 | 0 | Data origin indicator |
| PM_OBJTY | Y | PM_OBJTY |  | CHAR | 2 | 0 | Object Type of CIM Resources for Work Center |
| TIDNR | Y | TIDNR |  | CHAR | 25 | 0 | Technical identification number |
| TIDNRI | Y | INHER |  | CHAR | 1 | 0 | Data origin indicator |
| KUND1 | Y | KUND1 | KNA1 | CHAR | 10 | 0 | Customer number |
| KUND2 | Y | KUND2 | KNA1 | CHAR | 10 | 0 | End customer number |
| KUND3 | Y | KUND3 | KNA1 | CHAR | 10 | 0 | Operator |
| LIZNR | Y | LIZNR |  | CHAR | 20 | 0 | Equipment license number |
| RBNR | Y | RBNR | T352B | CHAR | 9 | 0 | Catalog Profile |
| EZDAT | Y | EQDAT |  | DATS | 8 | 0 | Date, intended for SAP internal use |
| EZBER | Y | EQBER |  | CHAR | 30 | 0 | Technical information, intended for SAP internal use |
| EZNUM | Y | EQNUM |  | NUMC | 9 | 0 | Numerical field, intended for SAP internal use |
| RBNR_I | Y | INHER |  | CHAR | 1 | 0 | Data origin indicator |
| IBLNR | Y | IBLNR |  | CHAR | 10 | 0 | Physical Inventory Document |
| BLDAT | Y | BLDAT |  | DATS | 8 | 0 | Document Date in Document |
| PVS_FOCUS | Y | PVS_GUID_CCC |  | RAW | 16 | 0 | Internal Identification for PVS Objects |
| PPEGUID | Y | PVS_GUID_CCC |  | RAW | 16 | 0 | Internal Identification for PVS Objects |
| TECHS | Y | TECHS |  | CHAR | 12 | 0 | Parameter Variant/Standard Variant |
| FUNCID | Y | CCC_FUNCID |  | CHAR | 40 | 0 | Function Identifier |
| FRCFIT | Y | CCC_FRCFIT |  | CHAR | 1 | 0 | Indicator: Forced Installation/Dismantling |
| FRCRMV | Y | CCC_FRCRMV |  | CHAR | 1 | 0 | Force Dismantling Flag |
| LVORM_Z | Y | RESERVE_CHAR_001 |  | CHAR | 1 | 0 | SAP Development Reserve: Format CHAR, Length 1 |
| EQLFN_Z | Y | EQLFN |  | NUMC | 3 | 0 | Consecutive numbering of EquipUsagePeriods on same day |
| ERDAT_Z | Y | ERDAT |  | DATS | 8 | 0 | Date on Which Record Was Created |
| ERNAM_Z | Y | ERNAM |  | CHAR | 12 | 0 | Name of Person who Created the Object |
| AEDAT_Z | Y | AEDAT |  | DATS | 8 | 0 | Changed On |
| AENAM_Z | Y | AENAM |  | CHAR | 12 | 0 | Name of Person Who Changed Object |
| WKCTR | Y | LGWID | CRID | NUMC | 8 | 0 | Object ID of the Work Center |
| WKCTRI | Y | INHER |  | CHAR | 1 | 0 | Data origin indicator |
| SPRAS | Y | SPRAS | T002 | LANG | 1 | 0 | Language Key |
| KZLTX | Y | KZLTA |  | CHAR | 1 | 0 | Long Text Indicator |
| TXASP | Y | KZMLA |  | CHAR | 1 | 0 | Primary language indicator for text segment |
| SHTXT | Y | KTX01 |  | CHAR | 40 | 0 | Description of technical object |
| TPLNR | Y | TPLNR |  | CHAR | 30 | 0 | Functional Location |
| MLANG |  | MLANG | T002 | LANG | 1 | 0 | Primary language for object texts |
| TPLKZ |  | TPLKZ | T370S | CHAR | 5 | 0 | Functional location structure indicator |
| FLTYP |  | FLTYP | T370F | CHAR | 1 | 0 | Functional location category |
| TPLMA |  | TPLMA | IFLOT | CHAR | 30 | 0 | Superior functional location |
| TRPNR |  | TRPNR | IRLOT | CHAR | 30 | 0 | Reference functional location |
| PSTAE |  | RESERVE_CHAR_004 |  | CHAR | 4 | 0 | SAP Development reserve: Format CHAR, length 4 |
| SUBMTI |  | INH_SUBMTI |  | CHAR | 1 | 0 | Data origin for construction type field |
| MAPARI |  | RESERVE_CHAR_001 |  | CHAR | 1 | 0 | SAP Development Reserve: Format CHAR, Length 1 |
| IEQUI |  | IEQUI |  | CHAR | 1 | 0 | Installation of equipment allowed at the functional location |
| IEQUII |  | INH_IEQUII |  | CHAR | 1 | 0 | Data origin for equip. inst. allowed field |
| EINZL |  | EINZL |  | CHAR | 1 | 0 | Single equipment installation at functional location |
| POSNR |  | ILOM_POSNR |  | CHAR | 4 | 0 | Position in superior technical object |
| ISTYP |  | ILOM_ISTYP |  | CHAR | 1 | 0 | Object category for Industry Solutions (IS) |
| PREMS |  | ILOM_PREMS |  | CHAR | 10 | 0 | Premise |
| FLLB_DUTY |  | DIACL_DUTY |  | CHAR | 1 | 0 | Logbook Duty |
| FLLB_HIDE |  | DIACL_HIDE |  | CHAR | 1 | 0 | Hide Logbook Display |
| IFLOT_SRTYPE |  | ILOM_SR_SRTYPE |  | CHAR | 10 | 0 | Shift Report Type for Object |
| IFLOT_SNTYPE |  | ILOM_SN_SNTYPE | TQ80 | CHAR | 2 | 0 | Notification Type for Shift Note for Object |
| ILOAN |  | ILOAN |  | CHAR | 12 | 0 | Location and account assignment for technical object |
| ABCKZ |  | ABCKZ | T370C | CHAR | 1 | 0 | ABC indicator for technical object |
| ABCKZI |  | INH_ABCKZI |  | CHAR | 1 | 0 | Data origin for ABC indicator field |
| EQFNR |  | EQFNR |  | CHAR | 30 | 0 | Sort field |
| EQFNRI |  | INH_EQFNRI |  | CHAR | 1 | 0 | Data origin for sort field |
| SWERK |  | SWERK | T001W | CHAR | 4 | 0 | Maintenance plant |
| SWERKI |  | INH_SWERKI |  | CHAR | 1 | 0 | Data origin for maintenance plant field |
| STORT |  | PMLOC | T499S | CHAR | 10 | 0 | Location of maintenance object |
| STORTI |  | INH_STORTI |  | CHAR | 1 | 0 | Data origin for location field |
| MSGRP |  | RAUMNR |  | CHAR | 8 | 0 | Room |
| MSGRPI |  | INH_MSGRPI |  | CHAR | 1 | 0 | Data origin for room number field |
| BEBER |  | BEBER | T357 | CHAR | 3 | 0 | Plant section |
| BEBERI |  | INH_BEBERI |  | CHAR | 1 | 0 | Data origin for plant section field |
| CR_OBJTY |  | CR_OBJTY |  | CHAR | 2 | 0 | Object types of the CIM resource |
| PPSID |  | PPSID | CRID | NUMC | 8 | 0 | Object ID of PP work center |
| PPSIDI |  | INH_PPSIDI |  | CHAR | 1 | 0 | Data origin for PP work center field |
| GSBER |  | GSBER | TGSB | CHAR | 4 | 0 | Business Area |
| GSBERI |  | INH_GSBERI |  | CHAR | 1 | 0 | Data origin for business area field |
| KOKRS |  | KOKRS | TKA01 | CHAR | 4 | 0 | Controlling Area |
| KOKRSI |  | INH_KOKRSI |  | CHAR | 1 | 0 | Data origin for controlling area field |
| KOSTL |  | KOSTL | CSKS | CHAR | 10 | 0 | Cost Center |
| KOSTLI |  | INH_KOSTLI |  | CHAR | 1 | 0 | Data origin for cost center field |
| PROID |  | PS_PSP_PNR | PRPS | NUMC | 8 | 0 | Work Breakdown Structure Element (WBS Element) |
| PROIDI |  | INH_PROIDI |  | CHAR | 1 | 0 | Data origin for WBS element field |
| BUKRS |  | BUKRS | T001 | CHAR | 4 | 0 | Company Code |
| BUKRSI |  | INH_BUKRSI |  | CHAR | 1 | 0 | Data origin for company code field |
| ANLNR |  | ANLN1 | ANLH | CHAR | 12 | 0 | Main Asset Number |
| ANLNRI |  | INH_ANLNRI |  | CHAR | 1 | 0 | Data origin for asset main no./sub-no. fields |
| ANLUN |  | ANLN2 | ANLA | CHAR | 4 | 0 | Asset Subnumber |
| ANLUNI |  | INHER |  | CHAR | 1 | 0 | Data origin indicator |
| DAUFN |  | DAUFN | AUFK | CHAR | 12 | 0 | Standing order number |
| DAUFNI |  | INH_DAUFNI |  | CHAR | 1 | 0 | Data origin of standing order number field |
| AUFNR |  | ILOM_ORDST | AUFK | CHAR | 12 | 0 | Settlement order |
| AUFNRI |  | INH_AUFNRI |  | CHAR | 1 | 0 | Data origin for settlement order field |
| TPLNRI |  | INH_TPLNRI |  | CHAR | 1 | 0 | Data origin for functional location field |
| VKORG |  | VKORG | TVKO | CHAR | 4 | 0 | Sales Organization |
| VKORGI |  | INH_VKORGI |  | CHAR | 1 | 0 | Data origin for sales organization field |
| VTWEG |  | VTWEG | TVKOV | CHAR | 2 | 0 | Distribution Channel |
| VTWEGI |  | INH_VTWEGI |  | CHAR | 1 | 0 | Data origin of distribution channel field |
| SPART |  | SPART | TVTA | CHAR | 2 | 0 | Division |
| SPARTI |  | INH_SPARTI |  | CHAR | 1 | 0 | Data origin for division field |
| ADRNR |  | AD_ADDRNUM | ADRC | CHAR | 10 | 0 | Address number |
| ADRNRI |  | INH_ADRNRI |  | CHAR | 1 | 0 | Data origin for address field |
| OWNER |  | ILOM_OWNER |  | CHAR | 1 | 0 | Object reference indicator |
| VKBUR |  | VKBUR | TVKBZ | CHAR | 4 | 0 | Sales Office |
| VKGRP |  | VKGRP | TVBVK | CHAR | 3 | 0 | Sales Group |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| ABCKZ | ITOB | MANDT | T370C | MANDT |
| ABCKZ | ITOB | ABCKZ | T370C | ABCKZ |
| ADRNR | ITOB | MANDT | ADRC | CLIENT |
| ADRNR | ITOB | ADRNR | ADRC | ADDRNUMBER |
| ADRNR | * |  | ADRC | DATE_FROM |
| ADRNR | * |  | ADRC | NATION |
| ANLNR | ITOB | MANDT | ANLH | MANDT |
| ANLNR | ITOB | BUKRS | ANLH | BUKRS |
| ANLNR | ITOB | ANLNR | ANLH | ANLN1 |
| ANLUN | ITOB | ANLNR | ANLA | ANLN1 |
| ANLUN | ITOB | ANLUN | ANLA | ANLN2 |
| ANLUN | ITOB | MANDT | ANLA | MANDT |
| ANLUN | ITOB | BUKRS | ANLA | BUKRS |
| AUFNR | ITOB | MANDT | AUFK | MANDT |
| AUFNR | ITOB | AUFNR | AUFK | AUFNR |
| BEBER | ITOB | MANDT | T357 | MANDT |
| BEBER | ITOB | SWERK | T357 | WERKS |
| BEBER | ITOB | BEBER | T357 | BEBER |
| BEGRU | ITOB | MANDT | T370B | MANDT |
| BEGRU | ITOB | BEGRU | T370B | BEGRU |
| BUKRS | ITOB | BUKRS | T001 | BUKRS |
| BUKRS | ITOB | MANDT | T001 | MANDT |
| CHARGE | ITOB | MANDT | MCH1 | MANDT |
| CHARGE | ITOB | MATNR | MCH1 | MATNR |
| CHARGE | ITOB | CHARGE | MCH1 | CHARG |
| DAUFN | ITOB | MANDT | AUFK | MANDT |
| DAUFN | ITOB | DAUFN | AUFK | AUFNR |
| ELIEF | ITOB | ELIEF | LFA1 | LIFNR |
| ELIEF | ITOB | MANDT | LFA1 | MANDT |
| EQART | ITOB | MANDT | T370K | MANDT |
| EQART | ITOB | EQART | T370K | EQART |
| EQSNR | ITOB | MANDT | EQSE | MANDT |
| EQSNR | ITOB | EQSNR | EQSE | EQSNR |
| EQTYP | ITOB | MANDT | T370T | MANDT |
| EQTYP | ITOB | EQTYP | T370T | EQTYP |
| EQUI_SNTYPE | ITOB | MANDT | TQ80 | MANDT |
| EQUI_SNTYPE | ITOB | EQUI_SNTYPE | TQ80 | QMART |
| EQUI_SRTYPE | ITOB | MANDT | COCF_CU_SRTYPE | MANDT |
| EQUI_SRTYPE | ITOB | EQUI_SRTYPE | COCF_CU_SRTYPE | SRTYPE |
| FLTYP | ITOB | FLTYP | T370F | FLTYP |
| FLTYP | ITOB | MANDT | T370F | MANDT |
| GEWEI | ITOB | MANDT | T006 | MANDT |
| GEWEI | ITOB | GEWEI | T006 | MSEHI |
| GSBER | ITOB | MANDT | TGSB | MANDT |
| GSBER | ITOB | GSBER | TGSB | GSBER |
| HEQUI | ITOB | HEQUI | EQUI | EQUNR |
| HEQUI | ITOB | MANDT | EQUI | MANDT |
| HERLD | ITOB | HERLD | T005 | LAND1 |
| HERLD | ITOB | MANDT | T005 | MANDT |
| IFLOT_SNTYPE | SYST | MANDT | TQ80 | MANDT |
| IFLOT_SNTYPE | ITOB | IFLOT_SNTYPE | TQ80 | QMART |
| IMRC_POINT | ITOB | MANDT | IMPTT | MANDT |
| IMRC_POINT | ITOB | IMRC_POINT | IMPTT | POINT |
| INGRP | ITOB | INGRP | T024I | INGRP |
| INGRP | ITOB | MANDT | T024I | MANDT |
| INGRP | ITOB | IWERK | T024I | IWERK |
| IUID_TYPE | ITOB | IUID_TYPE | TIUID_TYPE | IUID_TYPE |
| IWERK | ITOB | MANDT | T399I | MANDT |
| IWERK | ITOB | IWERK | T399I | IWERK |
| KMATN | ITOB | MANDT | MARA | MANDT |
| KMATN | ITOB | KMATN | MARA | MATNR |
| KOKRS | ITOB | MANDT | TKA01 | MANDT |
| KOKRS | ITOB | KOKRS | TKA01 | KOKRS |
| KOSTL | ITOB | KOSTL | CSKS | KOSTL |
| KOSTL | SYST | DATUM | CSKS | DATBI |
| KOSTL | ITOB | MANDT | CSKS | MANDT |
| KOSTL | ITOB | KOKRS | CSKS | KOKRS |
| KUND1 | ITOB | MANDT | KNA1 | MANDT |
| KUND1 | ITOB | KUND1 | KNA1 | KUNNR |
| KUND2 | ITOB | MANDT | KNA1 | MANDT |
| KUND2 | ITOB | KUND2 | KNA1 | KUNNR |
| KUND3 | ITOB | MANDT | KNA1 | MANDT |
| KUND3 | ITOB | KUND3 | KNA1 | KUNNR |
| KUNDE | ITOB | MANDT | KNA1 | MANDT |
| KUNDE | ITOB | KUNDE | KNA1 | KUNNR |
| LAGER | ITOB | MANDT | T001L | MANDT |
| LAGER | ITOB | WERK | T001L | WERKS |
| LAGER | ITOB | LAGER | T001L | LGORT |
| MANDT | ITOB | MANDT | T000 | MANDT |
| MATNR | ITOB | MANDT | MARA | MANDT |
| MATNR | ITOB | MATNR | MARA | MATNR |
| MGANR | ITOB | MGANR | BGMK | MGANR |
| MGANR | ITOB | MANDT | BGMK | MANDT |
| MLANG | ITOB | MLANG | T002 | SPRAS |
| PPSID | ITOB | MANDT | CRID | MANDT |
| PPSID | ITOB | CR_OBJTY | CRID | OBJTY |
| PPSID | ITOB | PPSID | CRID | OBJID |
| PROID | ITOB | MANDT | PRPS | MANDT |
| PROID | ITOB | PROID | PRPS | PSPNR |
| RBNR | ITOB | MANDT | T352B | MANDT |
| RBNR | ITOB | RBNR | T352B | RBNR |
| SPART | ITOB | MANDT | TVTA | MANDT |
| SPART | ITOB | VKORG | TVTA | VKORG |
| SPART | ITOB | VTWEG | TVTA | VTWEG |
| SPART | ITOB | SPART | TVTA | SPART |
| SPARTE | ITOB | MANDT | TSPA | MANDT |
| SPARTE | ITOB | SPARTE | TSPA | SPART |
| SPRAS | ITOB | SPRAS | T002 | SPRAS |
| STORT | ITOB | STORT | T499S | STAND |
| STORT | ITOB | MANDT | T499S | MANDT |
| STORT | ITOB | SWERK | T499S | WERKS |
| SUBMT | ITOB | SUBMT | MARA | MATNR |
| SUBMT | ITOB | MANDT | MARA | MANDT |
| SWERK | ITOB | MANDT | T001W | MANDT |
| SWERK | ITOB | SWERK | T001W | WERKS |
| TPLKZ | ITOB | MANDT | T370S | MANDT |
| TPLKZ | ITOB | TPLKZ | T370S | TPLKZ |
| TPLMA | ITOB | MANDT | IFLOT | MANDT |
| TPLMA | ITOB | TPLMA | IFLOT | TPLNR |
| TRPNR | ITOB | TRPNR | IRLOT | TRPNR |
| TRPNR | ITOB | MANDT | IRLOT | MANDT |
| VKBUR | ITOB | VKBUR | TVKBZ | VKBUR |
| VKBUR | ITOB | MANDT | TVKBZ | MANDT |
| VKBUR | ITOB | VKORG | TVKBZ | VKORG |
| VKBUR | ITOB | VTWEG | TVKBZ | VTWEG |
| VKBUR | ITOB | SPART | TVKBZ | SPART |
| VKGRP | ITOB | VKGRP | TVBVK | VKGRP |
| VKGRP | ITOB | MANDT | TVBVK | MANDT |
| VKGRP | ITOB | VKBUR | TVBVK | VKBUR |
| VKORG | ITOB | MANDT | TVKO | MANDT |
| VKORG | ITOB | VKORG | TVKO | VKORG |
| VTWEG | ITOB | VTWEG | TVKOV | VTWEG |
| VTWEG | ITOB | MANDT | TVKOV | MANDT |
| VTWEG | ITOB | VKORG | TVKOV | VKORG |
| WAERS | ITOB | MANDT | TCURC | MANDT |
| WAERS | ITOB | WAERS | TCURC | WAERS |
| WARPL | ITOB | WARPL | MPLA | WARPL |
| WARPL | ITOB | MANDT | MPLA | MANDT |
| WERK | ITOB | MANDT | T001W | MANDT |
| WERK | ITOB | WERK | T001W | WERKS |
| WKCTR | ITOB | MANDT | CRID | MANDT |
| WKCTR | ITOB | PM_OBJTY | CRID | OBJTY |
| WKCTR | ITOB | WKCTR | CRID | OBJID |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/itob.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
