---
table_name: AFVV
module: PP
short_description: "DB structure of the quantities/dates/values in the operation"
source_url: https://leanx.eu/en/sap/table/afvv.html
scraped_date: 2026-07-27
field_count: 182
key_field_count: 3
fk_relationship_count: 60
---

# AFVV — DB structure of the quantities/dates/values in the operation

## Overview
AFVV (DB structure of the quantities/dates/values in the operation) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link AFVV to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| AUFPL | Y | CO_AUFPL |  | NUMC | 10 | 0 | Routing number of operations in the order |
| APLZL | Y | CO_APLZL | AFVC | NUMC | 8 | 0 | General counter for order |
| MEINH |  | VORME | T006 | UNIT | 3 | 0 | Unit of Measure for Activity/Operation |
| UMREN |  | CP_UMREN |  | DEC | 5 | 0 | Denominator for converting rtg and op units of measure |
| UMREZ |  | CP_UMREZ |  | DEC | 5 | 0 | Numerator for converting task list and oper. un. of measure |
| BMSCH |  | BMSCH |  | QUAN | 13 | 3 | Base Quantity |
| ZMERH |  | DZMERH |  | QUAN | 9 | 3 | Break |
| ZEIER |  | DZEIER | T006 | UNIT | 3 | 0 | Unit for the break time |
| VGE01 |  | VGWRTEH | T006 | UNIT | 3 | 0 | Unit of measure for the standard value |
| VGW01 |  | VGWRT |  | QUAN | 9 | 3 | Standard Value |
| VGE02 |  | VGWRTEH | T006 | UNIT | 3 | 0 | Unit of measure for the standard value |
| VGW02 |  | VGWRT |  | QUAN | 9 | 3 | Standard Value |
| VGE03 |  | VGWRTEH | T006 | UNIT | 3 | 0 | Unit of measure for the standard value |
| VGW03 |  | VGWRT |  | QUAN | 9 | 3 | Standard Value |
| VGE04 |  | VGWRTEH | T006 | UNIT | 3 | 0 | Unit of measure for the standard value |
| VGW04 |  | VGWRT |  | QUAN | 9 | 3 | Standard Value |
| VGE05 |  | VGWRTEH | T006 | UNIT | 3 | 0 | Unit of measure for the standard value |
| VGW05 |  | VGWRT |  | QUAN | 9 | 3 | Standard Value |
| VGE06 |  | VGWRTEH | T006 | UNIT | 3 | 0 | Unit of measure for the standard value |
| VGW06 |  | VGWRT |  | QUAN | 9 | 3 | Standard Value |
| ZEIMU |  | DZEIMU | T006 | UNIT | 3 | 0 | Unit for the minimum overlap time |
| ZMINU |  | DZMINU |  | QUAN | 9 | 3 | Minimum overlap time |
| MINWE |  | MINWEI |  | QUAN | 13 | 3 | Minimum Send-Ahead Quantity |
| ZEIMB |  | DZEIMB | T006 | UNIT | 3 | 0 | Unit for the minimum processing time |
| ZMINB |  | DZMINB |  | QUAN | 9 | 3 | Minimum processing time |
| ZEILM |  | DZEILM | T006 | UNIT | 3 | 0 | Unit for the maximum wait time |
| ZLMAX |  | DZLMAX |  | QUAN | 9 | 3 | Maximum wait time |
| ZEILP |  | DZEILP | T006 | UNIT | 3 | 0 | Unit for the required wait time |
| ZLPRO |  | DZLPRO |  | QUAN | 9 | 3 | Minimum wait time |
| ZEIWN |  | DZEIWN | T006 | UNIT | 3 | 0 | Unit for the standard queue time |
| ZWNOR |  | DZWNOR |  | QUAN | 9 | 3 | Standard queue time |
| ZEIWM |  | DZEIWM | T006 | UNIT | 3 | 0 | Unit for the minumum queue time |
| ZWMIN |  | DZWMIN |  | QUAN | 9 | 3 | Minimum queue time |
| ZEITN |  | DZEITN | T006 | UNIT | 3 | 0 | Unit for the standard move time |
| ZTNOR |  | DZTNOR |  | QUAN | 9 | 3 | Standard move time |
| ZEITM |  | DZEITM | T006 | UNIT | 3 | 0 | Unit for the minimum move time |
| ZTMIN |  | DZTMIN |  | QUAN | 9 | 3 | Minimum move time |
| PLIFZ |  | PLIFZ |  | DEC | 3 | 0 | Planned Delivery Time in Days |
| DAUNO |  | DAUNOR |  | QUAN | 5 | 1 | Normal duration of the activity |
| DAUNE |  | DAUNORE | T006 | UNIT | 3 | 0 | Normal duration/unit |
| DAUMI |  | DAUMIN |  | QUAN | 5 | 1 | Minimum activity duration |
| DAUME |  | DAUMINE | T006 | UNIT | 3 | 0 | Unit for the minimum duration |
| EINSA |  | EINSCHRA |  | CHAR | 1 | 0 | Constraint on the basic start date for the activity |
| EINSE |  | EINSCHRE |  | CHAR | 1 | 0 | Constraint on the finish date of the activity |
| ARBEI |  | ARBEIT |  | QUAN | 7 | 1 | Work involved in the activity |
| ARBEH |  | ARBEITE | T006 | UNIT | 3 | 0 | Unit for work |
| MGVRG |  | MGVRG |  | QUAN | 13 | 3 | Operation Quantity |
| ASVRG |  | ASVRG |  | QUAN | 13 | 3 | Operation scrap |
| LMNGA |  | LMNGA |  | QUAN | 13 | 3 | Total Yield Confirmed |
| XMNGA |  | XMNGA |  | QUAN | 13 | 3 | Total scrap quantity confirmed |
| GMNGA |  | GMNGA |  | QUAN | 13 | 3 | Confirmed yield in order unit of measure |
| ISM01 |  | CO_RUMNG |  | QUAN | 13 | 3 | Previously confirmed activity |
| ISM02 |  | CO_RUMNG |  | QUAN | 13 | 3 | Previously confirmed activity |
| ISM03 |  | CO_RUMNG |  | QUAN | 13 | 3 | Previously confirmed activity |
| ISM04 |  | CO_RUMNG |  | QUAN | 13 | 3 | Previously confirmed activity |
| ISM05 |  | CO_RUMNG |  | QUAN | 13 | 3 | Previously confirmed activity |
| ISM06 |  | CO_RUMNG |  | QUAN | 13 | 3 | Previously confirmed activity |
| ISMNW |  | CO_ISMNW |  | QUAN | 13 | 3 | Actual work |
| FSAVD |  | FSAVD |  | DATS | 8 | 0 | Earliest scheduled start: Execution (date) |
| FSAVZ |  | FSAVZ |  | TIMS | 6 | 0 | Earliest scheduled start: Execution (time) |
| FSSBD |  | FSSBD |  | DATS | 8 | 0 | Earliest scheduled start: Processing (date) |
| FSSBZ |  | FSSBZ |  | TIMS | 6 | 0 | Earliest scheduled start: Processing (time) |
| FSSAD |  | FSSAD |  | DATS | 8 | 0 | Earliest scheduled start: Teardown (date) |
| FSSAZ |  | FSSAZ |  | TIMS | 6 | 0 | Earliest scheduled start: Teardown (time) |
| FSEDD |  | FSEDD |  | DATS | 8 | 0 | Earliest scheduled finish: Execution (date) |
| FSEDZ |  | FSEDZ |  | TIMS | 6 | 0 | Earliest scheduled finish: Execution (time) |
| FSSLD |  | FSSLD |  | DATS | 8 | 0 | Earliest scheduled start: Wait (date) |
| FSSLZ |  | FSSLZ |  | TIMS | 6 | 0 | Earliest scheduled start: Wait (time) |
| FSELD |  | FSELD |  | DATS | 8 | 0 | Earliest scheduled finish: Wait (date) |
| FSELZ |  | FSELZ |  | TIMS | 6 | 0 | Earliest scheduled finish: Wait (time) |
| SSAVD |  | SSAVD |  | DATS | 8 | 0 | Latest scheduled start: Execution (date) |
| SSAVZ |  | SSAVZ |  | TIMS | 6 | 0 | Latest scheduled start: Execution (time) |
| SSSBD |  | SSSBD |  | DATS | 8 | 0 | Latest scheduled start: Processing (date) |
| SSSBZ |  | SSSBZ |  | TIMS | 6 | 0 | Latest scheduled start: Processing (time) |
| SSSAD |  | SSSAD |  | DATS | 8 | 0 | Latest scheduled start: Teardown (date) |
| SSSAZ |  | SSSAZ |  | TIMS | 6 | 0 | Latest scheduled start: Teardown (time) |
| SSEDD |  | SSEDD |  | DATS | 8 | 0 | Latest scheduled finish: Execution (date) |
| SSEDZ |  | SSEDZ |  | TIMS | 6 | 0 | Latest scheduled finish: Execution (time) |
| SSSLD |  | SSSLD |  | DATS | 8 | 0 | Latest scheduled start: Wait time (date) |
| SSSLZ |  | SSSLZ |  | TIMS | 6 | 0 | Latest scheduled start: Wait time |
| SSELD |  | SSELD |  | DATS | 8 | 0 | Latest scheduled finish: Wait time (date) |
| SSELZ |  | SSELZ |  | TIMS | 6 | 0 | Latest scheduled finish: Wait time |
| ISAVD |  | ISAVD |  | DATS | 8 | 0 | Actual operation start (date) |
| IEAVD |  | IEAVD |  | DATS | 8 | 0 | Actual finish of operation (date) |
| ISDD |  | ISDD |  | DATS | 8 | 0 | Actual start: Execution (date) |
| ISDZ |  | ISDZ |  | TIMS | 6 | 0 | Actual start: Execution/setup (time) |
| IERD |  | IERD |  | DATS | 8 | 0 | Actual finish: Setup (date) |
| IERZ |  | IERZ |  | TIMS | 6 | 0 | Actual finish: Setup (time) |
| ISBD |  | ISBD |  | DATS | 8 | 0 | Actual start: Processing (date) |
| ISBZ |  | ISBZ |  | TIMS | 6 | 0 | Actual start: Processing (time) |
| IEBD |  | IEBD |  | DATS | 8 | 0 | Actual finish: Processing (date) |
| IEBZ |  | IEBZ |  | TIMS | 6 | 0 | Actual processing finish (time) |
| ISAD |  | ISAD |  | DATS | 8 | 0 | Actual start: Teardown (date) |
| ISAZ |  | ISAZ |  | TIMS | 6 | 0 | Actual start: Teardown (time) |
| IEDD |  | IEDD |  | DATS | 8 | 0 | Actual finish: Execution (date) |
| IEDZ |  | IEDZ |  | TIMS | 6 | 0 | Actual finish: Execution (time) |
| PEDD |  | CO_PEDD |  | DATS | 8 | 0 | Forecast finish date of operation from confirmation |
| PEDZ |  | CO_PEDZ |  | TIMS | 6 | 0 | Forecast finish time of operation from confirmation |
| PUFFR |  | PUFFR_FREI |  | DEC | 3 | 0 | Free float |
| PUFGS |  | PUFFR_GESM |  | DEC | 3 | 0 | Total float |
| NTANF |  | VORGABESTD |  | DATS | 8 | 0 | Constraint for activity start (Basic) |
| NTANZ |  | VORGABESTZ |  | TIMS | 6 | 0 | Constraint for activity start time (Basic) |
| NTEND |  | VORGABEEND2 |  | DATS | 8 | 0 | Constraint for Finish of Activity (Basic) |
| NTENZ |  | VORGABEENZ |  | TIMS | 6 | 0 | Basic finish time of the activity |
| EWSTD |  | EWSTARTD |  | DATS | 8 | 0 | Forecasted start date for the activity |
| EWSTZ |  | EWSTARTZ |  | TIMS | 6 | 0 | Forecast start time of the activity |
| EWEND |  | EWENDED |  | DATS | 8 | 0 | Forecast finish date |
| EWENZ |  | EWENDEZ |  | TIMS | 6 | 0 | Forecast finish time for the activity |
| EWDAN |  | EWDAN |  | QUAN | 5 | 1 | Normal duration (from forecast) of activity |
| EWDNE |  | EWDNE | T006 | UNIT | 3 | 0 | Unit for forecast normal duration |
| EWDAM |  | EWDAM |  | QUAN | 5 | 1 | Minimum duration (from forecast) for activity |
| EWDME |  | EWDME | T006 | UNIT | 3 | 0 | Unit for forecast minimum duration |
| EWSTE |  | PS_RESTE |  | CHAR | 1 | 0 | Forecast date constraint on activity finish |
| EWSTA |  | PS_RESTA |  | CHAR | 1 | 0 | Forecast date constraint on activity start |
| WARTZ |  | WARTEZEIT |  | FLTP | 16 | 16 | Queue time used for scheduling |
| WRTZE |  | WTRZE |  | UNIT | 3 | 0 | Unit of measure for queue time |
| RUEST |  | RUEST |  | FLTP | 16 | 16 | Setup time |
| RSTZE |  | RSTZE |  | UNIT | 3 | 0 | Unit of measure for setup time |
| BEARZ |  | BEARZEIT |  | FLTP | 16 | 16 | Processing time |
| BEAZE |  | BEAZE |  | UNIT | 3 | 0 | Unit of measure for processing time |
| ABRUE |  | ABRUE |  | FLTP | 16 | 16 | Teardown |
| ARUZE |  | ARUZE |  | UNIT | 3 | 0 | Unit of measure for teardown |
| LIEGZ |  | LIEGEZEIT |  | FLTP | 16 | 16 | Wait time used for scheduling |
| LIGZE |  | LIGZE |  | UNIT | 3 | 0 | Unit of measure for wait time |
| TRANZ |  | TRANSZEIT |  | FLTP | 16 | 16 | Move time used for scheduling |
| TRAZE |  | TRAZE |  | UNIT | 3 | 0 | Unit of measure for move time |
| ISERH |  | ISERH |  | QUAN | 9 | 3 | Confirmed break time |
| OFM01 |  | CO_SCHAETZ |  | QUAN | 9 | 3 | Forecast value used to update the standard value |
| OFM02 |  | CO_SCHAETZ |  | QUAN | 9 | 3 | Forecast value used to update the standard value |
| OFM03 |  | CO_SCHAETZ |  | QUAN | 9 | 3 | Forecast value used to update the standard value |
| OFM04 |  | CO_SCHAETZ |  | QUAN | 9 | 3 | Forecast value used to update the standard value |
| OFM05 |  | CO_SCHAETZ |  | QUAN | 9 | 3 | Forecast value used to update the standard value |
| OFM06 |  | CO_SCHAETZ |  | QUAN | 9 | 3 | Forecast value used to update the standard value |
| OFMNW |  | OFMNW |  | QUAN | 7 | 1 | Forecasted work (actual + remaining) |
| BZOFFB |  | CP_OBZOFFB | TCA54 | CHAR | 2 | 0 | Reference date for start of sub-operation |
| EHOFFB |  | CP_OEHOFFB | T006 | UNIT | 3 | 0 | Unit for offset to start |
| OFFSTB |  | CP_OOFFSTB |  | QUAN | 5 | 0 | Offset to sub-operation start |
| OFFSTE |  | CP_OOFFSTE |  | QUAN | 5 | 0 | Offset to sub-operation finish |
| BZOFFE |  | CP_OBZOFFE | TCA54 | CHAR | 2 | 0 | Reference date for finish of sub-operation |
| EHOFFE |  | CP_OEHOFFE | T006 | UNIT | 3 | 0 | Unit for offset to finish |
| FPAVD |  | FPAVD |  | DATS | 8 | 0 | Earliest scheduled start date (forecast) |
| FPAVZ |  | FPAVZ |  | TIMS | 6 | 0 | Earliest scheduled start time (forecast) |
| FPEDD |  | FPEDD |  | DATS | 8 | 0 | Earliest scheduled finish date (forecast) |
| FPEDZ |  | FPEDZ |  | TIMS | 6 | 0 | Earliest scheduled finish time (forecast) |
| SPAVD |  | SPAVD |  | DATS | 8 | 0 | Latest scheduled start date (forecast) |
| SPAVZ |  | SPAVZ |  | TIMS | 6 | 0 | Latest scheduled start time (forecast) |
| SPEDD |  | SPEDD |  | DATS | 8 | 0 | Latest scheduled finish date (forecast) |
| SPEDZ |  | SPEDZ |  | TIMS | 6 | 0 | Latest scheduled finish time (forecast) |
| BEAZP |  | BEAZEP |  | UNIT | 3 | 0 | Unit of processing time (Forecast) |
| PUFGP |  | PPUFF_GESM |  | DEC | 3 | 0 | Total float (from forecast) |
| PUFFP |  | PPUFF_FREI |  | DEC | 3 | 0 | Free float (from forecast) |
| BEARP |  | PBEARZEIT |  | FLTP | 16 | 16 | Processing time (forecast) |
| EPANF |  | EPANF |  | DATS | 8 | 0 | Dispatched start date for operation |
| EPANZ |  | EPANZ |  | TIMS | 6 | 0 | Dispatched start time for operation |
| EPEND |  | EPEND |  | DATS | 8 | 0 | Dispatched finish date |
| EPENZ |  | EPENZ |  | TIMS | 6 | 0 | Dispatched finish time |
| PDAU |  | PDAU |  | QUAN | 5 | 1 | Forecasted duration of activity from confirmation |
| PDAE |  | PDAE | T006 | UNIT | 3 | 0 | Unit of the forecasted duration from the confirmation |
| KNOTE |  | KNOTE | TVKN | CHAR | 10 | 0 | Transportation Connection Points |
| VSTZW |  | VSTZW | TVTZ | CHAR | 4 | 0 | Deadline function |
| VSTGA |  | VSTGA | TVTG | CHAR | 4 | 0 | Deadline deviation reason |
| QRASTZEHT |  | QRASTZEHT |  | UNIT | 3 | 0 | Time Unit |
| QRASTZFAK |  | QRASTZFAK |  | DEC | 5 | 2 | Time Factor |
| QRASTMENG |  | QRASTMENG |  | QUAN | 13 | 3 | Quantity Between Two Inspections |
| QRASTEREH |  | QRASTEREH |  | UNIT | 3 | 0 | Grid Unit of Measure |
| AUFKT |  | AFAKT |  | DEC | 3 | 0 | Execution Factor |
| RMNGA |  | RMNGA |  | QUAN | 13 | 3 | Total confirmed rework quantity |
| ILE01 |  | CO_ISMNGEH |  | UNIT | 3 | 0 | Unit of measure for the activity to be confirmed |
| ILE02 |  | CO_ISMNGEH |  | UNIT | 3 | 0 | Unit of measure for the activity to be confirmed |
| ILE03 |  | CO_ISMNGEH |  | UNIT | 3 | 0 | Unit of measure for the activity to be confirmed |
| ILE04 |  | CO_ISMNGEH |  | UNIT | 3 | 0 | Unit of measure for the activity to be confirmed |
| ILE05 |  | CO_ISMNGEH |  | UNIT | 3 | 0 | Unit of measure for the activity to be confirmed |
| ILE06 |  | CO_ISMNGEH |  | UNIT | 3 | 0 | Unit of measure for the activity to be confirmed |
| RWFAK |  | RWFAK |  | DEC | 5 | 3 | Rework factor (is not used yet) |
| IPRZ1 |  | CO_IPRZS |  | QUAN | 13 | 3 | Confirmed quantity/work for business process |
| IPRE1 |  | RU_IPRZE |  | UNIT | 3 | 0 | Unit of measurement for conf. quantity for business process |
| IPRK1 |  | RU_IPRZK |  | CHAR | 1 | 0 | No remaining quantity expected for business process |
| TAKT |  | LD_TAKT |  | NUMC | 4 | 0 | takt within a line segment |
| OPRZ1 |  | OPRZ1 |  | QUAN | 13 | 3 | Remaining quantity for business process |
| OPRE1 |  | OPRE1 |  | UNIT | 3 | 0 | Unit for remaining quantity of business process |
| PSPM_INDICATOR |  | PSPM_INDICATOR |  | CHAR | 1 | 0 | Indicates PMCS date influence activity scheduling |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| APLZL | AFVV | MANDT | AFVC | MANDT |
| APLZL | AFVV | AUFPL | AFVC | AUFPL |
| APLZL | AFVV | APLZL | AFVC | APLZL |
| ARBEH | AFVKI | MANDT | T006 | MANDT |
| ARBEH | AFVV | ARBEH | T006 | MSEHI |
| BZOFFB | AFVV | BZOFFB | TCA54 | BZOFF |
| BZOFFE | AFVV | BZOFFE | TCA54 | BZOFF |
| DAUME | AFVKI | MANDT | T006 | MANDT |
| DAUME | AFVV | DAUME | T006 | MSEHI |
| DAUNE | AFVKI | MANDT | T006 | MANDT |
| DAUNE | AFVV | DAUNE | T006 | MSEHI |
| EHOFFB | AFVV | EHOFFB | T006 | MSEHI |
| EHOFFB | AFVKI | MANDT | T006 | MANDT |
| EHOFFE | AFVKI | MANDT | T006 | MANDT |
| EHOFFE | AFVV | EHOFFE | T006 | MSEHI |
| EWDME | AFVVK | MANDT | T006 | MANDT |
| EWDME | AFVV | EWDME | T006 | MSEHI |
| EWDNE | AFVVK | MANDT | T006 | MANDT |
| EWDNE | AFVV | EWDNE | T006 | MSEHI |
| KNOTE | SYST | MANDT | TVKN | MANDT |
| KNOTE | AFVV | KNOTE | TVKN | KNOTE |
| MANDT | AFVV | MANDT | T000 | MANDT |
| MEINH | AFVKI | MANDT | T006 | MANDT |
| MEINH | AFVV | MEINH | T006 | MSEHI |
| PDAE | AFVGK | MANDT | T006 | MANDT |
| PDAE | AFVV | PDAE | T006 | MSEHI |
| VGE01 | AFVKI | MANDT | T006 | MANDT |
| VGE01 | AFVV | VGE01 | T006 | MSEHI |
| VGE02 | AFVKI | MANDT | T006 | MANDT |
| VGE02 | AFVV | VGE02 | T006 | MSEHI |
| VGE03 | AFVV | VGE03 | T006 | MSEHI |
| VGE03 | AFVKI | MANDT | T006 | MANDT |
| VGE04 | AFVKI | MANDT | T006 | MANDT |
| VGE04 | AFVV | VGE04 | T006 | MSEHI |
| VGE05 | AFVKI | MANDT | T006 | MANDT |
| VGE05 | AFVV | VGE05 | T006 | MSEHI |
| VGE06 | AFVKI | MANDT | T006 | MANDT |
| VGE06 | AFVV | VGE06 | T006 | MSEHI |
| VSTGA | SYST | MANDT | TVTG | MANDT |
| VSTGA | AFVV | VSTGA | TVTG | VSTGA |
| VSTZW | AFVV | VSTZW | TVTZ | VSTZW |
| VSTZW | SYST | MANDT | TVTZ | MANDT |
| ZEIER | AFVKI | MANDT | T006 | MANDT |
| ZEIER | AFVV | ZEIER | T006 | MSEHI |
| ZEILM | AFVKI | MANDT | T006 | MANDT |
| ZEILM | AFVV | ZEILM | T006 | MSEHI |
| ZEILP | AFVKI | MANDT | T006 | MANDT |
| ZEILP | AFVV | ZEILP | T006 | MSEHI |
| ZEIMB | AFVKI | MANDT | T006 | MANDT |
| ZEIMB | AFVV | ZEIMB | T006 | MSEHI |
| ZEIMU | AFVV | ZEIMU | T006 | MSEHI |
| ZEIMU | AFVKI | MANDT | T006 | MANDT |
| ZEITM | AFVKI | MANDT | T006 | MANDT |
| ZEITM | AFVV | ZEITM | T006 | MSEHI |
| ZEITN | AFVKI | MANDT | T006 | MANDT |
| ZEITN | AFVV | ZEITN | T006 | MSEHI |
| ZEIWM | AFVKI | MANDT | T006 | MANDT |
| ZEIWM | AFVV | ZEIWM | T006 | MSEHI |
| ZEIWN | AFVKI | MANDT | T006 | MANDT |
| ZEIWN | AFVV | ZEIWN | T006 | MSEHI |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/afvv.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
