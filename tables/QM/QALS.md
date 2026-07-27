---
table_name: QALS
module: QM
short_description: "Inspection lot record"
source_url: https://leanx.eu/en/sap/table/qals.html
scraped_date: 2026-07-27
field_count: 238
key_field_count: 2
fk_relationship_count: 187
---

# QALS — Inspection lot record

## Overview
QALS (Inspection lot record) is a standard table in SAP R\3 ERP systems. Below you can find the technical details of the fields that make up this table. Key fields are marked in blue.

Additionally we provide an overview of foreign key relationships, if any, that link QALS to other SAP tables.

## Fields

| Field | Key | Data Element | Check Table | Data Type | Length | Decimals | Description |
|---|---|---|---|---|---|---|---|
| MANDANT | Y | MANDT | T000 | CLNT | 3 | 0 | Client |
| PRUEFLOS | Y | QPLOS |  | NUMC | 12 | 0 | Inspection Lot Number |
| WERK |  | WERKS_D | T001W | CHAR | 4 | 0 | Plant |
| ART |  | QPART | TQ30 | CHAR | 8 | 0 | Inspection Type |
| HERKUNFT |  | QHERK | TQ31 | CHAR | 2 | 0 | Inspection Lot Origin |
| OBJNR |  | J_OBJNR | ONR00 | CHAR | 22 | 0 | Object number |
| OBTYP |  | J_OBTYP | TJ03 | CHAR | 3 | 0 | Object Category |
| STSMA |  | J_STSMA | TJ20 | CHAR | 8 | 0 | Status Profile |
| QMATAUTH |  | QMATAUTH | TQ01B | CHAR | 6 | 0 | Material Authorization Group for Activities in QM |
| STAT11 |  | KZWES |  | CHAR | 1 | 0 | GR blocked stock |
| INSMK |  | QVINSMK |  | CHAR | 1 | 0 | Quantity Is or Was in Inspection Stock |
| STAT01 |  | QSTAT01 |  | CHAR | 1 | 0 | Inspection Lot is Created Automatically |
| STAT02 |  | QKZQALT |  | CHAR | 1 | 0 | Partial Lots Exist |
| STAT04 |  | QUSER_EXIT |  | CHAR | 1 | 0 | Data Record Was Changed Using Customer Exit |
| STAT06 |  | QKZPRFKOST |  | CHAR | 1 | 0 | Record Appraisal Costs in Individual QM Order |
| STAT07 |  | QKZFERTPRF |  | CHAR | 1 | 0 | Inspection with Inspection Points |
| STAT08 |  | QAUTO_VE |  | CHAR | 1 | 0 | Automatic Usage Decision Planned |
| STAT09 |  | QABNAHMPRF |  | CHAR | 1 | 0 | Source Inspection |
| STAT10 |  | QCONF |  | CHAR | 1 | 0 | Inspection Specifications from Configuration |
| STAT14 |  | QSTAT14 |  | CHAR | 1 | 0 | Completion of Short-Term Inspection |
| STAT16 |  | QCHARG |  | CHAR | 1 | 0 | Inspection Specifications from Batch Determination |
| STAT18 |  | Q1WELOS |  | CHAR | 1 | 0 | Control of Inspection Lot Creation (Lot Summary) |
| STAT19 |  | QSTAT19 |  | CHAR | 1 | 0 | Documentation Required for Inspection Lot |
| STAT20 |  | QSTAT20 |  | CHAR | 1 | 0 | Inspection Plan Required |
| STAT21 |  | QSTAT21 |  | CHAR | 1 | 0 | Enter Sample Manually |
| STAT22 |  | QSPEZUEBER |  | CHAR | 1 | 0 | Inspect with Material Specification |
| STAT23 |  | QKZGENLOS |  | CHAR | 1 | 0 | Inspection Lot Approval |
| STAT24 |  | SIG_IL_RES |  | CHAR | 1 | 0 | Digital Signature for Insp. Lot in Results Recording |
| STAT25 |  | SIG_IL_USA |  | CHAR | 1 | 0 | Digital Signature for Insp. Lot when Usage Decision Made |
| STAT29 |  | SIG_IL_SDR |  | CHAR | 1 | 0 | Digital Signature for Confirmation of Phys.-Sample Drawing |
| STAT26 |  | XGCHP |  | CHAR | 1 | 0 | Indicator: Approved batch record required |
| STAT27 |  | QSTAT27 |  | CHAR | 1 | 0 | Inspection Lot is an R/2 Inspection Lot |
| STAT28 |  | QSTAT28 |  | CHAR | 1 | 0 | Select Characteristics Manually |
| STAT31 |  | QSTAT31 |  | CHAR | 1 | 0 | Trigger Sample Calculation Manually |
| STAT34 |  | QSTAT34 |  | CHAR | 1 | 0 | Stock Postings Completed |
| STAT35 |  | QSTAT35 |  | CHAR | 1 | 0 | Usage Decision Has Been Made |
| STAT45 |  | QSTAT45 |  | CHAR | 1 | 0 | Material as Dynamic Modification Criterion |
| STAT46 |  | QSTAT46 |  | CHAR | 1 | 0 | Vendor as Dynamic Modification Criterion |
| STAT47 |  | QSTAT47 |  | CHAR | 1 | 0 | Manufacturer as Dynamic Modification Criterion |
| STAT48 |  | QSTAT48 |  | CHAR | 1 | 0 | Customer as Dynamic Modification Criterion |
| STAT49 |  | QSTAT49 |  | CHAR | 1 | 0 | Machine as Dynamic Modification Criterion |
| STAT50 |  | QSTAT50 |  | CHAR | 1 | 0 | Project as Dynamic Modification Criterion |
| KZSKIPLOT |  | QKZSKIPLOT |  | CHAR | 1 | 0 | Lot Skipped |
| DYN |  | QDYN |  | CHAR | 1 | 0 | Skips Allowed |
| HPZ |  | QHPZ |  | CHAR | 1 | 0 | 100% Inspection |
| EIN |  | QEINZ |  | CHAR | 1 | 0 | Serial Number Management Possible |
| ANZSN |  | ANZSN |  | INT4 | 10 | 0 | Number of serial numbers |
| KZDYNERF |  | QKZDYNERF |  | CHAR | 1 | 0 | Dynamic Modification Is Carried Out |
| DYNHEAD |  | QDYNHEAD | TQ39A | CHAR | 1 | 0 | Level at Which Dynamic Modification Parameters Are Defined |
| STPRVER |  | QSTPRVER | QDSV | CHAR | 8 | 0 | Sampling Procedure |
| EXTNUM |  | QEXTNUM | TQ12 | CHAR | 1 | 0 | External Numbering of Units to be Inspected |
| STAFO |  | STAFO | TMCB | CHAR | 6 | 0 | Update group for statistics update |
| STAT30 |  | QUNITORIGIN |  | CHAR | 1 | 0 | Origin of Inspection Lot Unit of Measure for LIS Interface |
| QINFSTATUS |  | QINFSTATUS |  | CHAR | 8 | 0 | QINF Status |
| ENSTEHDAT |  | QENTST |  | DATS | 8 | 0 | Date of Lot Creation |
| ENTSTEZEIT |  | QENTSTZEIT |  | TIMS | 6 | 0 | Time of Lot Creation |
| ERSTELLER |  | QERSTELLER |  | CHAR | 12 | 0 | Name of User Who Created the Data Record |
| ERSTELDAT |  | QDATUMERST |  | DATS | 8 | 0 | Date on Which the Data Record Was Created |
| ERSTELZEIT |  | QERSTEZEIT |  | TIMS | 6 | 0 | Time of Lot Creation |
| AENDERER |  | QAENDERER |  | CHAR | 12 | 0 | Name of User who Most Recently Changed the Data Record |
| AENDERDAT |  | QDATUMAEND |  | DATS | 8 | 0 | Date on Which Data Record Was Changed |
| AENDERZEIT |  | QAENDEZEIT |  | TIMS | 6 | 0 | Time of Lot Change |
| PASTRTERM |  | QPRSTART |  | DATS | 8 | 0 | Inspection Start Date |
| PASTRZEIT |  | QSTARTZEIT |  | TIMS | 6 | 0 | Inspection Start Time |
| PAENDTERM |  | QPRENDE |  | DATS | 8 | 0 | End Date of the Inspection |
| PAENDZEIT |  | QENDEZEIT |  | TIMS | 6 | 0 | Inspection End Time |
| PLNTY |  | PLNTY | TCA01 | CHAR | 1 | 0 | Task List Type |
| PLNNR |  | PLNNR |  | CHAR | 8 | 0 | Key for Task List Group |
| PPLVERW |  | PLN_VERWE | T411 | CHAR | 3 | 0 | Task list usage |
| PLNAL |  | PLNAL |  | CHAR | 2 | 0 | Group Counter |
| ZAEHL |  | CIM_COUNT |  | NUMC | 8 | 0 | Internal counter |
| ZKRIZ |  | DZKRIZ |  | NUMC | 7 | 0 | Counter for additional criteria |
| STAT15 |  | QFHM_MODE |  | CHAR | 1 | 0 | Production Resource/Tool Saved for Insp. Lot |
| SLWBEZ |  | QSLWBEZ | TQ79 | CHAR | 3 | 0 | Identification for the Inspection Point Field Combination |
| STAT13 |  | QPPKTTYP |  | CHAR | 1 | 0 | Inspection Point Type |
| PPKZTLZU |  | QPPKZTLZU |  | CHAR | 1 | 0 | Partial Lot Assignment in an Inspection During Production |
| ZAEHL1 |  | CIM_COUNT |  | NUMC | 8 | 0 | Internal counter |
| PRBNAVERF |  | QPRZIEHVER | QPRVK | CHAR | 8 | 0 | Sample-Drawing Procedure |
| PRBNAVV |  | QVERSNPRZV |  | CHAR | 6 | 0 | Version No. of the Sample-Drawing Procedure |
| STAT12 |  | QKZQUIT |  | CHAR | 1 | 0 | Confirmation Required for Physical-Sample Drawing |
| SELMATNR |  | MATNR | MARA | CHAR | 18 | 0 | Material Number |
| SELREVLV |  | REVLV |  | CHAR | 2 | 0 | Revision Level |
| SELWERK |  | WERKS_D | T001W | CHAR | 4 | 0 | Plant |
| SELLIFNR |  | ELIFN | LFA1 | CHAR | 10 | 0 | Vendor Account Number |
| STAT17 |  | QHERST |  | CHAR | 1 | 0 | Manufacturer Part No. Processing Active |
| SELHERST |  | QLIFNR | LFA1 | CHAR | 10 | 0 | Number of Manufacturer |
| SELKUNNR |  | EKUNN | KNA1 | CHAR | 10 | 0 | Account Number of Customer |
| SELPPLVERW |  | PLN_VERWE | T411 | CHAR | 3 | 0 | Task list usage |
| GUELTIGAB |  | QSTICHTAG |  | DATS | 8 | 0 | Key Date for Selecting Records or Changing Task Lists |
| AUFNR |  | AUFNR | AUFK | CHAR | 12 | 0 | Order Number |
| AUFPL |  | CO_AUFPL |  | NUMC | 10 | 0 | Routing number of operations in the order |
| CUOBJ |  | CUOBJ |  | NUMC | 18 | 0 | Configuration (internal object number) |
| CUOBJ_CH |  | CUOBJ_CH |  | NUMC | 18 | 0 | Internal object number of the batch classification |
| VERID |  | VERID | MKAL | CHAR | 4 | 0 | Production Version |
| SA_AUFNR |  | SA_AUFNR | SAFK | CHAR | 12 | 0 | Run schedule header number |
| KUNNR |  | QKUNWE | KNA1 | CHAR | 10 | 0 | Customer (Ship-To Party) |
| LIFNR |  | ELIFN | LFA1 | CHAR | 10 | 0 | Vendor Account Number |
| HERSTELLER |  | QLIFNR | LFA1 | CHAR | 10 | 0 | Number of Manufacturer |
| EMATNR |  | EMATN | MARA | CHAR | 18 | 0 | Material Number Corresponding to Manufacturer Part Number |
| MATNR |  | MATNR | MARA | CHAR | 18 | 0 | Material Number |
| REVLV |  | REVLV |  | CHAR | 2 | 0 | Revision Level |
| XCHPF |  | XCHPF |  | CHAR | 1 | 0 | Batch management requirement indicator |
| CHARG |  | CHARG_D | MCH1 | CHAR | 10 | 0 | Batch Number |
| LAGORTCHRG |  | LGORT_D | MCHB | CHAR | 4 | 0 | Storage Location |
| ZEUGNISBIS |  | QZEUGBIS |  | DATS | 8 | 0 | Valid-To Date for The Batch Certificate |
| VFDAT |  | VFDAT |  | DATS | 8 | 0 | Shelf Life Expiration or Best-Before Date |
| LICHN |  | LICHN |  | CHAR | 15 | 0 | Vendor Batch Number |
| SOBKZ |  | SOBKZ | T148 | CHAR | 1 | 0 | Special Stock Indicator |
| PS_PSP_PNR |  | MAT_PSPNR | PRPS | NUMC | 8 | 0 | Valuated Sales Order Stock WBS Element |
| KDAUF |  | MAT_KDAUF | VBUK | CHAR | 10 | 0 | Sales Order Number of Valuated Sales Order Stock |
| KDPOS |  | MAT_KDPOS |  | NUMC | 6 | 0 | Sales Order Item of Valuated Sales Order Stock |
| EKORG |  | EKORG | T024E | CHAR | 4 | 0 | Purchasing Organization |
| EBELN |  | EBELN | EKKO | CHAR | 10 | 0 | Purchasing Document Number |
| EBELP |  | EBELP | EKPO | NUMC | 5 | 0 | Item Number of Purchasing Document |
| ETENR |  | EETEN | EKET | NUMC | 4 | 0 | Delivery Schedule Line Counter |
| BLART |  | BLART | T003 | CHAR | 2 | 0 | Document Type |
| MJAHR |  | MJAHR |  | NUMC | 4 | 0 | Material Document Year |
| MBLNR |  | MBLNR |  | CHAR | 10 | 0 | Number of Material Document |
| ZEILE |  | MBLPO |  | NUMC | 4 | 0 | Item in Material Document |
| BUDAT |  | BUDAT |  | DATS | 8 | 0 | Posting Date in the Document |
| BWART |  | BWART | T156 | CHAR | 3 | 0 | Movement Type (Inventory Management) |
| WERKVORG |  | QWERKVORG | T001W | CHAR | 4 | 0 | Plant Where Stock for Inspection Lot Is Held |
| LAGORTVORG |  | QLGORTVORG | T001L | CHAR | 4 | 0 | Storage Location for Inspection Lot Stock |
| LGNUM |  | LGNUM | T300 | CHAR | 3 | 0 | Warehouse Number / Warehouse Complex |
| LGTYP |  | LGTYP | T301 | CHAR | 3 | 0 | Storage Type |
| LGPLA |  | LGPLA | LAGP | CHAR | 10 | 0 | Storage Bin |
| LS_KDAUF |  | KDAUF | VBUK | CHAR | 10 | 0 | Sales Order Number |
| LS_KDPOS |  | KDPOS |  | NUMC | 6 | 0 | Item Number in Sales Order |
| LS_VBELN |  | VBELN_VL | VBUK | CHAR | 10 | 0 | Delivery |
| LS_POSNR |  | POSNR_VL | VBUP | NUMC | 6 | 0 | Delivery Item |
| LS_ABRVW |  | QABRVW | TVLV | CHAR | 3 | 0 | Delivery Category |
| LS_ROUTE |  | ROUTE | TVRO | CHAR | 6 | 0 | Route |
| LS_LLAND |  | LLAND | T005 | CHAR | 3 | 0 | Country of Destination |
| LS_KUNAG |  | KUNAG | KNA1 | CHAR | 10 | 0 | Sold-to party |
| LS_VKORG |  | VKORG | TVKO | CHAR | 4 | 0 | Sales Organization |
| LS_KDMAT |  | KDMAT |  | CHAR | 35 | 0 | Material belonging to the customer |
| SPRACHE |  | SPRAS | T002 | LANG | 1 | 0 | Language Key |
| KTEXTLOS |  | QKURZTEXT |  | CHAR | 40 | 0 | Short Text |
| LTEXTKZ |  | QLTEXTLOS |  | CHAR | 1 | 0 | Long Text Exists For Inspection Lot |
| KTEXTMAT |  | QKTEXTOBJ |  | CHAR | 40 | 0 | Short Text for Inspection Object |
| ZUSMKZAEHL |  | QZUSMKZHL |  | INT2 | 5 | 0 | Number of Characteristics Recorded Additionally |
| OFFENNLZMK |  | QOFFENLZMK |  | INT2 | 5 | 0 | Number of Outstanding Short-Term Chars Which Require Conf. |
| OFFEN_LZMK |  | QOFFELZMK |  | INT2 | 5 | 0 | Number of Outstanding Long-Term Chars Which Require Conf. |
| LOSMENGE |  | QLOSMENGE |  | QUAN | 13 | 3 | Inspection Lot Quantity |
| MENGENEINH |  | QLOSMENGEH | T006 | UNIT | 3 | 0 | Base Unit of Measure for The Inspection Lot Quantity |
| ANZGEB |  | QANZGEB |  | QUAN | 6 | 3 | QM - No. of Containers |
| GEBEH |  | QGEBEH | T006 | UNIT | 3 | 0 | Lot Container |
| LVS_STIKZ |  | LVS_STIKZ |  | CHAR | 1 | 0 | Indicator: what has happened to insp.sample (QM) in WM |
| LVS_STIMG |  | LVS_STIMG |  | QUAN | 13 | 3 | Sample in base unit of measure provided by WM |
| GESSTICHPR |  | QGESTICH |  | QUAN | 13 | 3 | Sample Size |
| EINHPROBE |  | QPROBEMGEH | T006 | UNIT | 3 | 0 | Base Unit of Measure for the Sample Unit |
| DYNREGEL |  | QDYNREGEL | QDDR | CHAR | 3 | 0 | Dynamic Modification Rule |
| STAT44 |  | QDYNTIME |  | CHAR | 1 | 0 | Time of Dynamic Modification in Inspection Lot |
| PRSTUFE |  | QPRSTUFE | QDPS | NUMC | 4 | 0 | Inspection Stage |
| PRSCHAERFE |  | QPRSCHAERF | QDEP | NUMC | 3 | 0 | Inspection Severity |
| LMENGE01 |  | QLMENGE01F |  | QUAN | 13 | 3 | Quantity Posted to Unrestricted-Use Stock |
| LMENGE02 |  | QLMENGE02F |  | QUAN | 13 | 3 | Quantity Posted to Scrap |
| LMENGE03 |  | QLMENGE03F |  | QUAN | 13 | 3 | Quantity Posted to Sample |
| LMENGE04 |  | QLMENGE04F |  | QUAN | 13 | 3 | Quantity Posted to Blocked Stock |
| LMENGE05 |  | QLMENGE05F |  | QUAN | 13 | 3 | Quantity Posted to Reserves |
| LMENGE06 |  | QLMENGE06F |  | QUAN | 13 | 3 | Quantity Posted to Another Material |
| MATNRNEU |  | QMATNRNEU | MARA | CHAR | 18 | 0 | Material Number to Which the Quantity is Posted |
| CHARGNEU |  | QCHARGNEU | MCH1 | CHAR | 10 | 0 | Batch to Which Goods Are Transferred |
| LMENGE07 |  | QLMENGE07F |  | QUAN | 13 | 3 | Quantity Returned to Vendor |
| LMENGE08 |  | QLMENGE08F |  | QUAN | 13 | 3 | Other Quantity Posted from Inspection Lot Stock |
| LMENGE09 |  | QLMENGE09F |  | QUAN | 13 | 3 | Other Quantity (2) Posted from Inspection Lot Stock |
| LMENGEZUB |  | QLMENGEZUB |  | QUAN | 13 | 3 | Quantity That Must Be Posted |
| LMENGELZ |  | QLMENGELZ |  | QUAN | 13 | 3 | Sample Quantity for Long-Term Characteristics |
| LMENGEPR |  | QLMENGEPR |  | QUAN | 13 | 3 | Quantity Actually Inspected |
| LMENGEZER |  | QLMENGEZER |  | QUAN | 13 | 3 | Quantity Destroyed During Inspection |
| LMENGEIST |  | QLMENGEIST |  | QUAN | 13 | 3 | Actual Lot Quantity |
| LMENGESCH |  | QLMENGESCH |  | QUAN | 13 | 3 | Defective Quantity in Inspected Quantity |
| LTEXTKZBB |  | QLTEXTKZBB |  | CHAR | 1 | 0 | Logs Exist for Usage Decision |
| ANTEIL |  | QAUSANTEIL |  | FLTP | 16 | 16 | Share of Scrap in Inspection Lot |
| QKZVERF |  | QKZVERF | TQ06 | CHAR | 2 | 0 | Procedure for Calculating Quality Score |
| STAT03 |  | QMODUS_UD |  | CHAR | 1 | 0 | Usage Decision Mmode (UD Origin) |
| QPMATLOS |  | QPMATLOS |  | FLTP | 16 | 16 | Allowed Share of Scrap |
| AUFNR_CO |  | QAUFNR_CO | AUFK | CHAR | 12 | 0 | Order Number for Recording Appraisal Costs |
| KZVBR |  | KZVBR |  | CHAR | 1 | 0 | Consumption Posting |
| KNTTP |  | KNTTP | T163K | CHAR | 1 | 0 | Account Assignment Category |
| PSTYP |  | PSTYP | T163 | CHAR | 1 | 0 | Item Category in Purchasing Document |
| STAT05 |  | QKZQALSKNT |  | CHAR | 1 | 0 | Account Assignment Key: Inspection Lot |
| KOSTL |  | KOSTL | CSKS | CHAR | 10 | 0 | Cost Center |
| AUFPS |  | RSPOS |  | NUMC | 4 | 0 | Item Number of Reservation/Dependent Requirement |
| ANLN1 |  | ANLN1 | ANLH | CHAR | 12 | 0 | Main Asset Number |
| ANLN2 |  | ANLN2 | ANLA | CHAR | 4 | 0 | Asset Subnumber |
| KONT_PSPNR |  | PS_PSP_PNR | PRPS | NUMC | 8 | 0 | Work Breakdown Structure Element (WBS Element) |
| NPLNR |  | NPLNR | AUFK | CHAR | 12 | 0 | Network Number for Account Assignment |
| APLZL |  | CIM_COUNT |  | NUMC | 8 | 0 | Internal counter |
| KONT_KDAUF |  | KDAUF | VBUK | CHAR | 10 | 0 | Sales Order Number |
| KONT_KDPOS |  | KDPOS |  | NUMC | 6 | 0 | Item Number in Sales Order |
| IMKEY |  | IMKEY |  | CHAR | 8 | 0 | Internal Key for Real Estate Object |
| DABRZ |  | DABRBEZ |  | DATS | 8 | 0 | Reference Date for Settlement |
| KSTRG |  | KSTRG | CKPH | CHAR | 12 | 0 | Cost Object |
| PAOBJNR |  | RKEOBJNR |  | NUMC | 10 | 0 | Profitability Segment Number (CO-PA) |
| PRCTR |  | PRCTR | CEPC | CHAR | 10 | 0 | Profit Center |
| GSBER |  | GSBER | TGSB | CHAR | 4 | 0 | Business Area |
| KONTO |  | SAKNR | SKA1 | CHAR | 10 | 0 | G/L Account Number |
| KOKRS |  | KOKRS | TKA01 | CHAR | 4 | 0 | Controlling Area |
| BUKRS |  | BUKRS | T001 | CHAR | 4 | 0 | Company Code |
| SERNP |  | SERAIL | T377P | CHAR | 4 | 0 | Serial Number Profile |
| LOS_REF |  | QLOS_REF | QALS | NUMC | 12 | 0 | Inspection Lot Number Which Is Referenced |
| BEARBSTATU |  | Q_UNUSED02 |  | CHAR | 2 | 0 | Field Not Used as of 3.0 Field Reserved for SAP |
| STAT32 |  | QSTABI |  | CHAR | 1 | 0 | Inspection lot for stability study |
| STAT33 |  | Q_MS_FLG |  | CHAR | 1 | 0 | Indicator: Multiple Specifications |
| STAT36 |  | Q_UNUSED01 |  | CHAR | 1 | 0 | Field Not Used as of 3.0 Field Reserved for SAP |
| STAT37 |  | Q_UNUSED01 |  | CHAR | 1 | 0 | Field Not Used as of 3.0 Field Reserved for SAP |
| STAT38 |  | Q_UNUSED01 |  | CHAR | 1 | 0 | Field Not Used as of 3.0 Field Reserved for SAP |
| STAT39 |  | Q_UNUSED01 |  | CHAR | 1 | 0 | Field Not Used as of 3.0 Field Reserved for SAP |
| STAT40 |  | Q_UNUSED01 |  | CHAR | 1 | 0 | Field Not Used as of 3.0 Field Reserved for SAP |
| STAT41 |  | Q_UNUSED01 |  | CHAR | 1 | 0 | Field Not Used as of 3.0 Field Reserved for SAP |
| STAT42 |  | Q_UNUSED01 |  | CHAR | 1 | 0 | Field Not Used as of 3.0 Field Reserved for SAP |
| STAT43 |  | Q_UNUSED01 |  | CHAR | 1 | 0 | Field Not Used as of 3.0 Field Reserved for SAP |
| MENGU |  | Q_UNUSED01 |  | CHAR | 1 | 0 | Field Not Used as of 3.0 Field Reserved for SAP |
| KZPZADR |  | Q_UNUSED01 |  | CHAR | 1 | 0 | Field Not Used as of 3.0 Field Reserved for SAP |
| KZPRADR |  | Q_UNUSED01 |  | CHAR | 1 | 0 | Field Not Used as of 3.0 Field Reserved for SAP |
| ZUSCH |  | Q_UNUSED01 |  | CHAR | 1 | 0 | Field Not Used as of 3.0 Field Reserved for SAP |
| ZUSTD |  | Q_UNUSED01 |  | CHAR | 1 | 0 | Field Not Used as of 3.0 Field Reserved for SAP |
| KZERSTLIEF |  | Q_UNUSED01 |  | CHAR | 1 | 0 | Field Not Used as of 3.0 Field Reserved for SAP |
| KZERSTMUST |  | Q_UNUSED01 |  | CHAR | 1 | 0 | Field Not Used as of 3.0 Field Reserved for SAP |
| ADDON_DUMMY |  | QDUMMY |  | CHAR | 1 | 0 | Dummy Field for ADDON Structures in QM |
| WARPL |  | WARPL | MPLA | CHAR | 12 | 0 | Maintenance Plan |
| WAPOS |  | WAPOS |  | CHAR | 16 | 0 | Maintenance item |
| ABNUM |  | ABNUM |  | INT4 | 10 | 0 | Maintenance Plan Call Number |
| STRAT |  | STRAT | T351 | CHAR | 6 | 0 | Maintenance strategy |
| TRIALID |  | RMXTE_TRIALID |  | CHAR | 12 | 0 | Trial Number |
| RESPONSIBLE |  | ESEREALO |  | CHAR | 45 | 0 | Responsible |
| INSP_DOC_NUMBER |  | QINSP_DOC_NUMBER |  | CHAR | 30 | 0 | Inspection Document Number from External System |
| LOG_SYSTEM |  | LOGSYS |  | CHAR | 10 | 0 | Logical system |
| GESSTICHPR_EXT |  | QGESTICH_EXT |  | QUAN | 13 | 3 | Sample Size from External System |
| EINHPROBE_EXT |  | QPROBEMGEH_EXT |  | UNIT | 3 | 0 | Unit of Measure of External Sample |
| PRIO_PUNKTE |  | QPRIO_PUNKTE |  | INT4 | 10 | 0 | Priority Points |
| SIGN_TYPE_RR |  | SIGN_TYPE_RR |  | CHAR | 1 | 0 | Signature Type: Inspection Lot Results Recording |
| SIGN_TYPE_UD |  | SIGN_TYPE_UD |  | CHAR | 1 | 0 | Signature Type: Inspection Lot Usage Decision |
| SIGN_TYPE_SM |  | SIGN_TYPE_SM |  | CHAR | 1 | 0 | Signature Type: Physical-Sample Drawing |
| SIGNSTRAT_RR |  | SIGNSTRAT_RR |  | CHAR | 8 | 0 | Signature Strategy: Inspection Lot Results Recording |
| SIGNSTRAT_UD |  | SIGNSTRAT_UD |  | CHAR | 8 | 0 | Signature Strategy with Individual Signature: Usage Decision |
| SIGNSTRAT_SM |  | SIGNSTRAT_SM |  | CHAR | 8 | 0 | Signature Strategy w. Ind.Signature: Physical-Sample Drawing |

## Foreign Key Relationships

| Field | Foreign Key Table | Foreign Key Field | Check Table | Check Field |
|---|---|---|---|---|
| ANLN1 | QALS | ANLN1 | ANLH | ANLN1 |
| ANLN1 | QALS | MANDANT | ANLH | MANDT |
| ANLN1 | QALS | BUKRS | ANLH | BUKRS |
| ANLN2 | QALS | MANDANT | ANLA | MANDT |
| ANLN2 | QALS | BUKRS | ANLA | BUKRS |
| ANLN2 | QALS | ANLN1 | ANLA | ANLN1 |
| ANLN2 | QALS | ANLN2 | ANLA | ANLN2 |
| ART | QALS | MANDANT | TQ30 | MANDT |
| ART | QALS | ART | TQ30 | ART |
| AUFNR | QALS | MANDANT | AUFK | MANDT |
| AUFNR | QALS | AUFNR | AUFK | AUFNR |
| AUFNR_CO | QALS | MANDANT | AUFK | MANDT |
| AUFNR_CO | QALS | AUFNR_CO | AUFK | AUFNR |
| BLART | QALS | MANDANT | T003 | MANDT |
| BLART | QALS | BLART | T003 | BLART |
| BUKRS | QALS | MANDANT | T001 | MANDT |
| BUKRS | QALS | BUKRS | T001 | BUKRS |
| BWART | QALS | MANDANT | T156 | MANDT |
| BWART | QALS | BWART | T156 | BWART |
| CHARG | QALS | MANDANT | MCH1 | MANDT |
| CHARG | QALS | MATNR | MCH1 | MATNR |
| CHARG | QALS | CHARG | MCH1 | CHARG |
| CHARGNEU | QALS | CHARGNEU | MCH1 | CHARG |
| CHARGNEU | QALS | MANDANT | MCH1 | MANDT |
| CHARGNEU | QALS | MATNRNEU | MCH1 | MATNR |
| DYNHEAD | QALS | DYNHEAD | TQ39A | DYNLEVEL |
| DYNREGEL | QALS | MANDANT | QDDR | MANDT |
| DYNREGEL | QALS | DYNREGEL | QDDR | DYNREGEL |
| EBELN | QALS | MANDANT | EKKO | MANDT |
| EBELN | QALS | EBELN | EKKO | EBELN |
| EBELP | QALS | EBELP | EKPO | EBELP |
| EBELP | QALS | MANDANT | EKPO | MANDT |
| EBELP | QALS | EBELN | EKPO | EBELN |
| EINHPROBE | QALS | MANDANT | T006 | MANDT |
| EINHPROBE | QALS | EINHPROBE | T006 | MSEHI |
| EKORG | QALS | MANDANT | T024E | MANDT |
| EKORG | QALS | EKORG | T024E | EKORG |
| EMATNR | QALS | MANDANT | MARA | MANDT |
| EMATNR | QALS | EMATNR | MARA | MATNR |
| ETENR | QALS | ETENR | EKET | ETENR |
| ETENR | QALS | MANDANT | EKET | MANDT |
| ETENR | QALS | EBELN | EKET | EBELN |
| ETENR | QALS | EBELP | EKET | EBELP |
| EXTNUM | QALS | MANDANT | TQ12 | MANDT |
| EXTNUM | QALS | EXTNUM | TQ12 | EXTNUM |
| GEBEH | QALS | MANDANT | T006 | MANDT |
| GEBEH | QALS | GEBEH | T006 | MSEHI |
| GSBER | QALS | GSBER | TGSB | GSBER |
| GSBER | QALS | MANDANT | TGSB | MANDT |
| HERKUNFT | QALS | HERKUNFT | TQ31 | HERKUNFT |
| HERSTELLER | QALS | MANDANT | LFA1 | MANDT |
| HERSTELLER | QALS | HERSTELLER | LFA1 | LIFNR |
| KDAUF | QALS | MANDANT | VBUK | MANDT |
| KDAUF | QALS | KDAUF | VBUK | VBELN |
| KNTTP | QALS | MANDANT | T163K | MANDT |
| KNTTP | QALS | KNTTP | T163K | KNTTP |
| KOKRS | QALS | KOKRS | TKA01 | KOKRS |
| KOKRS | QALS | MANDANT | TKA01 | MANDT |
| KONTO | QALS | MANDANT | SKA1 | MANDT |
| KONTO | * |  | SKA1 | KTOPL |
| KONTO | QALS | KONTO | SKA1 | SAKNR |
| KONT_KDAUF | QALS | MANDANT | VBUK | MANDT |
| KONT_KDAUF | QALS | KONT_KDAUF | VBUK | VBELN |
| KONT_PSPNR | QALS | MANDANT | PRPS | MANDT |
| KONT_PSPNR | QALS | KONT_PSPNR | PRPS | PSPNR |
| KOSTL | QALS | KOSTL | CSKS | KOSTL |
| KOSTL | * |  | CSKS | DATBI |
| KOSTL | QALS | MANDANT | CSKS | MANDT |
| KOSTL | QALS | KOKRS | CSKS | KOKRS |
| KSTRG | QALS | MANDANT | CKPH | MANDT |
| KSTRG | QALS | KSTRG | CKPH | KSTRG |
| KSTRG | * |  | CKPH | DATBI |
| KUNNR | QALS | MANDANT | KNA1 | MANDT |
| KUNNR | QALS | KUNNR | KNA1 | KUNNR |
| LAGORTCHRG | QALS | MANDANT | MCHB | MANDT |
| LAGORTCHRG | QALS | MATNR | MCHB | MATNR |
| LAGORTCHRG | QALS | WERK | MCHB | WERKS |
| LAGORTCHRG | QALS | LAGORTCHRG | MCHB | LGORT |
| LAGORTCHRG | QALS | CHARG | MCHB | CHARG |
| LAGORTVORG | QALS | MANDANT | T001L | MANDT |
| LAGORTVORG | QALS | WERKVORG | T001L | WERKS |
| LAGORTVORG | QALS | LAGORTVORG | T001L | LGORT |
| LGNUM | QALS | MANDANT | T300 | MANDT |
| LGNUM | QALS | LGNUM | T300 | LGNUM |
| LGPLA | QALS | MANDANT | LAGP | MANDT |
| LGPLA | QALS | LGNUM | LAGP | LGNUM |
| LGPLA | QALS | LGTYP | LAGP | LGTYP |
| LGPLA | QALS | LGPLA | LAGP | LGPLA |
| LGTYP | QALS | MANDANT | T301 | MANDT |
| LGTYP | QALS | LGNUM | T301 | LGNUM |
| LGTYP | QALS | LGTYP | T301 | LGTYP |
| LIFNR | QALS | MANDANT | LFA1 | MANDT |
| LIFNR | QALS | LIFNR | LFA1 | LIFNR |
| LOS_REF | QALS | MANDANT | QALS | MANDANT |
| LOS_REF | QALS | LOS_REF | QALS | PRUEFLOS |
| LS_ABRVW | QALS | MANDANT | TVLV | MANDT |
| LS_ABRVW | QALS | LS_ABRVW | TVLV | ABRVW |
| LS_KDAUF | QALS | MANDANT | VBUK | MANDT |
| LS_KDAUF | QALS | LS_KDAUF | VBUK | VBELN |
| LS_KUNAG | QALS | MANDANT | KNA1 | MANDT |
| LS_KUNAG | QALS | LS_KUNAG | KNA1 | KUNNR |
| LS_LLAND | QALS | MANDANT | T005 | MANDT |
| LS_LLAND | QALS | LS_LLAND | T005 | LAND1 |
| LS_POSNR | QALS | MANDANT | VBUP | MANDT |
| LS_POSNR | QALS | LS_VBELN | VBUP | VBELN |
| LS_POSNR | QALS | LS_POSNR | VBUP | POSNR |
| LS_ROUTE | QALS | MANDANT | TVRO | MANDT |
| LS_ROUTE | QALS | LS_ROUTE | TVRO | ROUTE |
| LS_VBELN | QALS | MANDANT | VBUK | MANDT |
| LS_VBELN | QALS | LS_VBELN | VBUK | VBELN |
| LS_VKORG | QALS | LS_VKORG | TVKO | VKORG |
| LS_VKORG | QALS | MANDANT | TVKO | MANDT |
| MANDANT | QALS | MANDANT | T000 | MANDT |
| MATNR | QALS | MATNR | MARA | MATNR |
| MATNR | QALS | MANDANT | MARA | MANDT |
| MATNRNEU | QALS | MANDANT | MARA | MANDT |
| MATNRNEU | QALS | MATNRNEU | MARA | MATNR |
| MENGENEINH | QALS | MENGENEINH | T006 | MSEHI |
| MENGENEINH | QALS | MANDANT | T006 | MANDT |
| NPLNR | QALS | MANDANT | AUFK | MANDT |
| NPLNR | QALS | NPLNR | AUFK | AUFNR |
| OBJNR | QALS | MANDANT | ONR00 | MANDT |
| OBJNR | QALS | OBJNR | ONR00 | OBJNR |
| OBTYP | QALS | OBTYP | TJ03 | OBTYP |
| PLNTY | QALS | MANDANT | TCA01 | MANDT |
| PLNTY | QALS | PLNTY | TCA01 | PLNTY |
| PPLVERW | QALS | PPLVERW | T411 | VERWE |
| PPLVERW | QALS | MANDANT | T411 | MANDT |
| PRBNAVERF | QALS | MANDANT | QPRVK | MANDT |
| PRBNAVERF | QALS | PRBNAVERF | QPRVK | PRZIEHVERF |
| PRBNAVERF | QALS | PRBNAVV | QPRVK | VERSION |
| PRCTR | * |  | CEPC | KOKRS |
| PRCTR | QALS | MANDANT | CEPC | MANDT |
| PRCTR | QALS | PRCTR | CEPC | PRCTR |
| PRCTR | * |  | CEPC | DATBI |
| PRSCHAERFE | QALS | MANDANT | QDEP | MANDT |
| PRSCHAERFE | QALS | PRSCHAERFE | QDEP | PRSCHAERFE |
| PRSTUFE | QALS | MANDANT | QDPS | MANDT |
| PRSTUFE | QALS | DYNREGEL | QDPS | DYNREGEL |
| PRSTUFE | QALS | PRSTUFE | QDPS | PRSTUFE |
| PSTYP | QALS | MANDANT | T163 | MANDT |
| PSTYP | QALS | PSTYP | T163 | PSTYP |
| PS_PSP_PNR | QALS | MANDANT | PRPS | MANDT |
| PS_PSP_PNR | QALS | PS_PSP_PNR | PRPS | PSPNR |
| QKZVERF | QALS | MANDANT | TQ06 | MANDT |
| QKZVERF | QALS | QKZVERF | TQ06 | QKZVERF |
| QMATAUTH | QALS | MANDANT | TQ01B | MANDT |
| QMATAUTH | QALS | QMATAUTH | TQ01B | QMATAUTH |
| SA_AUFNR | QALS | MANDANT | SAFK | MANDT |
| SA_AUFNR | QALS | SA_AUFNR | SAFK | AUFNR |
| SELHERST | QALS | SELHERST | LFA1 | LIFNR |
| SELHERST | QALS | MANDANT | LFA1 | MANDT |
| SELKUNNR | QALS | SELKUNNR | KNA1 | KUNNR |
| SELKUNNR | QALS | MANDANT | KNA1 | MANDT |
| SELLIFNR | QALS | MANDANT | LFA1 | MANDT |
| SELLIFNR | QALS | SELLIFNR | LFA1 | LIFNR |
| SELMATNR | QALS | MANDANT | MARA | MANDT |
| SELMATNR | QALS | SELMATNR | MARA | MATNR |
| SELPPLVERW | QALS | MANDANT | T411 | MANDT |
| SELPPLVERW | QALS | SELPPLVERW | T411 | VERWE |
| SELWERK | QALS | MANDANT | T001W | MANDT |
| SELWERK | QALS | SELWERK | T001W | WERKS |
| SERNP | QALS | MANDANT | T377P | MANDT |
| SERNP | QALS | SERNP | T377P | SERAIL |
| SLWBEZ | QALS | MANDANT | TQ79 | MANDT |
| SLWBEZ | QALS | SLWBEZ | TQ79 | SLWBEZ |
| SOBKZ | QALS | MANDANT | T148 | MANDT |
| SOBKZ | QALS | SOBKZ | T148 | SOBKZ |
| SPRACHE | QALS | SPRACHE | T002 | SPRAS |
| STAFO | QALS | MANDANT | TMCB | MANDT |
| STAFO | QALS | STAFO | TMCB | STAFO |
| STPRVER | QALS | MANDANT | QDSV | MANDT |
| STPRVER | QALS | STPRVER | QDSV | STICHPRVER |
| STRAT | * |  | T351 | MANDT |
| STRAT | QALS | STRAT | T351 | STRAT |
| STSMA | QALS | MANDANT | TJ20 | MANDT |
| STSMA | QALS | STSMA | TJ20 | STSMA |
| VERID | QALS | MANDANT | MKAL | MANDT |
| VERID | QALS | MATNR | MKAL | MATNR |
| VERID | QALS | WERK | MKAL | WERKS |
| VERID | QALS | VERID | MKAL | VERID |
| WARPL | QALS | WARPL | MPLA | WARPL |
| WARPL | * |  | MPLA | MANDT |
| WERK | QALS | MANDANT | T001W | MANDT |
| WERK | QALS | WERK | T001W | WERKS |
| WERKVORG | QALS | WERKVORG | T001W | WERKS |
| WERKVORG | QALS | MANDANT | T001W | MANDT |

## Source
Scraped from [leanx.eu](https://leanx.eu/en/sap/table/qals.html) on 2026-07-27. leanx.eu is an independent third-party SAP reference resource, not officially affiliated with SAP SE. Delivery class and table type are not exposed by this source and are intentionally omitted. Verify against official SAP documentation before relying on this for production use.
