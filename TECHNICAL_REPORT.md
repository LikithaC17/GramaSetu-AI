# GramaSetu AI V2 — Technical Report (Adaptive Intelligence Challenge)

**Project:** GramaSetu AI — Complete Rural Commerce Ecosystem (`Theme: Rural FMCG & Logistics`)  
**Target Geography:** India (with operational focus across Karnataka)  
**Authoring Status:** **Pre-Training Data Engineering & Validation Complete through Phase 3B-2 (`924 / 2,000` Curated Records)**  
**Research Prototype Notice:** No fine-tuned model weights or live deployment evaluations exist yet; findings below reflect rigorous data engineering, quality validation, and architecture design.

---

## 1. Problem Framing & Seven Use Cases

Rural micro-entrepreneurs across Karnataka face fragmented wholesale purchasing, idle cargo capacity, poor post-harvest logistics, opaque mandi discovery, and scarce local advisory services. **GramaSetu AI** organizes domain intelligence into seven concrete pillars anchored on **5.2 Group Buying & Bulk Purchases**:

1. **5.1 Kirana Inventory Management** — Village shop working capital, monsoon hygroscopic spoilage, FEFO expiry sweeps, khata leakage, freight-adjusted EOQ.
2. **5.2 Group Buying & Bulk Purchases** *(Primary Problem Statement)* — Collective wholesale sourcing, split-freight rebates, deposit/escrow rules, discount-trap avoidance.
3. **5.3 Affordable Transportation & Freight** — Linear milk-run pickup routes, empty-backhaul traps, 50/50 weight-and-floor billing, EV 3W vs diesel vehicle sizing, checkpost/weighbridge SOPs.
4. **6.1 Farmer Market Access** — Farmgate vs APMC net-back calculation, sorting/grading ROI, hermetic storage + e-NWR financing vs distress sales.
5. **7.1 Artisan Market Access** — Direct craft B2B pricing, breakage-safe gift packaging, mela break-even math, non-toxic preschool/kitchen finishes, apprentice wages.
6. **8.1 Women's SHG Management & Fulfilment** — Shift production planning around domestic schedules, 20% corpus reserve accounting, full-cost wage audits.
7. **8.2 Rural Youth Employment** — EV 3W stacked feeder routes, PACS moisture/e-NAM infomediary desks, solar dryer & pump AMCs, kirana parcel hubs.

---

## 2. Version 1 Audit & Root-Cause Discovery (`19,929` Source Records)

An exhaustive automated + independent audit ([`audit_report.txt`](gramasetu_audit_output/audit_report.txt), [`independent_validation_report.txt`](independent_validation_report.txt)) of `gramasetu_rural_commerce (augmented) (1).csv` *(preserved locally; excluded via `.gitignore`)* (`206,559,929` bytes, `19,929` records) revealed **97.90% contamination or out-of-scope spillover**:

| Classification | Count | Share | Key Findings |
|---|---:|---:|---|
| **`RELEVANT`** | `419` | `2.10%` | Usable rural commerce records isolated in `cleaned_gramasetu_dataset.csv` |
| **`NEEDS_REVIEW`** | `2,806` | `14.08%` | Domain agronomy/storage/FPO items needing factual & use-case audit |
| **`MISMATCH`** | `16,704` | `83.82%` | Disqualified across 5 major defect modes |

**Systemic V1 Defects Identified:**
- **Irrelevant Subject Intrusion (`8,465` records):** Academic calculus/algebra, IUPAC chemistry, US corporate earnings, IT support, persona chatbots.
- **Foreign Geographic & Currency Contamination (`7,150` records):** Kenyan, Nigerian, Ghanaian, South African currencies (`KES`, `NGN`, `GHS`, `ZAR`, `USD`) and fintech apps (`M-Pesa`, `MTN MoMo`).
- **Synthetic Prompt–Completion Desync (`321` prompt-completion mismatches, incl. `138` augmented Karnataka prompts paired with Kenyan/Nigerian/Ugandan answers).**
- **Corrupted PlantVillage Paths (`698` records):** Broken image filename references with blind dummy diagnostics.
- **Unsafe / Duplicate / Incomplete (`70` records):** Chemical hazards (`19`), duplicates (`50`), incomplete answers (`1`).

---

## 3. Version 2 Curation Pipeline (Phases 1, 2, 3A & 3B-1/3B-2)

### 3.1 Phase 1 — Baseline Sanitization (`419 -> 406`)
- Row-level inspection quarantined **`13` latent defective records** (`11` overlapping missing reasoning traces) in `gramasetu_v2/v2_phase1_rejected.csv` *(preserved locally; excluded via `.gitignore`)* due to conversational URL leaks (`1170`), Indonesian/Kenyan geographic leakage (`4920`, `5818`), dictionary translation (`4954`), and <80-word stubs.
- Remaining **`406` records** ([`v2_phase1_cleaned.csv`](gramasetu_v2/v2_phase1_cleaned.csv)) kept `328` verified reasoning traces intact and backfilled **`78` missing traces** with structured factual operational summaries (`reasoning_trace_source = synthetic_backfill_phase1`), logged in [`v2_phase1_change_log.csv`](gramasetu_v2/v2_phase1_change_log.csv).

### 3.2 Phase 2 — Tier-1 Candidate Validation (`625 -> 102`)
- Audited all **`625`** Tier-1 candidates (`470` Post-Harvest Storage, `67` Mandi Price Discovery, `88` FPO Collective Action) from `needs_review_records.csv` without relaxing standards to fill quotas (`400` was provisionally planned; only qualified records passed):
  - **`APPROVED_FOR_V2`:** **`102` (`16.3%`)** -> [`v2_phase2_approved.csv`](gramasetu_v2/v2_phase2_approved.csv) (`5.2: 18, 5.3: 41, 6.1: 41, 7.1: 1, 8.1: 1`)
  - **`REJECTED`:** `477` (`76.3%`) — `258` `Example-case XXXX` hallucinations, `123` pure NPK agronomy out of scope, `72` off-topic/non-India, `12` persona noise, `7` broken placeholders, `3` RLHF evaluator leaks (`Step 1 — Compare`, `Response A/B`), `2` duplicates.
  - **`RESERVED_FOR_FUTURE_REVIEW`:** `15` (`2.4%`)
  - **`REQUIRES_EXPERT_VERIFICATION`:** `31` (`5.0%`) — restricted grain fumigants (`Aluminum Phosphide`), pesticide advisories, complex SEBI/RBI instruments.
- **Revised V2 Synthetic Requirement:** `2,000 - 406 - 102 = 1,492` synthetic records scheduled across **5 staged batches** (`3B-1: 100`, `3B-2: 316`, `3B-3: 300`, `3B-4: 340`, `3B-5: 436`).

### 3.3 Phase 3A Blueprint & Quality Gates (`Gate A` + `Gate M`)
To defeat template repetition and hallucinations ([`v2_phase3_generation_blueprint.md`](gramasetu_v2/v2_phase3_generation_blueprint.md), [`v2_phase3_quality_gates.md`](gramasetu_v2/v2_phase3_quality_gates.md)):
- **Six-Axis Scenario Diversity:** `73` non-overlapping operational archetypes ([`v2_phase3_scenario_matrix.csv`](gramasetu_v2/v2_phase3_scenario_matrix.csv)), all `4` Karnataka divisions / `31` districts (`<= 6%` district cap), `6` prompt voices (`10%–25%` each), `3` complexity tiers (`L1/L2/L3`), micro-to-FPO business scale, and **`>= 15%` negative/rejection cases** (so the assistant rejects unviable loans, EV range breaches, or unsafe workarounds).
- **Gate A (Automated Validation — `100%` Hard Pass):** Length & prefix checks (`ep >= 45w`, `ec 220–900w`, `rt 50–180w`), zero-tolerance chemical/URL/phone/CoT/foreign-law blacklists, district-division validation, and **5-gram Jaccard** (`< 0.65` prompt, `< 0.60` completion) + **150-char opening `SequenceMatcher`** (`< 0.70`) deduplication against all prior approved records + intra-batch.
- **Gate M (Stratified Manual Audit — `<= 2.0%` Major Defect Ceiling):** Independent human-style inspection of prompt-constraint alignment, worked arithmetic verification, Karnataka realism, safety compliance, and factual reasoning honesty (`25%` on `3B-1`, `>= 10%` on `3B-2`).

### 3.4 Completed Phase 3B Batches (`416 / 1,492` Synthetic Built)

| Batch | Target | Gate A Result | Gate M Result | Deduplication Maxima | Remediation Log |
|---|---:|---|---|---|---:|
| **3B-1** (`Calibration Pilot`) | `100` (`all 7 UCs`) | **`100 / 100 PASS`** | **`25 / 25 PASS`** (`25%`, `0` major/crit) | Prior508 EP=`0.0149`, EC=`0.0019`; SeqM=`0.6000` | `3` minor (`GS-V2-3B1-004, 072, 096`) -> fixed & synced |
| **3B-2** (`Deficit Scale-Up`) | `316` (`5.3: 124, 7.1: 108, 8.2: 84`) | **`316 / 316 PASS`** | **`32 / 32 PASS`** (`10.1%`, `0` major/crit) | Prior608 EP=`0.0455`, EC=`0.0116`; SeqM=`0.6867` | `45` entries (`44` pre-freeze word-count expansions + `1` minor arithmetic clarity fix on `GS-V2-3B2-094`) |

> **Current Verified Corpus Milestone:** `406 (P1) + 102 (P2) + 100 (3B-1) + 316 (3B-2) = ` **`924` curated, verified records (`46.2%` of `2,000` target)**, with Use Case `8.2` (`100/100`) fully complete.

---

## 4. Planned Qwen3.5-2B LoRA Approach & Current Training Status

- **Base Model & Adaptation Strategy:** `Qwen/Qwen3.5-2B` paired with parameter-efficient **LoRA** via Adaption's adaptive intelligence workflow, formatting the 5 core schema columns (`enhanced_prompt` -> factual `reasoning_trace` + actionable `enhanced_completion`), staged inside [`gramasetu_v2/adaption_bundle/`](gramasetu_v2/adaption_bundle/bundle_manifest.json) (`739` train / `92` val / `93` held-out test, `0` cross-split prompt overlap).
- **Actual Status & Recorded Blocker:**
  - **Adaption Platform Access Blocker:** Browser automation reached `https://adaptionlabs.ai/app/auth`, where interactive user sign-in inside the isolated built-in browser session was not completed (`HTTP 400` on auth refresh). Local compute is CPU-only (`torch 2.14.1+cpu`, no GPU).
  - **Fine-Tuning Execution:** **NOT COMPLETE** (`0` V2 checkpoints, `0` LoRA adapters, `0` V2 training runs executed; earlier [`GramaSetu_AI.ipynb`](GramaSetu_AI.ipynb) reflects V1 Colab inference experiments against a Drive-hosted model not stored in this repo).
  - **Baseline vs Adapted Evaluations:** **NOT COMPLETE** (`0` quantitative LLM benchmark evaluation metrics generated yet).
- **Visualizations Generated (`matplotlib` from verified CSVs):**
  - [`01_v1_to_v2_audit_funnel.png`](visualizations/01_v1_to_v2_audit_funnel.png) | [`02_use_case_coverage_and_gaps.png`](visualizations/02_use_case_coverage_and_gaps.png) | [`03_karnataka_geography_and_diversity.png`](visualizations/03_karnataka_geography_and_diversity.png) | [`04_gate_a_dedup_and_wordcounts.png`](visualizations/04_gate_a_dedup_and_wordcounts.png)

---

## 5. Known Limitations & Future Roadmap

1. **Remaining Synthetic Gap (`1,076` Records):** Batches `3B-3` (`300`: `5.1` + `8.1`), `3B-4` (`340`: `5.2` + `5.3` + `7.1`), and `3B-5` (`436`: `5.1` + `5.2` + `6.1`) remain to be generated and Gate A/M audited before dataset merging.
2. **Unmerged Corpus & Missing Training Harness:** Final deduplication and merging of the `2,000`-record V2 dataset and Qwen3.5-2B LoRA trainer configuration await completion of Batch `3B-5`.
3. **English-Only Curation & Live Market Grounding:** V2 records are authored in English with regional domain vocabulary; real-world deployment additionally requires Kannada translation/evaluation, KVK expert sign-off on quarantined chemical records, and integration with live e-NAM/APMC feeds rather than static hypothetical prices.
