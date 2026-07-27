---
table_name: AFRU
module: PP
short_description: "Order Confirmations"
source_url: https://leanx.eu/en/sap/table/afru.html
scraped_date: 2026-07-27
field_count: 144
key_field_count: 3
fk_relationship_count: 76
---

# AFRU — Order Confirmations

## Overview
AFRU (Order Confirmations) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link AFRU to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| RUECK | Y | CO_RUECK |  | NUMC | 10 | 0 | Completion confirmation number for the operation |
| RMZHL | Y | CO_RMZHL |  | NUMC | 8 | 0 | Confirmation counter |
| ERSDA |  | RU_ERSDA |  | DATS | 8 | 0 | Confirmation entry date |
| ERNAM |  | RU_ERNAM |  | CHAR | 12 | 0 | Name of the person who entered the confirmation |
| LAEDA |  | LAEDA |  | DATS | 8 | 0 | Date of Last Change |
| AENAM |  | AENAM |  | CHAR | 12 | 0 | Name of Person Who Changed Object |
| BUDAT |  | BUCHDATUM |  | DATS | 8 | 0 | Posting date |
| ARBID |  | OBJEKTID |  | NUMC | 8 | 0 | Object ID |
| WERKS |  | WERKS_D | T001W | CHAR | 4 | 0 | Plant |
| LTXA1 |  | CO_RTEXT |  | CHAR | 40 | 0 | Confirmation text |
| TXTSP |  | SPRAS | T002 | LANG | 1 | 0 | Language Key |
| ISERH |  | ISERH |  | QUAN | 9 | 3 | Confirmed break time |
| ZEIER |  | DZEIER | T006 | UNIT | 3 | 0 | Unit for the break time |
| ILE01 |  | CO_ISMNGEH | T006 | UNIT | 3 | 0 | Unit of measure for the activity to be confirmed |
| ISM01 |  | RU_ISMNG |  | QUAN | 13 | 3 | Activity Currently to be Confirmed |
| ILE02 |  | CO_ISMNGEH | T006 | UNIT | 3 | 0 | Unit of measure for the activity to be confirmed |
| ISM02 |  | RU_ISMNG |  | QUAN | 13 | 3 | Activity Currently to be Confirmed |
| ILE03 |  | CO_ISMNGEH | T006 | UNIT | 3 | 0 | Unit of measure for the activity to be confirmed |
| ISM03 |  | RU_ISMNG |  | QUAN | 13 | 3 | Activity Currently to be Confirmed |
| ILE04 |  | CO_ISMNGEH | T006 | UNIT | 3 | 0 | Unit of measure for the activity to be confirmed |
| ISM04 |  | RU_ISMNG |  | QUAN | 13 | 3 | Activity Currently to be Confirmed |
| ILE05 |  | CO_ISMNGEH | T006 | UNIT | 3 | 0 | Unit of measure for the activity to be confirmed |
| ISM05 |  | RU_ISMNG |  | QUAN | 13 | 3 | Activity Currently to be Confirmed |
| ILE06 |  | CO_ISMNGEH | T006 | UNIT | 3 | 0 | Unit of measure for the activity to be confirmed |
| ISM06 |  | RU_ISMNG |  | QUAN | 13 | 3 | Activity Currently to be Confirmed |
| ABARB |  | CO_ABARB |  | NUMC | 3 | 0 | Confirmation: Degree of processing |
| ISMNW |  | ISMNW |  | QUAN | 7 | 1 | Actual work |
| ISMNE |  | ARBEITE | T006 | UNIT | 3 | 0 | Unit for work |
| LEARR |  | LEARR | CSLA | CHAR | 6 | 0 | Activity Type for Confirmation |
| IDAUR |  | IDAUR |  | QUAN | 5 | 1 | Actual Duration for Confirmation |
| IDAUE |  | IDAURE | T006 | UNIT | 3 | 0 | Unit for actual duration |
| ZCODE |  | DZCODE |  | CHAR | 6 | 0 | Reference number for standard value code |
| LOART |  | LOHNART |  | CHAR | 4 | 0 | Wage Type |
| QUALF |  | QUALF | T423 | CHAR | 2 | 0 | Suitability |
| ANZMA |  | ANZMS |  | DEC | 5 | 2 | Number of employees |
| LOGRP |  | LOHNGRP | T421 | CHAR | 3 | 0 | Wage group |
| GMNGA |  | RU_GMNGA |  | QUAN | 13 | 3 | Previously confirmed yield in order unit of measure |
| LMNGA |  | RU_LMNGA |  | QUAN | 13 | 3 | Yield to Be Confirmed |
| XMNGA |  | RU_XMNGA |  | QUAN | 13 | 3 | Scrap to Be Confirmed |
| GMEIN |  | MEINS | T006 | UNIT | 3 | 0 | Base Unit of Measure |
| MEINH |  | RU_VORME | T006 | UNIT | 3 | 0 | Confirmation unit of measure |
| GRUND |  | CO_AGRND | TRUG | CHAR | 4 | 0 | Reason for Variance |
| PERNR |  | CO_PERNR |  | NUMC | 8 | 0 | Personnel number |
| ISDD |  | RU_ISDD |  | DATS | 8 | 0 | Confirmed date for start of execution |
| ISDZ |  | RU_ISDZ |  | TIMS | 6 | 0 | Confirmed time for 'Execution start' |
| IERD |  | RU_IERD |  | DATS | 8 | 0 | Confirmed date for 'Setup finish' |
| IERZ |  | RU_IERZ |  | TIMS | 6 | 0 | Confirmed time for 'Setup finish' |
| ISBD |  | RU_ISBD |  | DATS | 8 | 0 | Confirmed date for 'Processing start' |
| ISBZ |  | RU_ISBZ |  | TIMS | 6 | 0 | Confirmed time for 'Processing start' |
| IEBD |  | RU_IEBD |  | DATS | 8 | 0 | Confirmed date for 'processing finish' |
| IEBZ |  | RU_IEBZ |  | TIMS | 6 | 0 | Confirmed time for 'processing finish' |
| ISAD |  | RU_ISAD |  | DATS | 8 | 0 | Confirmed date for 'teardown start' |
| ISAZ |  | RU_ISAZ |  | TIMS | 6 | 0 | Confirmed time for 'teardown start' |
| IEDD |  | RU_IEDD |  | DATS | 8 | 0 | Confirmed date for execution finish |
| IEDZ |  | RU_IEDZ |  | TIMS | 6 | 0 | Confirmed time for 'Execution finish' |
| PEDD |  | CO_PEDD |  | DATS | 8 | 0 | Forecast finish date of operation from confirmation |
| PEDZ |  | CO_PEDZ |  | TIMS | 6 | 0 | Forecast finish time of operation from confirmation |
| WABLNR |  | MBLNR |  | CHAR | 10 | 0 | Number of Material Document |
| WEBLNR |  | WEBLNR |  | CHAR | 10 | 0 | Number of a document from a goods movement with errors |
| AUERU |  | AUERU_VS |  | CHAR | 1 | 0 | Partial/Final Confirmation |
| AUSOR |  | AUSBU |  | CHAR | 1 | 0 | Clear Open Reservations |
| STNDR |  | STNDR |  | CHAR | 1 | 0 | Indicator: Standard confirmation |
| MANUR |  | MANUR |  | CHAR | 1 | 0 | Indicator for type of confirmation |
| MEILR |  | MEILR |  | CHAR | 1 | 0 | Indicator: Milestone confirmation carried out |
| AUFPL |  | CO_AUFPL |  | NUMC | 10 | 0 | Routing number of operations in the order |
| APLZL |  | CO_APLZL | AFVC | NUMC | 8 | 0 | General counter for order |
| AUFNR |  | AUFNR | AUFK | CHAR | 12 | 0 | Order Number |
| APLFL |  | PLNFOLGE |  | CHAR | 6 | 0 | Sequence |
| VORNR |  | VORNR |  | CHAR | 4 | 0 | Operation/Activity Number |
| SUMNR |  | SUMKNTNR |  | NUMC | 8 | 0 | Node number of the superior operation |
| OFM01 |  | CO_SCHAETZ |  | QUAN | 9 | 3 | Forecast value used to update the standard value |
| OFE01 |  | RU_PROGVGE | T006 | UNIT | 3 | 0 | Unit of measurement for the forecast standard value |
| LEK01 |  | CO_LEIKZ |  | CHAR | 1 | 0 | Indicator: No remaining activity expected |
| OFM02 |  | CO_SCHAETZ |  | QUAN | 9 | 3 | Forecast value used to update the standard value |
| OFE02 |  | RU_PROGVGE | T006 | UNIT | 3 | 0 | Unit of measurement for the forecast standard value |
| LEK02 |  | CO_LEIKZ |  | CHAR | 1 | 0 | Indicator: No remaining activity expected |
| OFM03 |  | CO_SCHAETZ |  | QUAN | 9 | 3 | Forecast value used to update the standard value |
| OFE03 |  | RU_PROGVGE | T006 | UNIT | 3 | 0 | Unit of measurement for the forecast standard value |
| LEK03 |  | CO_LEIKZ |  | CHAR | 1 | 0 | Indicator: No remaining activity expected |
| OFM04 |  | CO_SCHAETZ |  | QUAN | 9 | 3 | Forecast value used to update the standard value |
| OFE04 |  | RU_PROGVGE | T006 | UNIT | 3 | 0 | Unit of measurement for the forecast standard value |
| LEK04 |  | CO_LEIKZ |  | CHAR | 1 | 0 | Indicator: No remaining activity expected |
| OFM05 |  | CO_SCHAETZ |  | QUAN | 9 | 3 | Forecast value used to update the standard value |
| OFE05 |  | RU_PROGVGE | T006 | UNIT | 3 | 0 | Unit of measurement for the forecast standard value |
| LEK05 |  | CO_LEIKZ |  | CHAR | 1 | 0 | Indicator: No remaining activity expected |
| OFM06 |  | CO_SCHAETZ |  | QUAN | 9 | 3 | Forecast value used to update the standard value |
| OFE06 |  | RU_PROGVGE | T006 | UNIT | 3 | 0 | Unit of measurement for the forecast standard value |
| LEK06 |  | CO_LEIKZ |  | CHAR | 1 | 0 | Indicator: No remaining activity expected |
| OFMNW |  | REMNW |  | QUAN | 7 | 1 | Remaining work |
| OFMNE |  | OFMNE | T006 | UNIT | 3 | 0 | Unit of measure for remaining work |
| LEKNW |  | LEKNW |  | CHAR | 1 | 0 | Indicator: No Remaining Work Expected |
| ODAUR |  | ODAUR |  | QUAN | 5 | 1 | Remaining duration of activity |
| ODAUE |  | ODAUE | T006 | UNIT | 3 | 0 | Unit for remaining duration |
| STOKZ |  | CO_STOKZ |  | CHAR | 1 | 0 | Indicator: Document Has Been Reversed |
| STZHL |  | CO_STZHL |  | NUMC | 8 | 0 | Confirmation counter of cancelled confirmation |
| SMENG |  | MGVRG |  | QUAN | 13 | 3 | Operation Quantity |
| RUECK_MST |  | CO_RUECK |  | NUMC | 10 | 0 | Completion confirmation number for the operation |
| RMZHL_MST |  | CO_RMZHL |  | NUMC | 8 | 0 | Confirmation counter |
| PDSNR |  | PDSNR_D |  | NUMC | 12 | 0 | Sequential number for PDC messages |
| KAPID |  | KAPID | KAKO | NUMC | 8 | 0 | Capacity ID |
| SPLIT |  | CY_SPLIT |  | INT1 | 3 | 0 | Split number |
| ZAUSW |  | DZAUSW |  | NUMC | 8 | 0 | Time Recording ID Number |
| ORIND |  | ORIND |  | CHAR | 1 | 0 | Origin Indicator of PDC Message (Application) |
| ORIGF |  | ORIGF |  | CHAR | 1 | 0 | Origin Indicator of PDC Message |
| CANUM |  | CY_COUNT | KBED | NUMC | 4 | 0 | Counters for cap. rqmts. records (various caps. + indiv.caps |
| BELNR_IST |  | CO_BELNR |  | CHAR | 10 | 0 | Document Number |
| BELNR_UMB |  | CO_BELNR |  | CHAR | 10 | 0 | Document Number |
| RMNGA |  | RU_RMNGA |  | QUAN | 13 | 3 | Current rework quantity to be confirmed |
| CATSBELNR |  | CATSBELNR |  | CHAR | 10 | 0 | Document Number |
| SATZA |  | CO_SATZA |  | CHAR | 3 | 0 | Record type for confirmation |
| ERZET |  | RU_ERZET |  | TIMS | 6 | 0 | Confirmation entry time |
| CATSPRICE |  | CATSPRICE |  | CURR | 11 | 2 | Price in Transaction Currency |
| CATSTCURR |  | TWAER |  | CUKY | 5 | 0 | Transaction Currency |
| CATSPEINH |  | PEINH |  | DEC | 5 | 0 | Price Unit |
| BEMOT |  | BEMOT | TBMOT | CHAR | 2 | 0 | Accounting Indicator |
| IPRZ1 |  | RU_IPRZS |  | QUAN | 13 | 3 | Current quantity to be confirmed for the business process |
| IPRE1 |  | RU_IPRZE | T006 | UNIT | 3 | 0 | Unit of measurement for conf. quantity for business process |
| IPRK1 |  | RU_IPRZK |  | CHAR | 1 | 0 | No remaining quantity expected for business process |
| EXNAM |  | RU_EXNAM |  | CHAR | 12 | 0 | External creator of confirmation |
| EXERD |  | RU_EXERD |  | DATS | 8 | 0 | External date of entry for confirmation |
| EXERZ |  | RU_EXERZ |  | TIMS | 6 | 0 | External time of entry for confirmation |
| PRZ01 |  | CO_PRZNR |  | CHAR | 12 | 0 | Business Process |
| OPRZ1 |  | OPRZ1 |  | QUAN | 13 | 3 | Remaining quantity for business process |
| OPRE1 |  | OPRE1 | T006 | UNIT | 3 | 0 | Unit for remaining quantity of business process |
| SKOKRS |  | KOKRS |  | CHAR | 4 | 0 | Controlling Area |
| SKOSTL |  | SKOSTL |  | CHAR | 10 | 0 | Sender Cost Center |
| NODAT |  | NODAT |  | CHAR | 1 | 0 | Do not update actual date in the operation |
| ISMNU |  | ARBEITE | T006 | UNIT | 3 | 0 | Unit for work |
| OFMNU |  | ARBEITE | T006 | UNIT | 3 | 0 | Unit for work |
| PACKNO |  | PACKNO |  | NUMC | 10 | 0 | Package number |
| EXTID |  | RU_EXTID |  | RAW | 16 | 0 | External Key for Confirmation (for example, from PDC System) |
| SCHGRUP |  | SCHGRUP |  | CHAR | 2 | 0 | Grouping for Shift Definitions and Shift Sequences |
| KAPTPROG |  | KAPTPROG |  | CHAR | 4 | 0 | Shift definition |
| OBMAT |  | UCMAT |  | CHAR | 18 | 0 | Material from Original Batch |
| OBCHA |  | UCCHA |  | CHAR | 10 | 0 | Original Batch |
| LICHA |  | LICHN |  | CHAR | 15 | 0 | Vendor Batch Number |
| MYEAR |  | MJAHR |  | NUMC | 4 | 0 | Material Document Year |
| ME_SFCID |  | CO_MES_INT_SFCID |  | CHAR | 60 | 0 | SFC Number from the ME System |
| ME_2ND_CONF_QTY |  | CO_MES_SECOND_CONF_QTY |  | QUAN | 13 | 3 | Rework Quantity Confirmed from SAP ME |
| ROLE_ID |  | RMAN_PRSP_ROLEID |  | CHAR | 1 | 0 | Role ID for Confirmation in Portal |
| UCMAT |  | MILL_PCMAT |  | CHAR | 18 | 0 | Mill: Material in Process Batch |
| UCCHA |  | MILL_PCCHA |  | CHAR | 10 | 0 | Mill: Process batch |
| WTY_IND |  | WTYSC_WTY_INDICATOR |  | CHAR | 1 | 0 | Warranty indicator |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| APLZL | AFRU | MANDT | AFVC | MANDT |
| APLZL | AFRU | AUFPL | AFVC | AUFPL |
| APLZL | AFRU | APLZL | AFVC | APLZL |
| AUFNR | AFRU | MANDT | AUFK | MANDT |
| AUFNR | AFRU | AUFNR | AUFK | AUFNR |
| BEMOT | AFRU | MANDT | TBMOT | MANDT |
| BEMOT | AFRU | BEMOT | TBMOT | BEMOT |
| CANUM | AFRU | MANDT | KBED | MANDT |
| CANUM | AFVC | BEDID | KBED | BEDID |
| CANUM | AFVC | BEDZL | KBED | BEDZL |
| CANUM | AFRU | CANUM | KBED | CANUM |
| GMEIN | AFRU | MANDT | T006 | MANDT |
| GMEIN | AFRU | GMEIN | T006 | MSEHI |
| GRUND | AFRU | GRUND | TRUG | GRUND |
| GRUND | AFRU | MANDT | TRUG | MANDT |
| GRUND | AFRU | WERKS | TRUG | WERKS |
| IDAUE | AFRU | IDAUE | T006 | MSEHI |
| IDAUE | AFRU | MANDT | T006 | MANDT |
| ILE01 | AFRU | MANDT | T006 | MANDT |
| ILE01 | AFRU | ILE01 | T006 | MSEHI |
| ILE02 | AFRU | MANDT | T006 | MANDT |
| ILE02 | AFRU | ILE02 | T006 | MSEHI |
| ILE03 | AFRU | MANDT | T006 | MANDT |
| ILE03 | AFRU | ILE03 | T006 | MSEHI |
| ILE04 | AFRU | MANDT | T006 | MANDT |
| ILE04 | AFRU | ILE04 | T006 | MSEHI |
| ILE05 | AFRU | ILE05 | T006 | MSEHI |
| ILE05 | AFRU | MANDT | T006 | MANDT |
| ILE06 | AFRU | MANDT | T006 | MANDT |
| ILE06 | AFRU | ILE06 | T006 | MSEHI |
| IPRE1 | AFRU | MANDT | T006 | MANDT |
| IPRE1 | AFRU | IPRE1 | T006 | MSEHI |
| ISMNE | AFRU | ISMNE | T006 | MSEHI |
| ISMNE | AFRU | MANDT | T006 | MANDT |
| ISMNU | AFRU | MANDT | T006 | MANDT |
| ISMNU | AFRU | ISMNU | T006 | MSEHI |
| KAPID | AFRU | MANDT | KAKO | MANDT |
| KAPID | AFRU | KAPID | KAKO | KAPID |
| LEARR | AFVGD | KOKRS | CSLA | KOKRS |
| LEARR | AFRU | LEARR | CSLA | LSTAR |
| LEARR | AFRU | BUDAT | CSLA | DATBI |
| LEARR | AFRU | MANDT | CSLA | MANDT |
| LOGRP | AFRU | MANDT | T421 | MANDT |
| LOGRP | AFRU | WERKS | T421 | WERKS |
| LOGRP | AFRU | LOGRP | T421 | LOGRP |
| MANDT | AFRU | MANDT | T000 | MANDT |
| MEINH | AFRU | MANDT | T006 | MANDT |
| MEINH | AFRU | MEINH | T006 | MSEHI |
| ODAUE | AFRU | MANDT | T006 | MANDT |
| ODAUE | AFRU | ODAUE | T006 | MSEHI |
| OFE01 | AFRU | MANDT | T006 | MANDT |
| OFE01 | AFRU | OFE01 | T006 | MSEHI |
| OFE02 | AFRU | OFE02 | T006 | MSEHI |
| OFE02 | AFRU | MANDT | T006 | MANDT |
| OFE03 | AFRU | MANDT | T006 | MANDT |
| OFE03 | AFRU | OFE03 | T006 | MSEHI |
| OFE04 | AFRU | MANDT | T006 | MANDT |
| OFE04 | AFRU | OFE04 | T006 | MSEHI |
| OFE05 | AFRU | OFE05 | T006 | MSEHI |
| OFE05 | AFRU | MANDT | T006 | MANDT |
| OFE06 | AFRU | MANDT | T006 | MANDT |
| OFE06 | AFRU | OFE06 | T006 | MSEHI |
| OFMNE | AFRU | MANDT | T006 | MANDT |
| OFMNE | AFRU | OFMNE | T006 | MSEHI |
| OFMNU | AFRU | MANDT | T006 | MANDT |
| OFMNU | AFRU | OFMNU | T006 | MSEHI |
| OPRE1 | AFRU | MANDT | T006 | MANDT |
| OPRE1 | AFRU | OPRE1 | T006 | MSEHI |
| QUALF | AFRU | QUALF | T423 | QUALF |
| QUALF | AFRU | MANDT | T423 | MANDT |
| QUALF | AFRU | WERKS | T423 | WERKS |
| TXTSP | AFRU | TXTSP | T002 | SPRAS |
| WERKS | AFRU | MANDT | T001W | MANDT |
| WERKS | AFRU | WERKS | T001W | WERKS |
| ZEIER | AFRU | ZEIER | T006 | MSEHI |
| ZEIER | AFRU | MANDT | T006 | MANDT |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/afru.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
