# SAP Business Process → Core Table Map

Canonical join chains for common SAP business processes. These are standard SAP
key-field conventions (same key field name/type shared across header/item/flow tables),
not ABAP Dictionary foreign keys — they generally do NOT appear in this repo's scraped
`## Foreign Key Relationships` sections, which only capture check-table validations.
Always confirm a listed field actually exists in both tables' `.md` files before
asserting the join (some fields below are commonly present but table-specific,
e.g. `WERKS` on plant-level tables only).

All tables named here are present in this repo's curated library (`tables/{MODULE}/`)
unless noted otherwise.

## Order-to-Cash (SD)

```
VBAK (sales order header) --VBELN--> VBAP (sales order item) --VBELN+POSNR--> VBEP (schedule line)
   |                                    |
   | VBELN                              | VBELN+POSNR
   v                                    v
VBPA (partners)                    VBKD (business data)

VBAK/VBAP --document flow--> VBFA (VBELV/POSNV = source doc, VBELN/POSNN = target doc)
   traces:  VBAK/VBAP -> LIKP/LIPS (delivery) -> VBRK/VBRP (billing) -> BKPF/BSEG (accounting)

LIKP (delivery header) --VBELN--> LIPS (delivery item) --VBELN+POSNR-->
VBRK (billing header) --VBELN--> VBRP (billing item)

Pricing: VBAP/VBRP --VBELN+POSNR/KNUMV--> KONV (pricing conditions, transaction) ;
         condition master data in KONP, agreements in KONA

Master data lookups:
  Customer:  KNA1 (general) --KUNNR--> KNB1 (company code) / KNVV (sales area) / KNVP (partner functions)
  Material:  MARA --MATNR--> MVKE (sales view) / MARC (plant view) / MBEW (valuation)
  Org structure: TVKO (sales org), TVTW (distribution channel), TVAK (order type) — config/text tables
  Status:    VBUK (header status), VBUP (item status), VBUV (incompletion log)
```
Key columns to pull for a typical O2C report: `VBELN, POSNR, AUART, VKORG, VTWEG, KUNNR,
MATNR, KWMENG, NETWR, WAERK, ERDAT`, joined to `KNA1.NAME1`, `MARA/MAKT.MAKTX`.

## Procure-to-Pay (MM/FI)

```
EBAN (purchase requisition) --BANFN--> (referenced by) EKPO.BANFN
EKKO (PO header) --EBELN--> EKPO (PO item) --EBELN+EBELP--> EKET (schedule lines)
EKPO --EBELN+EBELP--> EKBE (PO history: GR/IR postings, VGABE/BEWTP indicate movement type)
EKPO --EBELN+EBELP--> EKKN (account assignment, if not stock-relevant)

Goods receipt: EKBE / MSEG+MKPF (material document; MSEG.EBELN+EBELP links back to EKPO)
Invoice verification / AP: BKPF+BSEG (accounting doc) <-> BSIK/BSAK (vendor open/cleared items)
  linked via BSEG.LIFNR = LFA1.LIFNR, and BSEG.EBELN/EBELP for PO-based invoices

Master data lookups:
  Vendor:   LFA1 (general) --LIFNR--> LFB1 (company code) / LFM1 (purchasing org) / LFBK (bank)
  Material: MARA --MATNR--> MARC (plant/MRP view) / MBEW (valuation) / EINA+EINE (info records)
  Info record: EINA (general) --INFNR--> EINE (purch org) ; source list EORD
  Org structure: T024 (purchasing group), T161 (PO doc type) — config/text tables
```
Key columns for a P2P cycle-time report: `BANFN, EBELN, EBELP, BSART/BSTYP, LIFNR, MATNR,
MENGE, NETPR, EINDT (delivery date), WEBRE (GR-based IV flag)`, joined to `LFA1.NAME1`.

## Record-to-Report / Finance (FI/CO)

```
BKPF (accounting doc header) --MANDT+BUKRS+BELNR+GJAHR--> BSEG (line items)
BSEG.HKONT --SAKNR--> SKA1 (GL account, chart of accounts level) --SAKNR--> SKAT (text) / SKB1 (company code level)
BSEG (customer line) --KUNNR--> KNA1/KNB1 ; open/cleared subledger view: BSID/BSAD
BSEG (vendor line)   --LIFNR--> LFA1/LFB1 ; open/cleared subledger view: BSIK/BSAK
BSEG (GL line)       --open/cleared--> BSIS/BSAS

New GL (if active): FAGLFLEXA (actual line items) / FAGLFLEXT (totals) — same doc keys as BSEG,
  plus PRCTR (profit center) --> CEPC/CEPCT

Asset Accounting: ANLA (asset master) --ANLN1+ANLN2--> ANLB (depreciation terms) / ANLC (values) ;
  postings via ANEP/ANEK, class via ANKA/ANKT

Cost postings: BSEG/COBK --> COEP (CO line items) --KOSTL--> CSKS (cost center master) / CSKT (text)
  totals in COSP (external) / COSS (internal) ; cost element in CSKB/CSKU
```
Key columns for a GL/P&L extract: `BUKRS, BELNR, GJAHR, BUZEI, HKONT, DMBTR/WRBTR, WAERS,
BUDAT, KOSTL, PRCTR`, joined to `SKAT.TXT50`, `CSKT.KTEXT`.

## Production / Manufacturing (PP)

```
PLAF (planned order) --> converted to --> AFKO (production order header) --AUFNR--> AFPO (order item)
AFKO/AFPO --AUFNR--> AFVC (order operations) --AUFPL+APLZL--> AFVV (operation qty/dates)
AFVC --AUFPL+APLZL--> AFRU (confirmations)

BOM:    STKO (BOM header) --STLNR--> STPO (BOM item) ; material-to-BOM link via MAST (MATNR+WERKS -> STLNR)
Routing: PLKO (task list header) --PLNTY+PLNNR--> PLPO (operations) ; material allocation via MAPL

Component staging: AFPO/RESB (reservations, AUFNR links order to reservation) --MATNR--> MARA/MARC
Goods movement for the order: MSEG (BWART movement type) --AUFNR--> AFKO

Work center: CRHD (header) --ARBPL--> CRTX (text) ; used in AFVC and PLPO
```
Key columns for a production order tracker: `AUFNR, MATNR, WERKS, GAMNG (order qty),
GSTRP/GLTRP (dates), AUFPL, VORNR, LMNGA (confirmed qty)`.

## Plant Maintenance (PM)

```
IFLOT (functional location) --TPLNR--> IFLOTX (description) ; equipment installed there via EQUZ
EQUI (equipment master) --EQUNR--> EQUZ (time-based installation segment, links to TPLNR)
ILOA holds the location/account-assignment for both equipment and functional locations (OBJNR)

Notification: QMEL/VIQMEL (header) --QMNUM--> QMFE/VIQMFE (item/defect) ; references EQUNR/TPLNR
Order: AUFK (order master, same table used cross-module) --AUFNR--> AFKO/AFPO (order header/item)
  --AFVC--> operations ; notification-to-order link via QMEL.AUFNR
Partners: IHPA (technical object partners) --OBJNR-->
```
Key columns for a maintenance backlog report: `QMNUM, QMART, EQUNR, TPLNR, AUFNR, QMDAT,
MSAUS (breakdown indicator)`, joined to `EQUI`/`IFLOT` short text.

## Quality Management (QM)

```
QALS (inspection lot) --PRUEFLOS--> QAVE (usage decision / results)
QALS --PRUEFLOS--> QASE (sample) --> QAMR (characteristic results)
QALS.MATNR/WERKS ties back to MARA/MARC ; QALS.EBELN/EBELP ties back to a PO (goods receipt inspection)
Catalogs: QPCT (codes) --> QPGR (code groups) — config/text tables referenced by QAVE/QMFE
```
Key columns for an inspection lot report: `PRUEFLOS, MATNR, WERKS, HERKUNFT (lot origin),
VERWMERKM (usage decision code), MENGE`.

## Warehouse Management (WM)

```
LTAK (transfer order header) --TANUM--> LTAP (transfer order item)
LTAP --> moves stock between LAGP (storage bin) positions, tracked in LQUA (quants)
LQUA.MATNR/WERKS/LGNUM ties back to MARA/MARC ; LGNUM (warehouse number) config in T300
Bin structure: T331 (storage types) / T333 (storage sections) under a warehouse (T300)
```
Key columns for a bin-level stock report: `LGNUM, LGTYP, LGPLA, MATNR, WERKS, VERME (quantity)`.

## HR Master Data (HR/HCM)

```
Infotypes are all keyed by PERNR + SUBTY + BEGDA/ENDDA (validity period), not classic FKs:
PA0000 (actions) / PA0001 (org assignment: BUKRS, WERKS, PERSA, KOSTL) / PA0002 (personal data)
PA0006 (addresses) / PA0008 (basic pay) / PA0009 (bank details) / PA0014 (recurring pay/deductions)
PA0001.KOSTL --> CSKS (cost center) ; PA0001.PERSA --> T500P (personnel area) ; PA0001.PLANS/ORGEH -> org structure (not in this library)
```
Key columns for a headcount/payroll extract: `PERNR, BEGDA, ENDDA, BUKRS, PERSA, KOSTL`
from PA0001, joined to PA0002/PA0008 on `PERNR` + overlapping validity period.

## Cross-cutting master/config tables

Referenced from almost every process above — always safe to join in for descriptions:
`T001` (company code), `T001W` (plant), `T005`/`T005T` (country), `T006`/`T006A` (unit of
measure), `TCURC`/`TCURR` (currency/exchange rate), `T023`/`T023T` (material group),
`T134`/`T134T` (material type), `ADRC` (addresses, referenced by ADRNR on many master
tables).
