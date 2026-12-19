# GramaSetu AI – Dataset Version 2 Diagnostic Analysis

**Document Status:** Version 2 Pre-Development Technical Audit  
**Author:** Autonomous Senior AI/ML & Data Quality Engineer  
**Scope:** In-depth evaluation of 419 Approved Relevant Records and 2,806 Needs-Review Records  
**Directory:** `gramasetu_v2/`  

---

## 1. Diagnostic Inspection of the 419 Approved Relevant Records

The 419 records in `gramasetu_audit_output/relevant_records.csv` form the foundational baseline of GramaSetu AI. While they represent the only verified rural commerce content in the original 19,929-record corpus, a rigorous engineering inspection reveals significant structural, stylistic, and thematic weaknesses that must be remediated in Version 2.

### 1.1 Structural Metrics & Completeness
- **Total Records:** 419
- **Synthetic Origin:** 344 of 419 records (82.1%) have `original_prompt == 'N/A'`. Only 75 records (17.9%) originated from real user queries prior to augmentation.
- **Reasoning Trace Gap:** 89 of 419 records (21.2%) have an empty `reasoning_trace`. While the completions are high quality, the absence of step-by-step thinking traces impairs fine-tuning for chain-of-thought (CoT) reasoning models.
- **Prompt Word Count:** Average: 123.6 words (Min: 13 words, Max: 399 words).
- **Completion Word Count:** Average: 897.2 words (Min: 35 words, Max: 2,398 words).

### 1.2 Latent Quality Defects Identified
A granular scan across the 419 records isolated **13 records (3.1%)** with latent quality defects that escaped broad keyword filters:
1. **Conversational Residue & Fabricated URLs:**
   - *Row Index 1170:* Contains multi-turn conversational leakage and a fabricated external website: *"Certainly. The website we referenced earlier is Harvest Quarterly, which you can access at www.harvestquarterly.com..."*
2. **Subtle Foreign Geographic Hallucinations:**
   - *Row Index 4920:* Prompt was augmented with Mandya district, but completion hallucinated Indonesian coffee farming: *"There are no cooperatives registered specifically within Lengon Village. Coffee farmers in the area..."*
3. **Reading Comprehension Artifacts:**
   - *Row Index 8809:* An academic reading comprehension response: *"Based on the provided passage, the benefits to farmers of accessing urban markets are: 1. Increased Income..."* (Lacks operational or computational advice).
4. **Non-Actionable Data Snippets:**
   - *Row Index 8822:* A raw text table snippet of Chikkaballapur agricultural data without instructions, decision-making, or operational recommendations.
5. **Ultra-Short Completions (<100 words):**
   - 12 records contain completions under 100 words (e.g. Row Index 1150, 4920, 6713), failing to provide the detailed financial and logistical breakdowns characteristic of GramaSetu AI.

### 1.3 Stylistic Homogeneity & Template Repetition
- **Template Repetition:** 35+ prompts begin with nearly identical formulaic syntax:
  `"I am coordinating a bulk purchase initiative for our village cluster in [District] to secure [Commodity] before the monsoon peak demand drives prices..."`
  This template lock reduces model generalization and fails to represent how rural kirana shopkeepers, SHG leaders, or smallholders actually converse.
- **Persona Disconnect:** Several prompts adopt artificial academic framing:
  `"As an agroecologist studying biomass, I see the efficiency in collective action..."`
  `"As a plant physiologist studying water stress, I value efficient resource use..."`
  Real rural users require practical, colloquial, and task-oriented prompts grounded in rural business realities.

### 1.4 Commodity & Geographic Imbalance
- **Commodity Skew:** Over 75% of commodity mentions revolve around staple grains and basic inputs: Rice/Paddy (317), Cooking Oil (227), Ragi/Finger Millet (104), Fertilizer/Urea/DAP (187). High-value horticultural perishables (tomatoes, onions, mangoes), spices (Byadgi chilli, turmeric), dairy, and local FMCG inventory are underrepresented.
- **Geographic Clustering:** Only 60 records mention specific Karnataka districts. 90% of those concentrate in South/Central Karnataka: Belagavi (14), Mandya (12), Mysuru (7), Hassan (5), and Dharwad (4). Kalyana Karnataka (Bidar, Kalaburagi, Raichur, Koppal, Yadgir) and Coastal/Malnad Karnataka (Udupi, Dakshina Kannada, Uttara Kannada, Kodagu) have virtually zero representation.

---

## 2. Seven Use-Case Distribution & Critical Data Gaps

The distribution across the seven GramaSetu core use cases exhibits extreme imbalance:

| Use Case ID & Name | V1 Count | V1 Share | Status | Primary Data Gaps |
| :--- | :---: | :---: | :--- | :--- |
| **5.2 Group Buying & Bulk Purchases** | **181** | **43.2%** | Dominant | Skewed heavily toward fertilizer and seeds; lacks joint Kirana FMCG procurement, shared processing equipment orders, and community festival bulk buying. |
| **5.1 Kirana Inventory Management** | **129** | **30.8%** | Dominant | Heavily focused on basic grains; lacks FMCG distributor terms, khata ledger credit cycles, expiry/damage return protocols, and seasonal stocking plans. |
| **8.1 Women's SHG Management & Fulfilment** | **39** | **9.3%** | Moderate | Over-indexed on incense sticks; lacks food processing (pickles, papads, millet snacks), Sanjeevini (KSRLPS) scheme linkage, and federation supply contracts. |
| **6.1 Farmer Market Access** | **38** | **9.1%** | Moderate | Lacks Karnataka APMC online trading rules, Unified Market Platform (ReMS/e-NAM) mechanics, quality assaying standards, and cold storage receipt financing. |
| **5.3 Affordable Transportation & Freight** | **15** | **3.6%** | **CRITICAL GAP** | Near-total absence of rural milk-run schedules, shared tempo/tractor load matching, return-trip backhaul utilization, and ton-km freight cost calculations. |
| **7.1 Artisan Market Access** | **11** | **2.6%** | **CRITICAL GAP** | Only touches Channapatna wooden toys; completely misses Ilkal sarees, Guledgudda Khun, Kinhal toys, Bidriware, Navalgund durries, and rural pottery clusters. |
| **8.2 Rural Youth Employment** | **6** | **1.4%** | **CRITICAL GAP** | Only 6 records in entire corpus. Lacks role definitions for GramaSetu village champions, micro-warehousing runners, delivery agents, and rural logistics aggregators. |

**Key Takeaway:** The primary commercial pillars (5.2 and 5.1) comprise **74.0%** of the dataset, while the enabling logistics, artisanal livelihood, and youth employment pillars (5.3, 7.1, 8.2) account for just **7.6% (32 records)**.

---

## 3. Deep Triage of the 2,806 NEEDS_REVIEW Records

The 2,806 records in `gramasetu_audit_output/needs_review_records.csv` represent technically sound Indian agricultural content that was held back due to lack of direct commercial group-buying alignment or unverified agronomic/market figures.

### 3.1 Sub-Theme Breakdown
- **Input Dosage & Soil Management:** 1,078 records (38.4%)
- **Post-Harvest & Storage Logistics:** 470 records (16.7%)
- **Crop Protection & Pest Advisory:** 411 records (14.6%)
- **Water & Irrigation Management:** 367 records (13.1%)
- **General Agronomic Crop Advisory:** 325 records (11.6%)
- **FPO & Cooperative Operations:** 88 records (3.1%)
- **Market Price & Mandi Access:** 67 records (2.4%)

### 3.2 Tiers for Local Factual Validation & Potential Recovery
Rather than discarding all 2,806 records, they are stratified into three distinct operational tiers:

```
+-----------------------------------------------------------------------------------------+
| TIER 1: HIGH-PRIORITY RECOVERABLE FOR RURAL COMMERCE & LOGISTICS (625 Records)         |
| - 470 Post-Harvest & Storage Logistics (Warehousing, cold storage, grain silos)         |
| - 88 FPO & Cooperative Collective Actions (Joint marketing, machinery sharing)          |
| - 67 Market Price Discovery & Mandi Access (APMC price benchmarks, e-NAM flows)         |
| -> Action: Bridge to Use Cases 5.3 & 6.1 by grounding with Karnataka APMC/WDRA data.    |
+-----------------------------------------------------------------------------------------+
| TIER 2: HIGH-LIABILITY AGRONOMIC INPUT GUIDANCE (1,078 Records)                         |
| - 1,078 Fertilizer, chemical dosages, soil amendments (Urea, DAP, NPK application)     |
| -> Action: Retain in quarantined validation queue. Must be formally reconciled with     |
|    UAS Bangalore / UAS Dharwad Package of Practices before any commercial use.          |
+-----------------------------------------------------------------------------------------+
| TIER 3: PERIPHERAL AGRICULTURAL ADVISORY (1,103 Records)                                |
| - 411 Pest & Disease chemical spraying                                                  |
| - 367 Irrigation scheduling                                                             |
| - 325 General botanical cultivation                                                     |
| -> Action: Outside primary rural commerce scope. Exclude from V2 core SFT dataset to    |
|    prevent domain dilution. Keep in secondary domain reference archive.                 |
+-----------------------------------------------------------------------------------------+
```

---

## 4. Key Remediation Principles for Version 2

1. **Clean Baseline:** Purge the 13 latent defective records from the 419 V1 corpus, retaining 406 pristine baseline records.
2. **Backfill Reasoning Traces:** Generate formal, step-by-step chain-of-thought traces for the 89 records missing reasoning traces to ensure 100% CoT training readiness.
3. **Recover Tier 1 Candidates:** Systematically validate and re-contextualize the 625 Tier 1 storage, FPO, and mandi records using verified Karnataka benchmark data.
4. **Targeted Expansion of Underrepresented Pillars:** Synthesize high-fidelity, grounded operational scenarios to reach minimum representation targets:
   - 300 records for 5.3 (Freight & Logistics)
   - 200 records for 7.1 (Artisan Clusters)
   - 100 records for 8.2 (Rural Youth Champions)
5. **Geographic Grounding:** Anchor prompts across all 31 districts of Karnataka, incorporating authentic taluks, mandis, artisan hubs, and village clusters.
