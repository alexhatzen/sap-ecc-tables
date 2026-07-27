---
table_name: ADRP
module: BASIS
short_description: "Persons (Business Address Services)"
source_url: https://leanx.eu/en/sap/table/adrp.html
scraped_date: 2026-07-27
field_count: 43
key_field_count: 4
fk_relationship_count: 23
---

# ADRP — Persons (Business Address Services)

## Overview
ADRP (Persons (Business Address Services)) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link ADRP to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| CLIENT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| PERSNUMBER | Y | AD_PERSNUM |  | CHAR | 10 | 0 | Person number |
| DATE_FROM | Y | AD_DATE_FR |  | DATS | 8 | 0 | Valid-from date - in current Release only 00010101 possible |
| NATION | Y | AD_NATION | TSADV | CHAR | 1 | 0 | Version ID for International Addresses |
| DATE_TO |  | AD_DATE_TO |  | DATS | 8 | 0 | Valid-to date in current Release only 99991231 possible |
| TITLE |  | AD_TITLE | TSAD3 | CHAR | 4 | 0 | Form-of-Address Key |
| NAME_FIRST |  | AD_NAMEFIR |  | CHAR | 40 | 0 | First name |
| NAME_LAST |  | AD_NAMELAS |  | CHAR | 40 | 0 | Last name |
| NAME2 |  | AD_NAME2_P |  | CHAR | 40 | 0 | Name of person at birth |
| NAMEMIDDLE |  | AD_NAMEMID |  | CHAR | 40 | 0 | Middle name or second forename of a person |
| NAME_LAST2 |  | AD_NAMLAS2 |  | CHAR | 40 | 0 | Second surname of a person |
| NAME_TEXT |  | AD_NAMTEXT |  | CHAR | 80 | 0 | Full Name of Person |
| CONVERTED |  | AD_NAMCONV |  | CHAR | 1 | 0 | Status of Field 'Full Name' NAME_TEXT |
| TITLE_ACA1 |  | AD_TITLE1 | TSAD2 | CHAR | 4 | 0 | Academic Title: Key |
| TITLE_ACA2 |  | AD_TITLE2 | TSAD2 | CHAR | 4 | 0 | Second academic title (key) |
| PREFIX1 |  | AD_PREFIX | TSAD4 | CHAR | 4 | 0 | Name Prefix (Key) |
| PREFIX2 |  | AD_PREFIX2 | TSAD4 | CHAR | 4 | 0 | 2nd name prefix (key) |
| TITLE_SPPL |  | AD_TITLES | TSAD5 | CHAR | 4 | 0 | Name supplement, e.g. noble title (key) |
| NICKNAME |  | AD_NICKNAM |  | CHAR | 40 | 0 | Nickname or name used |
| INITIALS |  | AD_INITS |  | CHAR | 10 | 0 | "Middle Initial" or personal initials |
| NAMEFORMAT |  | AD_FORMAT | T005N | CHAR | 2 | 0 | Name format |
| NAMCOUNTRY |  | AD_NAMCTRY | T005 | CHAR | 3 | 0 | Country for name format rule |
| PROFESSION |  | AD_PROFESS |  | CHAR | 40 | 0 | Profession |
| SEX |  | AD_SEX |  | CHAR | 1 | 0 | Gender key |
| LANGU |  | SPRAS | T002 | LANG | 1 | 0 | Language Key |
| PERS_GROUP |  | AD_GROUP_P | TSAD8 | CHAR | 4 | 0 | Person Group (Key) (Business Address Services) |
| FLAGGROUPS |  | AD_FLGGP_P |  | CHAR | 1 | 0 | Flag: There are other person group assignments |
| SORT1 |  | AD_SORT1 |  | CHAR | 20 | 0 | Search Term 1 |
| SORT2 |  | AD_SORT2 |  | CHAR | 20 | 0 | Search Term 2 |
| SORT_PHN |  | AD_SRTPHN |  | CHAR | 20 | 0 | (Not Supported) Phonetic Search Sort Field |
| ADDR_COMP |  | AD_ADDRCOM |  | CHAR | 10 | 0 | (not used) |
| ADDR_PERS |  | AD_ADDRPER |  | CHAR | 10 | 0 | (not used) |
| FLPERSTEL |  | AD_FLPTEL |  | CHAR | 1 | 0 | Flag: person has personal telephone numbers |
| FLPERSCOMM |  | AD_FLPCOMM |  | CHAR | 1 | 0 | Flag: Person has personal comm. numbers (apart from Tel.) |
| PERSORIGIN |  | AD_ORIGINP | TSAD6 | CHAR | 4 | 0 | Personal data source (key) |
| MC_NAMEFIR |  | AD_MC_NMFI |  | CHAR | 25 | 0 | First name in upper case for search help |
| MC_NAMELAS |  | AD_MC_NMLA |  | CHAR | 25 | 0 | Last name in upper-case for search help |
| MC_NAME2 |  | AD_MC_NAM2 |  | CHAR | 25 | 0 | NAME2 field in upper case for matchcode |
| LANGU_CREA |  | AD_LANGUCR |  | LANG | 1 | 0 | Address record creation original language |
| ADRP_UUID |  | AD_UUID |  | RAW | 16 | 0 | UUID Used in the Address |
| UUID_BELATED |  | AD_UUID_BELATED |  | CHAR | 1 | 0 | Indicator: UUID was generated later |
| ID_CATEGORY |  | AD_ID_CATEGORY |  | CHAR | 1 | 0 | Category of an Address ID |
| ADRP_ERR_STATUS |  | AD_ERR_STATUS |  | CHAR | 1 | 0 | Error Status of Address |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| CLIENT | ADRP | CLIENT | T000 | MANDT |
| LANGU | ADRP | LANGU | T002 | SPRAS |
| NAMCOUNTRY | ADRP | CLIENT | T005 | MANDT |
| NAMCOUNTRY | ADRP | NAMCOUNTRY | T005 | LAND1 |
| NAMEFORMAT | ADRP | NAMEFORMAT | T005N | NAMEFORMAT |
| NAMEFORMAT | ADRP | CLIENT | T005N | MANDT |
| NAMEFORMAT | ADRP | NAMCOUNTRY | T005N | LAND1 |
| NATION | ADRP | NATION | TSADV | NATION |
| PERSORIGIN | ADRP | CLIENT | TSAD6 | CLIENT |
| PERSORIGIN | ADRP | PERSORIGIN | TSAD6 | ORIGIN |
| PERS_GROUP | ADRP | PERS_GROUP | TSAD8 | PERS_GROUP |
| PREFIX1 | ADRP | CLIENT | TSAD4 | CLIENT |
| PREFIX1 | ADRP | PREFIX1 | TSAD4 | PREFIX_KEY |
| PREFIX2 | ADRP | PREFIX2 | TSAD4 | PREFIX_KEY |
| PREFIX2 | ADRP | CLIENT | TSAD4 | CLIENT |
| TITLE | ADRP | CLIENT | TSAD3 | CLIENT |
| TITLE | ADRP | TITLE | TSAD3 | TITLE |
| TITLE_ACA1 | ADRP | CLIENT | TSAD2 | CLIENT |
| TITLE_ACA1 | ADRP | TITLE_ACA1 | TSAD2 | TITLE_KEY |
| TITLE_ACA2 | ADRP | CLIENT | TSAD2 | CLIENT |
| TITLE_ACA2 | ADRP | TITLE_ACA2 | TSAD2 | TITLE_KEY |
| TITLE_SPPL | ADRP | CLIENT | TSAD5 | CLIENT |
| TITLE_SPPL | ADRP | TITLE_SPPL | TSAD5 | TITLE_KEY |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/adrp.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
