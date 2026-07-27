---
table_name: ADRC
module: BASIS
short_description: "Addresses (Business Address Services)"
source_url: https://leanx.eu/en/sap/table/adrc.html
scraped_date: 2026-07-27
field_count: 98
key_field_count: 4
fk_relationship_count: 51
---

# ADRC — Addresses (Business Address Services)

## Overview
ADRC (Addresses (Business Address Services)) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link ADRC to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| CLIENT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| ADDRNUMBER | Y | AD_ADDRNUM |  | CHAR | 10 | 0 | Address number |
| DATE_FROM | Y | AD_DATE_FR |  | DATS | 8 | 0 | Valid-from date - in current Release only 00010101 possible |
| NATION | Y | AD_NATION | TSADV | CHAR | 1 | 0 | Version ID for International Addresses |
| DATE_TO |  | AD_DATE_TO |  | DATS | 8 | 0 | Valid-to date in current Release only 99991231 possible |
| TITLE |  | AD_TITLE | TSAD3 | CHAR | 4 | 0 | Form-of-Address Key |
| NAME1 |  | AD_NAME1 |  | CHAR | 40 | 0 | Name 1 |
| NAME2 |  | AD_NAME2 |  | CHAR | 40 | 0 | Name 2 |
| NAME3 |  | AD_NAME3 |  | CHAR | 40 | 0 | Name 3 |
| NAME4 |  | AD_NAME4 |  | CHAR | 40 | 0 | Name 4 |
| NAME_TEXT |  | AD_NAMETXT |  | CHAR | 50 | 0 | Converted name field (with form of address) |
| NAME_CO |  | AD_NAME_CO |  | CHAR | 40 | 0 | c/o name |
| CITY1 |  | AD_CITY1 |  | CHAR | 40 | 0 | City |
| CITY2 |  | AD_CITY2 |  | CHAR | 40 | 0 | District |
| CITY_CODE |  | AD_CITYNUM | ADRCITY | CHAR | 12 | 0 | City code for city/street file |
| CITYP_CODE |  | AD_CITYPNM | ADRCITYPRT | CHAR | 8 | 0 | District code for City and Street file |
| HOME_CITY |  | AD_CITY3 |  | CHAR | 40 | 0 | City (different from postal city) |
| CITYH_CODE |  | AD_CITYHNM | ADRCITY | CHAR | 12 | 0 | Different city for city/street file |
| CHCKSTATUS |  | AD_CHECKST |  | CHAR | 1 | 0 | City file test status |
| REGIOGROUP |  | REGIOGROUP | ADRREGGRP | CHAR | 8 | 0 | Regional structure grouping |
| POST_CODE1 |  | AD_PSTCD1 |  | CHAR | 10 | 0 | City postal code |
| POST_CODE2 |  | AD_PSTCD2 |  | CHAR | 10 | 0 | PO Box Postal Code |
| POST_CODE3 |  | AD_PSTCD3 |  | CHAR | 10 | 0 | Company Postal Code (for Large Customers) |
| PCODE1_EXT |  | AD_PST1XT |  | CHAR | 10 | 0 | (Not Supported)City Postal Code Extension, e.g. ZIP+4+2 Code |
| PCODE2_EXT |  | AD_PST2XT |  | CHAR | 10 | 0 | (Not Supported) PO Box Postal Code Extension |
| PCODE3_EXT |  | AD_PST3XT |  | CHAR | 10 | 0 | (Not Supported) Major Customer Postal Code Extension |
| PO_BOX |  | AD_POBX |  | CHAR | 10 | 0 | PO Box |
| DONT_USE_P |  | AD_NO_USEP | TSAD12 | CHAR | 4 | 0 | PO Box Address Undeliverable Flag |
| PO_BOX_NUM |  | AD_POBXNUM |  | CHAR | 1 | 0 | Flag: PO Box Without Number |
| PO_BOX_LOC |  | AD_POBXLOC |  | CHAR | 40 | 0 | PO Box city |
| CITY_CODE2 |  | AD_CIT2NUM | ADRCITY | CHAR | 12 | 0 | City PO box code (City file) |
| PO_BOX_REG |  | AD_POBXREG | T005S | CHAR | 3 | 0 | Region for PO Box (Country, State, Province, ...) |
| PO_BOX_CTY |  | AD_POBXCTY | T005 | CHAR | 3 | 0 | PO box country |
| POSTALAREA |  | AD_PSTLAR |  | CHAR | 15 | 0 | (Not Supported) Post Delivery District |
| TRANSPZONE |  | LZONE | TZONE | CHAR | 10 | 0 | Transportation zone to or from which the goods are delivered |
| STREET |  | AD_STREET |  | CHAR | 60 | 0 | Street |
| DONT_USE_S |  | AD_NO_USES | TSAD12 | CHAR | 4 | 0 | Street Address Undeliverable Flag |
| STREETCODE |  | AD_STRNUM | ADRSTREET | CHAR | 12 | 0 | Street Number for City/Street File |
| STREETABBR |  | AD_STRABBR | ADRSTRTYPE | CHAR | 2 | 0 | (Not Supported) Abbreviation of Street Name |
| HOUSE_NUM1 |  | AD_HSNM1 |  | CHAR | 10 | 0 | House Number |
| HOUSE_NUM2 |  | AD_HSNM2 |  | CHAR | 10 | 0 | House number supplement |
| HOUSE_NUM3 |  | AD_HSNM3 |  | CHAR | 10 | 0 | (Not supported) House Number Range |
| STR_SUPPL1 |  | AD_STRSPP1 |  | CHAR | 40 | 0 | Street 2 |
| STR_SUPPL2 |  | AD_STRSPP2 |  | CHAR | 40 | 0 | Street 3 |
| STR_SUPPL3 |  | AD_STRSPP3 |  | CHAR | 40 | 0 | Street 4 |
| LOCATION |  | AD_LCTN |  | CHAR | 40 | 0 | Street 5 |
| BUILDING |  | AD_BLDNG |  | CHAR | 20 | 0 | Building (Number or Code) |
| FLOOR |  | AD_FLOOR |  | CHAR | 10 | 0 | Floor in building |
| ROOMNUMBER |  | AD_ROOMNUM |  | CHAR | 10 | 0 | Room or Appartment Number |
| COUNTRY |  | LAND1 | T005 | CHAR | 3 | 0 | Country Key |
| LANGU |  | SPRAS | T002 | LANG | 1 | 0 | Language Key |
| REGION |  | REGIO | T005S | CHAR | 3 | 0 | Region (State, Province, County) |
| ADDR_GROUP |  | AD_GROUP | TSAD7 | CHAR | 4 | 0 | Address Group (Key) (Business Address Services) |
| FLAGGROUPS |  | AD_FLGGP |  | CHAR | 1 | 0 | Flag: There are more address group assignments |
| PERS_ADDR |  | AD_PRSADDR |  | CHAR | 1 | 0 | Flag: This is a personal address |
| SORT1 |  | AD_SORT1 |  | CHAR | 20 | 0 | Search Term 1 |
| SORT2 |  | AD_SORT2 |  | CHAR | 20 | 0 | Search Term 2 |
| SORT_PHN |  | AD_SRTPHN |  | CHAR | 20 | 0 | (Not Supported) Phonetic Search Sort Field |
| DEFLT_COMM |  | AD_COMM | TSAC | CHAR | 3 | 0 | Communication Method (Key) (Business Address Services) |
| TEL_NUMBER |  | AD_TLNMBR1 |  | CHAR | 30 | 0 | First telephone no.: dialling code+number |
| TEL_EXTENS |  | AD_TLXTNS1 |  | CHAR | 10 | 0 | First Telephone No.: Extension |
| FAX_NUMBER |  | AD_FXNMBR1 |  | CHAR | 30 | 0 | First fax no.: dialling code+number |
| FAX_EXTENS |  | AD_FXXTNS1 |  | CHAR | 10 | 0 | First fax no.: extension |
| FLAGCOMM2 |  | AD_FLGCM02 |  | CHAR | 1 | 0 | Flag: Telephone number(s) maintained |
| FLAGCOMM3 |  | AD_FLGCM03 |  | CHAR | 1 | 0 | Flag: Fax number(s) maintained |
| FLAGCOMM4 |  | AD_FLGCM04 |  | CHAR | 1 | 0 | Flag: Teletex number(s) maintained |
| FLAGCOMM5 |  | AD_FLGCM05 |  | CHAR | 1 | 0 | Flag: Telex number(s) maintained |
| FLAGCOMM6 |  | AD_FLGCM06 |  | CHAR | 1 | 0 | Indicator: E-Mail Address(es) Maintained |
| FLAGCOMM7 |  | AD_FLGCM07 |  | CHAR | 1 | 0 | Flag: RML (remote mail) addresse(s) maintained |
| FLAGCOMM8 |  | AD_FLGCM08 |  | CHAR | 1 | 0 | Flag: X.400 addresse(s) maintained |
| FLAGCOMM9 |  | AD_FLGCM09 |  | CHAR | 1 | 0 | Flag: RFC destination(s) maintained |
| FLAGCOMM10 |  | AD_FLGCM10 |  | CHAR | 1 | 0 | Flag: Printer maintained |
| FLAGCOMM11 |  | AD_FLGCM11 |  | CHAR | 1 | 0 | Flag: SSF maintained |
| FLAGCOMM12 |  | AD_FLGCM12 |  | CHAR | 1 | 0 | Flag: URI/FTP address maintained |
| FLAGCOMM13 |  | AD_FLGCM13 |  | CHAR | 1 | 0 | Flag: Pager address maintained |
| ADDRORIGIN |  | AD_ORIGINA | TSAD6 | CHAR | 4 | 0 | (Not Supported) Address Data Source (Key) |
| MC_NAME1 |  | AD_MC_NAME |  | CHAR | 25 | 0 | Name (field NAME1) in upper case for matchcode |
| MC_CITY1 |  | AD_MC_CITY |  | CHAR | 25 | 0 | City name in upper case for search help |
| MC_STREET |  | AD_MC_STRT |  | CHAR | 25 | 0 | Street name in upper case for search help |
| EXTENSION1 |  | AD_EXTENS1 |  | CHAR | 40 | 0 | Extension (only for data conversion) (e.g. data line) |
| EXTENSION2 |  | AD_EXTENS2 |  | CHAR | 40 | 0 | Extension (only for data conversion) (e.g. telebox) |
| TIME_ZONE |  | AD_TZONE | TTZZ | CHAR | 6 | 0 | Address time zone |
| TAXJURCODE |  | AD_TXJCD |  | CHAR | 15 | 0 | Tax Jurisdiction |
| ADDRESS_ID |  | AD_ADDR_ID |  | CHAR | 10 | 0 | (Not supported) Physical address ID |
| LANGU_CREA |  | AD_LANGUCR |  | LANG | 1 | 0 | Address record creation original language |
| ADRC_UUID |  | AD_UUID |  | RAW | 16 | 0 | UUID Used in the Address |
| UUID_BELATED |  | AD_UUID_BELATED |  | CHAR | 1 | 0 | Indicator: UUID was generated later |
| ID_CATEGORY |  | AD_ID_CATEGORY |  | CHAR | 1 | 0 | Category of an Address ID |
| ADRC_ERR_STATUS |  | AD_ERR_STATUS |  | CHAR | 1 | 0 | Error Status of Address |
| PO_BOX_LOBBY |  | AD_PO_BOX_LBY |  | CHAR | 40 | 0 | PO Box Lobby |
| DELI_SERV_TYPE |  | AD_DELIVERY_SERVICE_TYPE | ADDRC_DELI_SERV | CHAR | 4 | 0 | Type of Delivery Service |
| DELI_SERV_NUMBER |  | AD_DELIVERY_SERVICE_NUMBER |  | CHAR | 10 | 0 | Number of Delivery Service |
| COUNTY_CODE |  | AD_CNTYNUM |  | CHAR | 8 | 0 | County code for county |
| COUNTY |  | AD_COUNTY |  | CHAR | 40 | 0 | County |
| TOWNSHIP_CODE |  | AD_TWSHPNUM |  | CHAR | 8 | 0 | Township code for Township |
| TOWNSHIP |  | AD_TOWNSHIP |  | CHAR | 40 | 0 | Township |
| MC_COUNTY |  | AD_MC_COUNTY |  | CHAR | 25 | 0 | County name in upper case for search help |
| MC_TOWNSHIP |  | AD_MC_TWSHP |  | CHAR | 25 | 0 | Township name in upper case for search help |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| ADDRORIGIN | ADRC | ADDRORIGIN | TSAD6 | ORIGIN |
| ADDRORIGIN | ADRC | CLIENT | TSAD6 | CLIENT |
| ADDR_GROUP | ADRC | ADDR_GROUP | TSAD7 | ADDR_GROUP |
| CITYH_CODE | ADRC | CLIENT | ADRCITY | CLIENT |
| CITYH_CODE | ADRC | COUNTRY | ADRCITY | COUNTRY |
| CITYH_CODE | ADRC | CITYH_CODE | ADRCITY | CITY_CODE |
| CITYP_CODE | ADRC | CLIENT | ADRCITYPRT | CLIENT |
| CITYP_CODE | ADRC | COUNTRY | ADRCITYPRT | COUNTRY |
| CITYP_CODE | ADRC | CITY_CODE | ADRCITYPRT | CITY_CODE |
| CITYP_CODE | ADRC | CITYP_CODE | ADRCITYPRT | CITYP_CODE |
| CITY_CODE | ADRC | COUNTRY | ADRCITY | COUNTRY |
| CITY_CODE | ADRC | CITY_CODE | ADRCITY | CITY_CODE |
| CITY_CODE | ADRC | CLIENT | ADRCITY | CLIENT |
| CITY_CODE2 | ADRC | CLIENT | ADRCITY | CLIENT |
| CITY_CODE2 | * |  | ADRCITY | COUNTRY |
| CITY_CODE2 | ADRC | CITY_CODE2 | ADRCITY | CITY_CODE |
| CLIENT | ADRC | CLIENT | T000 | MANDT |
| COUNTRY | ADRC | CLIENT | T005 | MANDT |
| COUNTRY | ADRC | COUNTRY | T005 | LAND1 |
| DEFLT_COMM | ADRC | DEFLT_COMM | TSAC | COMM_TYPE |
| DELI_SERV_TYPE | ADRC | CLIENT | ADDRC_DELI_SERV | CLIENT |
| DELI_SERV_TYPE | ADRC | DELI_SERV_TYPE | ADDRC_DELI_SERV | DELI_SERV_TYPE |
| DONT_USE_P | ADRC | CLIENT | TSAD12 | CLIENT |
| DONT_USE_P | ADRC | DONT_USE_P | TSAD12 | UNDELIVER |
| DONT_USE_S | ADRC | CLIENT | TSAD12 | CLIENT |
| DONT_USE_S | ADRC | DONT_USE_S | TSAD12 | UNDELIVER |
| LANGU | ADRC | LANGU | T002 | SPRAS |
| NATION | ADRC | NATION | TSADV | NATION |
| PO_BOX_CTY | ADRC | CLIENT | T005 | MANDT |
| PO_BOX_CTY | ADRC | PO_BOX_CTY | T005 | LAND1 |
| PO_BOX_REG | ADRC | CLIENT | T005S | MANDT |
| PO_BOX_REG | ADRC | PO_BOX_CTY | T005S | LAND1 |
| PO_BOX_REG | ADRC | PO_BOX_REG | T005S | BLAND |
| REGIOGROUP | ADRC | REGIOGROUP | ADRREGGRP | REGIOGROUP |
| REGIOGROUP | ADRC | CLIENT | ADRREGGRP | CLIENT |
| REGION | ADRC | CLIENT | T005S | MANDT |
| REGION | ADRC | COUNTRY | T005S | LAND1 |
| REGION | ADRC | REGION | T005S | BLAND |
| STREETABBR | ADRC | STREETABBR | ADRSTRTYPE | STRTYPEAB |
| STREETABBR | ADRC | CLIENT | ADRSTRTYPE | CLIENT |
| STREETABBR | ADRC | COUNTRY | ADRSTRTYPE | COUNTRY |
| STREETCODE | ADRC | CLIENT | ADRSTREET | CLIENT |
| STREETCODE | ADRC | COUNTRY | ADRSTREET | COUNTRY |
| STREETCODE | ADRC | STREETCODE | ADRSTREET | STRT_CODE |
| TIME_ZONE | ADRC | CLIENT | TTZZ | CLIENT |
| TIME_ZONE | ADRC | TIME_ZONE | TTZZ | TZONE |
| TITLE | ADRC | CLIENT | TSAD3 | CLIENT |
| TITLE | ADRC | TITLE | TSAD3 | TITLE |
| TRANSPZONE | ADRC | CLIENT | TZONE | MANDT |
| TRANSPZONE | ADRC | COUNTRY | TZONE | LAND1 |
| TRANSPZONE | ADRC | TRANSPZONE | TZONE | ZONE1 |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/adrc.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
