# GramaSetu AI — Adaptive Intelligence for Rural Commerce and Logistics

**Tagline:** *Connecting Rural Demand, Producers, Logistics and Livelihoods*  
**Region:** India (with primary operational focus across Karnataka's 4 administrative divisions and 31 districts)  
**Target Model Architecture:** `Qwen3.5-2B` with LoRA customization via Adaption's adaptive intelligence workflow  
**Project Status:** **Data Engineering & Quality Validation Milestone Completed (Phase 3B-2); Model Training & Deployment Not Yet Started**

> **Research Prototype Disclaimer:** GramaSetu AI is a research and development prototype. All operational, financial, logistics, and market recommendations require real-world field verification (e.g., local APMC/e-NAM rates, Krishi Vigyan Kendra [KVK] guidance, and licensed veterinary/agronomic specialists) prior to deployment.

---

## 1. Project Overview

Rural micro-enterprises in India face fragmented demand, sub-scale logistics, weak market price discovery, and non-digital working capital constraints. **GramaSetu AI** is a domain-adapted AI initiative focused on practical, constraint-aware operational decision support across seven core rural commerce and logistics pillars:

| ID | Use Case | Core Operational Scope |
|---|---|---|
| **5.1** | **Kirana Inventory Management** | Working-capital splits, FEFO expiry control, monsoon spoilage prevention, khata credit discipline, freight-adjusted EOQ |
| **5.2** | **Group Buying & Bulk Purchases** *(Primary Theme Anchor)* | Horizontal kirana/farmer buying clubs, fair discount & cost sharing, crate/packaging MOQs, free-rider & dropout governance |
| **5.3** | **Affordable Transportation & Freight** | Linear milk-run loops, empty-backhaul traps, volumetric-vs-weight cost splitting, EV 3W vs diesel vehicle sizing, checkpost/weighbridge SOPs |
| **6.1** | **Farmer Market Access** | Farmgate vs APMC net-back math, sorting/grading splits, hermetic post-harvest preservation, e-NWR hold vs distress sale, contract side-selling governance |
| **7.1** | **Artisan Market Access** | Tiered B2B/B2C craft costing, GI & traditional craft packaging, craft mela break-even math, non-toxic finishes, monsoon craft storage, apprentice wages |
| **8.1** | **Women's SHG Management & Fulfilment** | Household-schedule shift batching, net payout vs revolving reserve splits, full-costing audits, cluster co-branding, festive hamper liquidity |
| **8.2** | **Rural Youth Employment** | EV 3W multi-stream feeder economics, PACS grading/e-NAM infomediary desks, solar cold-room & dryer AMCs, mobile repair hubs, kirana parcel logistics |

---

## 2. Verified Dataset & Training Status (Honest Snapshot)

GramaSetu AI's V2 pipeline prioritizes strict **zero-fabrication provenance** and **evidence-gated curation** over volume:

| Stage / Artifact | Status | Record Count | Key Location |
|---|---|---:|---|
| **V1 Raw Augmented Source** | Preserved (Immutable) | `19,929` | `gramasetu_rural_commerce (augmented) (1).csv` *(preserved locally; excluded via `.gitignore`)* |
| **V1 Full Audit** | Completed & Reconciled | `419` Relevant / `2,806` Review / `16,704` Mismatch | [`gramasetu_audit_output/`](gramasetu_audit_output/audit_report.txt) |
| **V2 Phase 1 (Baseline Cleaning)** | Completed (`13` quarantined, `78` trace backfills) | **`406`** | [`v2_phase1_cleaned.csv`](gramasetu_v2/v2_phase1_cleaned.csv) |
| **V2 Phase 2 (Tier-1 Review)** | Completed (`625` audited; `477` rejected, `15` reserved, `31` expert review) | **`102`** | [`v2_phase2_approved.csv`](gramasetu_v2/v2_phase2_approved.csv) |
| **V2 Phase 3B-1 (Calibration Pilot)** | Completed (`100/100` Gate A, `25/25` Gate M) | **`100`** | [`v2_3B1_synthetic_pilot.csv`](gramasetu_v2/phase3_batch_3B1/v2_3B1_synthetic_pilot.csv) |
| **V2 Phase 3B-2 (Deficit Scale-Up)** | Completed (`316/316` Gate A, `32/32` Gate M) | **`316`** | [`v2_3B2_synthetic.csv`](gramasetu_v2/phase3_batch_3B2/v2_3B2_synthetic.csv) |
| **Canonical Curated V2 Pool (So Far)** | **Verified Unmerged on Disk (`8.2` at `100/100`)** | **`924 / 2,000`** | [`adaption_bundle/`](gramasetu_v2/adaption_bundle/bundle_manifest.json) (`739/92/93` splits) |
| **Remaining Synthetic Target (`3B-3`–`3B-5`)** | **Not Yet Started** | `1,076` planned | [`v2_phase3_generation_plan.md`](gramasetu_v2/v2_phase3_generation_plan.md) |
| **Adaption App / Qwen3.5-2B LoRA Training** | **Not Completed (`Auth Gate` on `adaptionlabs.ai/app/auth`; CPU-only locally)** | N/A | `0` V2 checkpoints / `0` LLM evals |

> *Notes:*
> - All **416** canonical Phase 3B synthetic records (`100` in Batch 3B-1 + `316` in Batch 3B-2) present **illustrative operational scenarios and are not independently verified real-world facts**.
> - No trained model checkpoints, LoRA adapters, or baseline/fine-tuned evaluation runs currently exist in this repository (`model training is not complete`).
> - An earlier 100-record exploratory Phase 3A pilot (`gramasetu_v2/phase3_pilot/v2_phase3a_synthetic_pilot.csv` *(preserved locally; excluded via `.gitignore`)*) using a 13-column layout is preserved for audit traceability and excluded from the canonical `924`-record `5`-column Phase 3B pool.

---

## 3. Repository Structure & Hackathon Documentation

- **Submission Documentation:**
  - [`MODEL_CARD.md`](MODEL_CARD.md) — Target `Qwen3.5-2B` + LoRA architecture, safety boundaries, and current pre-training status
  - [`DATASET_CARD.md`](DATASET_CARD.md) — V1/V2 curation pipeline, provenance manifests, and Gate A / Gate M standards
  - [`TECHNICAL_REPORT.md`](TECHNICAL_REPORT.md) — Full engineering methodology, V1 defect taxonomy, Phase 1–3B results, and planned evaluation design
  - [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md) — Scripts, SHA-256 verification locks, and step-by-step audit reproduction
  - [`SUBMISSION_CHECKLIST.md`](SUBMISSION_CHECKLIST.md) — Deliverable inventory and explicitly flagged missing hackathon items
- **Pipeline & Validation Scripts (Root):**
  - [`gramasetu_auditor.py`](gramasetu_auditor.py), [`run_pipeline.py`](run_pipeline.py), [`independent_validator.py`](independent_validator.py), [`update_reports.py`](update_reports.py)
  - [`execute_phase1.py`](execute_phase1.py), [`execute_phase2.py`](execute_phase2.py), [`build_phase3a_artifacts.py`](build_phase3a_artifacts.py)
- **V2 Artifacts & Exports:**
  - Core V2 matrices & reports: [`gramasetu_v2/`](gramasetu_v2/v2_allocation_matrix.csv)
  - Adaption-ready `924`-record bundle & zero-leakage `739 / 92 / 93` splits: [`gramasetu_v2/adaption_bundle/bundle_manifest.json`](gramasetu_v2/adaption_bundle/bundle_manifest.json)
  - Dataset & Gate A/M validation charts: [`01_v1_to_v2_audit_funnel.png`](visualizations/01_v1_to_v2_audit_funnel.png), [`02_use_case_coverage_and_gaps.png`](visualizations/02_use_case_coverage_and_gaps.png), [`03_karnataka_geography_and_diversity.png`](visualizations/03_karnataka_geography_and_diversity.png), [`04_gate_a_dedup_and_wordcounts.png`](visualizations/04_gate_a_dedup_and_wordcounts.png)
  - Ready-to-submit HackCulture text: [`HACKCULTURE_SUBMISSION.md`](HACKCULTURE_SUBMISSION.md)
- **Archived Colab Notebooks (Preserved from Initial Remote History):** [`GramaSetu_AI.ipynb`](GramaSetu_AI.ipynb), [`GramaSetu_AI_Dataset_Cleaning.ipynb`](GramaSetu_AI_Dataset_Cleaning.ipynb)

---

## 4. Dataset & Validation Visualizations

![V1 to V2 Curation Funnel](visualizations/01_v1_to_v2_audit_funnel.png)
![Use-Case Coverage and Gaps](visualizations/02_use_case_coverage_and_gaps.png)
![Karnataka Geography and Diversity](visualizations/03_karnataka_geography_and_diversity.png)
![Gate A Word Counts and Deduplication](visualizations/04_gate_a_dedup_and_wordcounts.png)
