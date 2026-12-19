# GramaSetu AI Version 2 – Phase 3 Synthetic Generation Execution Plan

**Document Version:** V2.0 (Staged Batch Execution Plan)  
**Date:** December 5, 2026  
**Total Planned Synthetic Volume:** `1,492` records  
**Current Gate Status:** Blueprint Stage Only — Generation Not Yet Started  

---

## 1. Guiding Operational Principles

1. **Strict Immutability:** Phase 1 (`406` records in `v2_phase1_cleaned.csv`) and Phase 2 (`102` records in `v2_phase2_approved.csv`) remain read-only and SHA-256 locked throughout Phase 3.
2. **Gate-Before-Scale:** Never generate all 1,492 records in a single unverified dump. Scale progressively in **5 staged batches** with explicit quality stop-gates between batches.
3. **Priority on Deficit Pillars:** Deficit pillars (`5.3 Transportation`, `7.1 Artisan Market Access`, `8.2 Rural Youth Employment`) receive early validation in Batch 3B-1 and Batch 3B-2 so structural quality issues are resolved before bulk completion.
4. **Zero-Merge Rule During Generation:** Synthetic batches are stored separately (`gramasetu_v2/phase3_batches/`) and validated independently before any final 2,000-record merge is authorized.

---

## 2. Proposed Batch Schedule (`1,492` Records Total)

| Batch ID | Scope & Focus | 5.1 | 5.2 | 5.3 | 6.1 | 7.1 | 8.1 | 8.2 | Batch Total | Cumulative |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **Batch 3B-1** | **Controlled Calibration Pilot** *(All 7 use cases, all 4 divisions)* | 15 | 15 | 20 | 10 | 20 | 10 | 10 | **100** | 100 |
| **Batch 3B-2** | **Deficit Pillars Scale-Up (Part A)** *(5.3 Transport, 7.1 Artisan, 8.2 Youth)* | 0 | 0 | 124 | 0 | 108 | 0 | 84 | **316** | 416 |
| **Batch 3B-3** | **Rural Retail & SHG Fulfillment** *(5.1 Kirana + 8.1 Women's SHGs)* | 150 | 0 | 0 | 0 | 0 | 150 | 0 | **300** | 716 |
| **Batch 3B-4** | **Collective Procurement & Deficit Completion** *(5.2 Group Buying + remaining 5.3 & 7.1)* | 0 | 180 | 100 | 0 | 60 | 0 | 0 | **340** | 1,056 |
| **Batch 3B-5** | **Market Access, Remaining Core & Diversity Rebalancing** *(Remaining 5.1, 5.2, 6.1 + cross-corpus audit)* | 111 | 113 | 0 | 212 | 0 | 0 | 0 | **436** | **1,492** |
| **TOTAL** | **All Phase 3 Synthetic Batches** | **276** | **308** | **244** | **222** | **188** | **160** | **94** | **1,492** | **1,492** |

### Mathematical Verification of Batch Matrix
- **5.1 Kirana Inventory:** `15 + 0 + 150 + 0 + 111 = 276` (Matches Target `276`)
- **5.2 Group Buying:** `15 + 0 + 0 + 180 + 113 = 308` (Matches Target `308`)
- **5.3 Transportation:** `20 + 124 + 0 + 100 + 0 = 244` (Matches Target `244`)
- **6.1 Farmer Market Access:** `10 + 0 + 0 + 0 + 212 = 222` (Matches Target `222`)
- **7.1 Artisan Market Access:** `20 + 108 + 0 + 60 + 0 = 188` (Matches Target `188`)
- **8.1 Women's SHG Management:** `10 + 0 + 150 + 0 + 0 = 160` (Matches Target `160`)
- **8.2 Rural Youth Employment:** `10 + 84 + 0 + 0 + 0 = 94` (Matches Target `94`)
- **Grand Total:** `100 + 316 + 300 + 340 + 436 = 1,492` (Matches Target `1,492`)

---

## 3. Per-Batch Evaluation Thresholds & Go/No-Go Criteria

Every batch MUST clear the following quantitative thresholds before the next batch may begin:

| Metric | Batch 3B-1 (Pilot `100`) | Batches 3B-2 to 3B-5 (`1,392`) | Action on Failure |
|---|---|---|---|
| **Automated Gate A Pass Rate** | **100%** (0 safety, 0 URL, 0 CoT, 0 math errors) | **100%** (all rejected items regenerated before batch close) | Block batch; regenerate defective records |
| **Cross-Corpus Near-Duplicate Rate** *(vs 508 P1+P2 & prior P3)* | **0%** (`max Jaccard < 0.65` prompt / `< 0.60` completion) | **0%** (`max Jaccard < 0.65` prompt / `< 0.60` completion) | Regenerate colliding records with unused archetypes |
| **District Concentration Ceiling** | `<= 6%` per district (`<= 6` records); `>= 22` districts covered | `<= 5%` per district globally (`<= 75` across 1,492); all 31 Karnataka districts represented | Re-weight remaining district quota in next batch |
| **Prompt Style Balance** | Each of 6 styles between `10%` and `25%` | Each of 6 styles between `12%` and `25%` | Re-allocate style tags in next batch |
| **Negative / Edge-Case Share** | `>= 15%` (`>= 15` records) | `>= 15%` globally (`>= 224` records) | Inject negative-ROI scenarios in next batch |
| **Manual Human Spot-Check (`Gate M`)** | **25%** (`25` records reviewed); error rate `<= 2%` | **10%** (~`30–44` records/batch reviewed); error rate `<= 2%` | Root-cause blueprint adjustment before resuming |

---

## 4. End-to-End Post-Generation Verification Workflow (Prior to Final Merge)

Once **Batch 3B-5** closes (`1,492` passing records):
1. **Cross-Dataset Reconciliation:** Confirm `406 (Phase 1) + 102 (Phase 2) + 1,492 (Phase 3) = 2,000` records with zero duplicate IDs or cross-split prompt collisions.
2. **Global Deduplication Sweep:** Verify 5-gram Jaccard similarity across all **2,000** records so no synthetic record mirrors any V1 baseline or Tier 1 record.
3. **Final Safety & Hallucination Certification:** Full-corpus scan of all 2,000 records confirming zero restricted fumigants/pesticides, zero fake URLs/phone numbers, and 100% factual reasoning traces.
4. **Provenance Audit:** Verify all 1,492 Phase 3 records carry `is_synthetic = TRUE` and `v2_provenance = synthetic_v2_phase3` in the companion manifest (`v2_phase3_synthetic_manifest.csv`) while preserving the 5 core schema columns.
5. **User Sign-Off Gate:** Present final Phase 3 completion audit before creating the merged 2,000-record training artifact or initiating any model fine-tuning.

---

> **IMPORTANT STOPPING RULE:** This blueprint completes Phase 3A planning. **Zero synthetic records** have been generated under this blueprint, **Phase 1 and Phase 2 files remain untouched**, **no datasets have been merged**, and **no fine-tuning has begun**. Development halts here awaiting user review and authorization to launch **Batch 3B-1**.
