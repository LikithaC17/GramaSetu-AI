# GramaSetu AI – Dataset Version 2 Development Plan

**Project:** GramaSetu AI – Complete Rural Commerce Ecosystem  
**Theme:** Rural FMCG & Logistics  
**Target Geography:** India (with primary focus on Karnataka)  
**Document Status:** Pending User Review & Approval  
**Working Directory:** `gramasetu_v2/`  

---

## 1. Executive Vision & Objectives

Version 1 established a clean, auditable foundation of **419 relevant records**, but suffered from extreme use-case skew (74% concentrated in just two use cases), severe underrepresentation of logistics, artisans, and youth employment (only 32 records combined), 89 missing reasoning traces, and synthetic template repetition.

**The Objective of Version 2:**  
Transform GramaSetu AI's training data into an enterprise-grade, balanced, multi-persona, and geographically comprehensive dataset of **2,000 high-fidelity records** covering the entire rural commerce lifecycle across all 31 districts of Karnataka.

---

## 2. Measurable Quality Targets for Version 2

| Dimension | Version 1 Baseline | Version 2 Target | Verification Method |
| :--- | :---: | :---: | :--- |
| **Total Clean Records** | 419 records | **2,000 records** | Exact row count reconciliation |
| **Pillar 5.1 (Kirana Inventory)** | 129 records (30.8%) | **400 records (20.0%)** | Automated use-case classification |
| **Pillar 5.2 (Group Buying)** | 181 records (43.2%) | **500 records (25.0%)** | Automated use-case classification |
| **Pillar 5.3 (Freight & Logistics)** | 15 records (3.6%) | **300 records (15.0%)** | Critical gap closure (+1,900%) |
| **Pillar 6.1 (Farmer Market Access)**| 38 records (9.1%) | **300 records (15.0%)** | Critical gap closure (+689%) |
| **Pillar 7.1 (Artisan Market Access)**| 11 records (2.6%) | **200 records (10.0%)** | Critical gap closure (+1,718%) |
| **Pillar 8.1 (Women's SHG)** | 39 records (9.3%) | **200 records (10.0%)** | Value-addition diversification (+412%)|
| **Pillar 8.2 (Youth Employment)** | 6 records (1.4%) | **100 records (5.0%)** | Critical gap closure (+1,566%) |
| **Reasoning Trace Coverage** | 78.8% (89 missing) | **100.0% (0 missing)** | Zero empty `reasoning_trace` cells |
| **Karnataka District Coverage** | 12 districts (shallow) | **All 31 districts** | Entity extraction & NER validation |
| **Foreign Geographic Leakage** | 2 records with subtle leakage | **0.0% (Zero tolerance)** | Regex foreign ontology scanner |
| **Conversational Residuals** | 1 record with fake URL/chat | **0.0% (Zero tolerance)** | Multi-turn artifact filter |
| **Template Redundancy** | 35+ identical openings | **<2% syntactic similarity**| Sentence-transformer embedding deduplication |

---

## 3. Five-Phase Implementation Roadmap

```
Phase 1: V1 Baseline Refinement (Purge 13 defective rows, backfill 89 reasoning traces -> 406 clean V1)
   │
   ▼
Phase 2: Tier 1 NEEDS_REVIEW Ingestion (Recover & validate 625 storage, FPO, and mandi records)
   │
   ▼
Phase 3: Targeted Scenario Generation for Deficit Pillars (Generate ~969 grounded scenarios for 5.3, 7.1, 8.2)
   │
   ▼
Phase 4: Linguistic & Regional Karnataka Enrichment (Local terminology, APMC mandis, craft clusters)
   │
   ▼
Phase 5: Automated Double-Pass Verification & Train/Val/Test Stratified Split (Final V2 Dataset)
```

### Phase 1: V1 Baseline Refinement & Curation
- **Action 1.1:** Quarantine and exclude the 13 identified defective records (e.g. Row 1170 with fake URL `harvestquarterly.com`, Row 4920 with Indonesian `Lengon Village`, Row 8809 reading comprehension passage).
- **Action 1.2:** Retain the remaining **406 pristine baseline records**.
- **Action 1.3:** Backfill the **89 records missing reasoning traces** with structured, step-by-step chain-of-thought analysis covering:
  1. *Problem Decomposition* (Financial constraints, logistics bottlenecks, volume gaps).
  2. *Operational Mathematical Calculations* (Unit economics, freight cost per ton-km, group discount tiers).
  3. *Risk & Contingency Assessment* (Transit spoilage, payment default, price volatility).
  4. *Actionable Recommendations* (Specific phased execution steps).

### Phase 2: Factual Validation & Ingestion of Tier 1 NEEDS_REVIEW Records
- **Action 2.1:** Extract the 625 Tier 1 candidates identified from `needs_review_records.csv`:
  - 470 Post-Harvest & Storage Logistics records.
  - 88 FPO & Cooperative Collective Action records.
  - 67 Market Price Discovery & Mandi Access records.
- **Action 2.2:** Ground each record against verified Karnataka agricultural and market realities:
  - *Storage:* Integrate real warehouse receipt financing rules (WDRA / e-NWR) and realistic shelf-life under Karnataka ambient temperatures.
  - *Mandis:* Align price benchmarks with Karnataka Unified Market Platform (ReMS) and Agmarknet modal price ranges for major APMC mandis (e.g., Kolar, Byadgi, Raichur, Tiptur, Shimoga).
  - *FPOs:* Incorporate Karnataka Souharda Sahakari Act cooperative norms and SFAC matching equity schemes.
- **Action 2.3:** Discard or leave in quarantine Tier 2 (1,078 chemical dosage records) and Tier 3 (1,103 general botanical cultivation records) to prevent agronomic liability and domain dilution.

### Phase 3: Targeted Synthetic Augmentation for Underrepresented Pillars
To achieve the 2,000-record balanced target, synthesize grounded, high-fidelity operational scenarios specifically targeting the three deficit pillars:

1. **Use Case 5.3 – Affordable Transportation & Freight (+285 new records):**
   - *Scenarios:* Shared tempo load-consolidation between neighboring villages; empty return-trip matching (*backhaul*); rural milk-run pickup schedules; tractor freight sharing for bulky harvests; calculating freight cost per bag vs. hiring dedicated vehicle.
   - *Geographies:* Bengaluru Rural–Kolar corridor; Hubballi–Dharwad feeder routes; Belagavi sugarcane transit routes; Mysuru–Chamarajanagar horticultural routes.

2. **Use Case 7.1 – Artisan Market Access (+189 new records):**
   - *Scenarios:* Channapatna toy artisan raw wood and lacquer bulk purchase; Ilkal saree weaver silk thread collective procurement; Guledgudda Khun fabric collective dying; Kinhal craft cooperative marketing; Bidriware zinc/copper bulk import; Navalgund durrie weaver collective exhibitions and e-commerce pricing.
   - *Economics:* Raw material cost reduction through demand pooling, craft certification (GI tag compliance), working capital cycle management.

3. **Use Case 8.2 – Rural Youth Employment (+94 new records):**
   - *Scenarios:* GramaSetu village champions managing local order aggregation; youth operating rural micro-fulfillment hubs; delivery runners coordinating last-mile deliveries from taluk centers to interior hamlets; freight dispatch coordinators; quality-check inspection agents for APMC-bound produce.

### Phase 4: Linguistic & Cultural Authenticity Enrichment
- **Diverse Personas:** Shift away from repetitive `"I am coordinating..."` templates. Prompts will feature authentic, distinct personas:
  - *Grama Kirana* shopkeeper balancing cash flow and seasonal festival stocking.
  - *Stree Shakti / Sanjeevini SHG* leader seeking wholesale prices for packaging pouches.
  - *FPO Board Member* evaluating whether to sell at the farm gate or transport to the APMC yard.
  - *Rural Pickup Truck Owner* calculating diesel break-even for return trips.
  - *Village Youth Champion* managing orders on behalf of elderly non-smartphone farmers.
- **Authentic Terminology:** Integrate genuine regional commercial terminology:
  - *Santhe* (weekly village market), *Khata* (informal credit ledger), *Hamali* (loading/unloading labor charges), *Kandi* / *Quintal* / *Bag* (standard rural units), *APMC Cess*, *ReMS*, *Mandi Vyapari*, *Souharda Sahakari*.

### Phase 5: Verification, Benchmarking & Train/Val/Test Split
- **Automated Verification Suite:**
  - Zero-defect audit checking schema, missing values, foreign terms, and length constraints.
  - Semantic deduplication using sentence embeddings to ensure high prompt diversity (cosine similarity threshold < 0.85).
- **Stratified Train / Val / Test Partitioning:**
  - `gramasetu_v2_train.csv` (80% – 1,600 records)
  - `gramasetu_v2_val.csv` (10% – 200 records)
  - `gramasetu_v2_test.csv` (10% – 200 records)
  - Stratified equally across all seven use cases to enable rigorous, unbiased benchmarking during future fine-tuning.

---

## 4. Risk Mitigation & Compliance Safeguards

1. **No Unsupported Agricultural Advice:**  
   GramaSetu AI focuses strictly on *rural commerce, group purchasing, logistics, and market access*. No synthetic pesticide or chemical spraying advice will be fabricated. All agronomic elements will remain limited to input logistics, purchasing economics, and post-harvest storage.
2. **Strict File Preservation:**  
   All Version 1 files (`gramasetu_rural_commerce (augmented) (1).csv` and `gramasetu_audit_output/*`) remain locked, unedited, and permanently preserved. All Version 2 files will reside exclusively in `gramasetu_v2/`.
3. **No Premature Model Training:**  
   Zero fine-tuning or model checkpoints will be initiated until the Version 2 dataset is fully constructed, validated, and formally reviewed.

---

## 5. Next Steps & Approval Gate

Before executing Phase 1 through Phase 5, this plan is submitted to the project architect for formal review:
- **Approval Checkpoint:** Review the target metrics, use-case distributions, and implementation phases.
- **Upon Approval:** Execute Phase 1 (curating the 406 clean V1 records and backfilling reasoning traces) and generate the first batch of validated Tier 1 records.
