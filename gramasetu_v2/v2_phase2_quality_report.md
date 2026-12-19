# GramaSetu AI Version 2 – Phase 2 Tier 1 Candidate Validation Report

**Execution Date:** 2026-12-05 19:17:09  
**Scope:** Independent validation of all 625 Tier 1 candidates in `needs_review_records.csv`  
**Stopping Gate:** Phase 2 complete. Halted awaiting user review (no synthetic generation, merging, or fine-tuning performed).  

---

## 1. Executive Summary

All **625 Tier 1 candidate records** (`470` Post-Harvest Storage, `67` Mandi Price Discovery, `88` FPO & Cooperative Collective Action) from `gramasetu_audit_output/needs_review_records.csv` were individually inspected across complete prompts, completions, factual claims, Karnataka/Indian geographical relevance, duplicates, hallucinations, and chemical/regulatory safety.

**Key Finding:** The provisional allocation roadmap assumed `400` of the `625` candidates (`75` in 5.2, `110` in 5.3, `215` in 6.1) would qualify. Rigorous row-level inspection shows that **only 102 records (16.3%) legitimately qualify** for `APPROVED_FOR_V2`, while **477 records (76.3%) must be rejected** due to out-of-scope domains (e.g., U.S. housing, stock trading, RBI G-Sec bonds, field NPK agronomy), hallucinated `Example case XXXX` / fake `case photo` templates, broken prompts, or RLHF judge comparison leaks. Zero unsuitable records were rewritten or forced through to meet planned targets.

| Classification | Record Count | Percentage | Audit Outcome |
|---|---:|---:|---|
| **APPROVED_FOR_V2** | **102** | **16.3%** | Factual, complete, non-chemical, directly aligned with GramaSetu AI use cases. |
| **REJECTED** | **477** | **76.3%** | Out-of-scope, `Example case` hallucinations, off-topic/foreign content, RLHF leaks, or broken prompts. |
| **RESERVED_FOR_FUTURE_REVIEW** | **15** | **2.4%** | Valid records held back due to non-Karnataka state localization, US FSMA citation, <180w brevity, or secondary central schemes. |
| **REQUIRES_EXPERT_VERIFICATION** | **31** | **5.0%** | Chemical spray/pesticide advisories, grain fumigation queries (`Aluminum Phosphide`), and complex SEBI/RBI securitization models. |
| **TOTAL ACCOUNTED FOR** | **625** | **100.0%** | **All 625 unique `original_row_index` records reconciled once.** |

---

## 2. Defect & Rejection Analysis (477 Rejected Records)

| Rejection Category | Count | Examples & Diagnostic Findings |
|---|---:|---|
| **Example-Case Template Hallucination / Boilerplate** | **258** | Identified across prompt+completion inspection. |
| **Pure Field Agronomy / Soil / Irrigation Outside 7 Use Cases** | **123** | Identified across prompt+completion inspection. |
| **Off-Topic / Non-India / Foreign Finance / Tech / General Chat** | **72** | Identified across prompt+completion inspection. |
| **Synthetic Persona / Roleplay Noise** | **12** | Identified across prompt+completion inspection. |
| **Broken / Missing-Context / Placeholder Failure** | **7** | Identified across prompt+completion inspection. |
| **RLHF Evaluation Comparison Leak** | **3** | Identified across prompt+completion inspection. |
| **Duplicate Jharkhand Prompt Variation** | **2** | Identified across prompt+completion inspection. |
| **Total Rejected** | **477** | |

Notable severe defects caught during inspection:
- **RLHF Evaluator Comparison Leaks (3 records):** `row_index` `7433` (`Step 1 — Compare`), `13028` (Mandya tomato prompt answered with `Both Response A and Response B provide clear, well-structured introductions to industrial agriculture`), and `17989` (`Response 0`).
- **Synthetic `Example case XXXX` Hallucinations:** Prompts tagged with `photo | 2024` or `infographic | 2024` caused completions to invent fake `Case Reference 17664`, fabricate `visual reference provided in the case photo`, or return `'Example 3705' does not correspond to any recognized agricultural practice`.
- **Non-India / Off-Topic Leakage:** U.S. housing shortage (`185`), stock-market trading threads (`1075, 1809, 2784, 4473, 9236`), corporate equity/bonds (`4129, 9051, 10673, 12234, 14309`), Nigerian GEEP/FarmerMoni loans (`5017, 5156`), zombie apocalypse (`1786`), cloud GPU pricing (`9549`), and coin care (`9782`).
- **Pure Field Agronomy Outside 7 Use Cases:** Soil NPK test diagnostics (`84, 136, 15395`), sugarcane/cotton irrigation logs (`3845, 4931, 8625, 11425, 12420, 16367, 16893, 17619`), and non-Karnataka crop cultivation guides (`Bihar beetroot`, `Assam squash`, `Odisha millet`, `Bijapur papaya varieties 2003`, `Chamarajanagar banana nutrients 16918`).

---

## 3. Approved Records Comparison vs. Planned Allocations

| Use Case ID & Name | Planned Tier 1 | Actual Approved | Variance | Notes |
|---|---:|---:|---:|---|
| **5.1 Kirana inventory management** | 0 | **0** | +0 | None in Tier 1 pool |
| **5.2 Group buying and bulk purchases** | 75 | **18** | -57 | Includes bulk input buying + Karnataka tractor Consorcio |
| **5.3 Affordable transportation and freight** | 110 | **41** | -69 | Includes smallholder freight/packhouse + rural transit scenarios |
| **6.1 Farmer market access** | 215 | **41** | -174 | Includes collective market sales + farm-gate preservation + CPF/KCC |
| **7.1 Artisan market access** | 0 | **1** | +1 | Weaver wool-to-cotton pivot (3816) |
| **8.1 Women's SHG management and fulfilment** | 0 | **1** | +1 | Karnataka SHG soap oil bulk buy (4853) |
| **8.2 Rural youth employment** | 0 | **0** | +0 | None in Tier 1 pool |
| **TOTAL APPROVED TIER 1** | **400** | **102** | **-298** | Strict zero-fabrication quality gate enforced |

---

## 4. Revised Synthetic Augmentation Requirements for Phase 3

Because **102** verified Tier 1 records passed (instead of the assumed `400`), the revised Phase 3 synthetic generation requirement to achieve the approved **2,000-record** Version 2 corpus is:

$$\text{Revised Synthetic Required} = 2,000 - \text{Phase 1 Baseline (406)} - \text{Actual Tier 1 Approved (102)} = \mathbf{1492\text{ records}}$$

| Use Case | (A) V2 Target | (B) Phase 1 Baseline | (C) Actual Tier 1 | (D) Planned Synthetic | **(E) Revised Synthetic** | Change |
|---|---:|---:|---:|---:|---:|---:|
| **5.1 Kirana inventory management** | 400 | 124 | 0 | 276 | **276** | +0 |
| **5.2 Group buying and bulk purchases** | 500 | 174 | 18 | 251 | **308** | +57 |
| **5.3 Affordable transportation and freight** | 300 | 15 | 41 | 175 | **244** | +69 |
| **6.1 Farmer market access** | 300 | 37 | 41 | 48 | **222** | +174 |
| **7.1 Artisan market access** | 200 | 11 | 1 | 189 | **188** | -1 |
| **8.1 Women's SHG management and fulfilment** | 200 | 39 | 1 | 161 | **160** | -1 |
| **8.2 Rural youth employment** | 100 | 6 | 0 | 94 | **94** | +0 |
| **TOTALS** | **2,000** | **406** | **102** | **1,194** | **1492** | **+298** |

---

## 5. Deliverables & Immutability Verification

All Phase 2 artifacts have been written in `gramasetu_v2/`:
- `v2_phase2_tier1_validation.csv` (625 rows)
- `v2_phase2_approved.csv` (102 rows)
- `v2_phase2_rejected.csv` (477 rows)
- `v2_phase2_reserved.csv` (15 rows)
- `v2_phase2_expert_review.csv` (31 rows)
- `v2_phase2_validation.txt`
- `v2_phase2_quality_report.md`

**Source Dataset SHA-256:** `42c8cb8cd9216fabff362349f050ef534686b6878b96f7f0c35e1812a888cf9a` (Verified Unmodified)  
**Phase 1 & Allocation Baseline Files:** All SHA-256 hashes verified unchanged.

> **STOPPING GATE IN EFFECT:** Phase 2 is complete. Development is paused awaiting user review of the revised synthetic targets (`1,492` records) before any Phase 3 synthetic generation or merging begins.
