---
table_name: USR02
module: BASIS
short_description: "Logon Data (Kernel-Side Use)"
source_url: https://leanx.eu/en/sap/table/usr02.html
scraped_date: 2026-07-27
field_count: 44
key_field_count: 2
fk_relationship_count: 6
---

# USR02 — Logon Data (Kernel-Side Use)

## Overview
USR02 (Logon Data (Kernel-Side Use)) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link USR02 to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDT | Y | MANDT |  | CLNT | 3 | 0 | Client |
| BNAME | Y | XUBNAME |  | CHAR | 12 | 0 | User Name in User Master Record |
| BCODE |  | XUCODE |  | RAW | 8 | 0 | Password Hash Key |
| GLTGV |  | XUGLTGV |  | DATS | 8 | 0 | User valid from |
| GLTGB |  | XUGLTGB |  | DATS | 8 | 0 | User valid to |
| USTYP |  | XUUSTYP |  | CHAR | 1 | 0 | User Type |
| CLASS |  | XUCLASS | USGRP | CHAR | 12 | 0 | User group in user master maintenance |
| LOCNT |  | XULOCNT |  | INT1 | 3 | 0 | Number of failed logon attempts |
| UFLAG |  | XUUFLAG |  | INT1 | 3 | 0 | User Lock Status |
| ACCNT |  | XUACCNT |  | CHAR | 12 | 0 | Account ID |
| ANAME |  | XUANAME |  | CHAR | 12 | 0 | Creator of the User Master Record |
| ERDAT |  | XUERDAT |  | DATS | 8 | 0 | Creation Date of the User Master Record |
| TRDAT |  | XULDATE |  | DATS | 8 | 0 | Last Logon Date |
| LTIME |  | XULTIME |  | TIMS | 6 | 0 | Last Logon Time |
| OCOD1 |  | XUCODE |  | RAW | 8 | 0 | Password Hash Key |
| BCDA1 |  | XUBCDAT |  | DATS | 8 | 0 | Date of Last Password Change |
| CODV1 |  | XUCODEVERS |  | CHAR | 1 | 0 | Code Version of Password Hash Algorithm (Old Systems) |
| OCOD2 |  | XUCODE |  | RAW | 8 | 0 | Password Hash Key |
| BCDA2 |  | XUBCDAT |  | DATS | 8 | 0 | Date of Last Password Change |
| CODV2 |  | XUCODEVERS |  | CHAR | 1 | 0 | Code Version of Password Hash Algorithm (Old Systems) |
| OCOD3 |  | XUCODE |  | RAW | 8 | 0 | Password Hash Key |
| BCDA3 |  | XUBCDAT |  | DATS | 8 | 0 | Date of Last Password Change |
| CODV3 |  | XUCODEVERS |  | CHAR | 1 | 0 | Code Version of Password Hash Algorithm (Old Systems) |
| OCOD4 |  | XUCODE |  | RAW | 8 | 0 | Password Hash Key |
| BCDA4 |  | XUBCDAT |  | DATS | 8 | 0 | Date of Last Password Change |
| CODV4 |  | XUCODEVERS |  | CHAR | 1 | 0 | Code Version of Password Hash Algorithm (Old Systems) |
| OCOD5 |  | XUCODE |  | RAW | 8 | 0 | Password Hash Key |
| BCDA5 |  | XUBCDAT |  | DATS | 8 | 0 | Date of Last Password Change |
| CODV5 |  | XUCODEVERS |  | CHAR | 1 | 0 | Code Version of Password Hash Algorithm (Old Systems) |
| VERSN |  | XUVERSION |  | CHAR | 3 | 0 | User master record version |
| CODVN |  | XUCODEVER2 |  | CHAR | 1 | 0 | Code Version of Password Hash Algorithm (New Systems) |
| TZONE |  | TZNZONE | TTZZ | CHAR | 6 | 0 | Time Zone |
| ZBVMASTER |  | XUZBVFLAG |  | CHAR | 1 | 0 | CUA User Template: Logon Not Possible Here |
| PASSCODE |  | PWD_SHA1 |  | RAW | 20 | 0 | Password Hash Value (SHA1, 160 Bit) |
| PWDCHGDATE |  | XUBCDAT |  | DATS | 8 | 0 | Date of Last Password Change |
| PWDSTATE |  | PWDCHGSTATE |  | INT1 | 3 | 0 | Password Change: Required / Allowed / Not Possible |
| RESERVED |  | XUCUACNTL |  | INT1 | 3 | 0 | CUA Control Information |
| PWDHISTORY |  | XUPWDHIST |  | INT1 | 3 | 0 | Indicator: Password History Stored in Table USRPWDHISTORY |
| PWDLGNDATE |  | XULPDAT |  | DATS | 8 | 0 | Date of Last Password Logon |
| PWDSETDATE |  | XUSPDAT |  | DATS | 8 | 0 | Date: Password Reset by Administrator |
| PWDINITIAL |  | XUPWDINIT |  | INT1 | 3 | 0 | Indicator: Password Is Initial (= Set by Administrator) |
| PWDLOCKDATE |  | XUPLDAT |  | DATS | 8 | 0 | Date: Setting of Password Lock |
| PWDSALTEDHASH |  | PWD_HASH_STRING |  | CHAR | 255 | 0 | Password Hash Value (Various Algorithms and Codings) |
| SECURITY_POLICY |  | SECURITY_POLICY_NAME | SEC_POLICY_CUST | CHAR | 40 | 0 | Security Policy Name |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| CLASS | USR02 | MANDT | USGRP | MANDT |
| CLASS | USR02 | CLASS | USGRP | USERGROUP |
| SECURITY_POLICY | USR02 | MANDT | SEC_POLICY_CUST | CLIENT |
| SECURITY_POLICY | USR02 | SECURITY_POLICY | SEC_POLICY_CUST | NAME |
| TZONE | USR02 | MANDT | TTZZ | CLIENT |
| TZONE | USR02 | TZONE | TTZZ | TZONE |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/usr02.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
