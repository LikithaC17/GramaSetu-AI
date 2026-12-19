# Model Card: GramaSetu AI (`Qwen3.5-2B` LoRA — Pre-Training Stage)

> **SUBMISSION TRANSPARENCY NOTICE:** As of **2026-12-19**, **no model fine-tuning has been executed**. There are **0 trained model checkpoints**, **0 LoRA adapter weights** (`.safetensors` / `.bin`), and **0 baseline or fine-tuned benchmark evaluation runs** in this repository. This Model Card documents the verified architecture plan, training corpus status, and intended safety/deployment constraints.

---

## 1. Model Details

| Field | Value / Current Status |
|---|---|
| **Project Name** | GramaSetu AI (`Connecting Rural Demand, Producers, Logistics and Livelihoods`) |
| **Intended Base Model** | `Qwen3.5-2B` |
| **Adaptation Method** | LoRA (Low-Rank Adaptation) via Adaption's adaptive intelligence workflow |
| **Current Training Status** | **NOT STARTED** (`0` epochs run; awaiting completion of V2 Phase 3B Batches `3B-3`–`3B-5` and corpus merge) |
| **Checkpoint Artifacts in Repo** | **NONE** (no `.safetensors`, `.bin`, `.pt`, `adapter_config.json`, or trainer configs exist locally) |
| **Hugging Face / Kaggle Model URL** | **NOT PUBLISHED** |
| **Primary Language & Domain** | English (with Karnataka regional agricultural, FMCG, craft, and mandi terminology) |
| **Model Type** | Research prototype domain-adapted causal instruction-following assistant |

---

## 2. Intended Use & Seven Target Domains

Once trained on the completed `2,000`-record V2 corpus, the target model is intended to assist rural micro-entrepreneurs, farmer producer organizations (FPOs), kirana retailers, craft clusters, women's self-help groups (SHGs), and rural youth across India (with special relevance to Karnataka):

1. **5.1 Kirana Inventory Management** — Stock rotation, working capital allocation, monsoon dampness controls, trade credit tradeoffs.
2. **5.2 Group Buying & Bulk Purchases** — Joint procurement math, fair transport/rebate splits, member deposit/escrow rules.
3. **5.3 Affordable Transportation & Freight** — Route sequencing, payload/range vehicle selection, empty-backhaul audits, pre-dispatch lot manifests.
4. **6.1 Farmer Market Access** — Net-back price arbitrage across farmgate vs APMC yards, sorting/grading ROI, non-chemical storage vs distress sale.
5. **7.1 Artisan Market Access** — Direct B2B craft pricing, damage-resistant gift packaging, craft-mela break-even math, non-toxic finish rules.
6. **8.1 Women's SHG Management & Fulfilment** — Shift production planning, 20% corpus reserve accounting, full-cost wage accounting.
7. **8.2 Rural Youth Employment** — Multi-stream EV logistics, PACS grading/e-NAM fee desks, solar asset AMCs, rural parcel hubs.

### Out-of-Scope & Prohibited Uses
- **NO Agricultural Chemical / Fumigant Prescriptions:** The model must never recommend dosages, mixing ratios, or application schedules for chemical pesticides, insecticides, fungicides, artificial fruit ripeners (`calcium carbide`, `ethephon`), or restricted fumigants (`aluminium phosphide`, `celphos`, `methyl bromide`).
- **NO Autonomous Financial, Credit, or Legal Decisions:** Outputs use illustrative scenario arithmetic and are not certified accounting, GST/E-Way legal counsel, or bank underwriting advice.
- **NO Unverified Live Market Quotes:** The planned small-parameter model does not query live e-NAM or APMC APIs directly unless externally tool-augmented.

---

## 3. Training Data Readiness (Current Verified Pool: `924 / 2,000`)

Before fine-tuning begins, the training schema uses the 5-column alignment structure (`original_prompt`, `original_completion`, `enhanced_prompt`, `enhanced_completion`, `reasoning_trace`):

| Source Component | Records | Provenance / Verification State |
|---|---:|---|
| Phase 1 Cleaned V1 Baseline ([`v2_phase1_cleaned.csv`](gramasetu_v2/v2_phase1_cleaned.csv)) | `406` | Cleaned from `419` V1 `RELEVANT` records (`13` quarantined); `78` factual reasoning summaries backfilled cleanly |
| Phase 2 Tier-1 Approved ([`v2_phase2_approved.csv`](gramasetu_v2/v2_phase2_approved.csv)) | `102` | Selected from `625` audited candidates (`477` rejected, `15` reserved, `31` escalated for expert review) |
| Phase 3B-1 Pilot ([`v2_3B1_synthetic_pilot.csv`](gramasetu_v2/phase3_batch_3B1/v2_3B1_synthetic_pilot.csv)) | `100` | Synthetic (`is_synthetic=TRUE`); `100/100` Gate A + `25/25` Gate M verified |
| Phase 3B-2 Deficit Cohort ([`v2_3B2_synthetic.csv`](gramasetu_v2/phase3_batch_3B2/v2_3B2_synthetic.csv)) | `316` | Synthetic (`is_synthetic=TRUE`); `316/316` Gate A + `32/32` Gate M verified |
| **Total Curated Records Ready (Unmerged)** | **`924`** | Remaining `1,076` planned across Batches `3B-3`, `3B-4`, `3B-5` |

---

## 4. Actual Training & Evaluation Status

- **Training Scripts & Configs:** **Not yet authored/committed** in this repository (`0` training notebooks, YAML configs, or LoRA scripts exist locally).
- **Baseline Evaluation (`Qwen3.5-2B` zero-shot):** **Not yet executed.**
- **Fine-Tuned Evaluation (`Qwen3.5-2B + LoRA`):** **Not yet executed.**
- **Planned Evaluation Protocol (Post-V2 Merge):** Held-out scenario comparison of base `Qwen3.5-2B` vs LoRA-adapted model across Karnataka constraint adherence, multi-step arithmetic accuracy, safety-boundary refusals (negative ROI and hazardous chemical queries), and non-hallucination rates.

---

## 5. Known Limitations & Ethical Safeguards

1. **Unverified Prototype:** No fine-tuned model weights exist yet; even after training, all rates, tariffs, and mandi prices remain illustrative scenario premises unless connected to authoritative APIs.
2. **Language Gap:** Current V1/V2 corpus curation is in English (incorporating localized Kannada/Karnataka terms such as *dharmakanta*, *korai*, *kambli*, *rasabale*, *APMC*); native Kannada/Devanagari/regional dialect fluency requires explicit multilingual evaluation.
3. **Strict Honesty Under Uncertainty:** Training pairs avoid chain-of-thought leaks (`<think>` tags) and enforce factual reasoning summaries (`[Factual Reasoning Summary | ...]`) rather than private reasoning traces.
