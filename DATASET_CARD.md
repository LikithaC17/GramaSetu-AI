# Dataset Card: GramaSetu AI Rural Commerce Dataset (V1 Audit & V2 Curated Pool)

**Project:** GramaSetu AI — Complete Rural Commerce Ecosystem  
**Target Scale:** `2,000` curated instruction records (`924` verified on disk as of Phase 3B-2; `1,076` remaining in unstarted Batches `3B-3`–`3B-5`)  
**Geography:** Rural India, focused across Karnataka's `4` administrative divisions (`Bengaluru`, `Mysuru`, `Belagavi`, `Kalaburagi`) and `31` districts  
**Publication Status:** **Local Workspace Only** (Not yet uploaded to Hugging Face Hub or Kaggle)

---

## 1. Dataset Evolution & Version Inventory

| Dataset Version / Split | File Path | Rows | Schema Columns | Provenance & Status |
|---|---|---:|---:|---|
| **V1 Raw Source** | `gramasetu_rural_commerce (augmented) (1).csv` *(preserved locally; excluded via `.gitignore`)* | `19,929` | `5` core cols | Immutable source (`SHA-256: 42c8cb8c...888cf9a`) |
| **V1 Audit Clean Subset** | `gramasetu_audit_output/cleaned_gramasetu_dataset.csv` *(preserved locally; excluded via `.gitignore`)* | `419` | `5` core cols | Initial V1 `RELEVANT` filter (`2.10%` of V1) |
| **V2 Phase 1 Cleaned** | [`gramasetu_v2/v2_phase1_cleaned.csv`](gramasetu_v2/v2_phase1_cleaned.csv) | `406` | `11` cols (6 meta + 5 core) | Verified clean V1 baseline (`13` quarantined; `78` trace backfills) |
| **V2 Phase 2 Tier-1 Approved** | [`gramasetu_v2/v2_phase2_approved.csv`](gramasetu_v2/v2_phase2_approved.csv) | `102` | `13` cols (8 meta + 5 core) | Approved out of `625` `needs_review` candidates (`16.3%`) |
| **V2 Phase 3B-1 Pilot** | [`gramasetu_v2/phase3_batch_3B1/v2_3B1_synthetic_pilot.csv`](gramasetu_v2/phase3_batch_3B1/v2_3B1_synthetic_pilot.csv) | `100` | `5` core cols | Synthetic (`BATCH_3B1_PILOT_100`), separate provenance CSV |
| **V2 Phase 3B-2 Batch** | [`gramasetu_v2/phase3_batch_3B2/v2_3B2_synthetic.csv`](gramasetu_v2/phase3_batch_3B2/v2_3B2_synthetic.csv) | `316` | `5` core cols | Synthetic (`BATCH_3B2_MAIN_316`), separate provenance CSV |
| **Canonical `924` Adaption Bundle & Splits** | [`gramasetu_v2/adaption_bundle/bundle_manifest.json`](gramasetu_v2/adaption_bundle/bundle_manifest.json) | `924` (`739/92/93`) | `19` cols / SFT JSONL | Zero-leakage stratified `train`, `validation`, `test_heldout` exports |
| **V2 Phase 3A Pre-Blueprint Pilot** *(Superseded)* | `gramasetu_v2/phase3_pilot/v2_phase3a_synthetic_pilot.csv` *(preserved locally; excluded via `.gitignore`)* | `100` | `13` cols | Preserved exploratory pilot prior to `1,492`-record Phase 3B schema lock; **excluded** from canonical V2 pool |

**Core Five-Column Schema:**  
`original_prompt`, `original_completion`, `enhanced_prompt`, `enhanced_completion`, `reasoning_trace`.

> **Phase 2 Count & Allocation Reconciliation:** An early provisional roadmap ([`v2_allocation_matrix.csv`](gramasetu_v2/v2_allocation_matrix.csv)) projected `400` Tier-1 approvals (`1,194` synthetic). Actual canonical validation in [`v2_phase2_approved.csv`](gramasetu_v2/v2_phase2_approved.csv) and [`v2_phase2_validation.txt`](gramasetu_v2/v2_phase2_validation.txt) approved **`102`** of `625` candidates (`477` rejected, `15` reserved, `31` requiring expert verification), increasing the Phase 3 synthetic plan to `1,492` (`406 + 102 + 1,492 = 2,000`). The current verified curated pool on disk is **`924` records** (`406 + 102 + 100 + 316`).

---

## 2. Use-Case Progress Toward the `2,000`-Record Target

| Use Case ID & Name | Phase 1 Clean | Phase 2 Tier-1 | Batch 3B-1 | Batch 3B-2 | **Verified on Disk** | **Final V2 Target** | Remaining Planned (`3B-3`–`3B-5`) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `5.1` Kirana Inventory Management | 124 | 0 | 15 | 0 | **139** | 400 | 261 (`3B-3`: 150, `3B-5`: 111) |
| `5.2` Group Buying & Bulk Purchases | 174 | 18 | 15 | 0 | **207** | 500 | 293 (`3B-4`: 180, `3B-5`: 113) |
| `5.3` Affordable Transportation & Freight | 15 | 41 | 20 | 124 | **200** | 300 | 100 (`3B-4`: 100) |
| `6.1` Farmer Market Access | 37 | 41 | 10 | 0 | **88** | 300 | 212 (`3B-5`: 212) |
| `7.1` Artisan Market Access | 11 | 1 | 20 | 108 | **140** | 200 | 60 (`3B-4`: 60) |
| `8.1` Women's SHG Management | 39 | 1 | 10 | 0 | **50** | 200 | 150 (`3B-3`: 150) |
| `8.2` Rural Youth Employment | 6 | 0 | 10 | 84 | **100** | 100 | **0 (Complete)** |
| **TOTAL** | **406** | **102** | **100** | **316** | **924** | **2,000** | **1,076 (Not Yet Generated)** |

---

## 3. Provenance & Quality Control Architecture

1. **Strict Lineage Isolation:**
   - Natural/audited V1/Phase 2 records keep `original_row_index` and explicit origin labels (`v2_phase1_cleaned.csv`, `v2_phase2_approved.csv`).
   - All Phase 3B synthetic records preserve the clean 5-column training format while linking every row via `record_id` (`GS-V2-3B1-001..100`, `GS-V2-3B2-001..316`) and **SHA-256 digests** of `enhanced_prompt` and `enhanced_completion` to companion manifests ([`v2_3B1_provenance.csv`](gramasetu_v2/phase3_batch_3B1/v2_3B1_provenance.csv), [`v2_3B2_provenance.csv`](gramasetu_v2/phase3_batch_3B2/v2_3B2_provenance.csv)) marked `is_synthetic = TRUE`.
2. **Gate A Automated Validation (`100%` Hard Pass Required):**
   - Length gates (`enhanced_prompt >= 45` words, `enhanced_completion` `220–900` words, `reasoning_trace` `50–180` words + required factual prefix).
   - Zero-tolerance regex blacklists for restricted chemicals/fumigants (`aluminium phosphide`, `celphos`, `methyl bromide`, `malathion`, `chlorpyrifos`, `pesticide`, `insecticide`, `fungicide`), synthetic URLs (`http://`, `www.`), 10-digit phone numbers, private CoT leaks (`<think>`), RLHF leaks, and foreign laws (`GDPR`, `OSHA`, `FDA`, `USDA`).
   - Official 31-district/4-division Karnataka verification and `archetype_id` consistency.
   - Cross-corpus 5-gram Jaccard (`< 0.65` prompt, `< 0.60` completion) and 150-char opening `SequenceMatcher` (`< 0.70`) deduplication against all upstream records + intra-batch.
3. **Gate M Stratified Manual Audit (`<= 2.0%` Major Defect Ceiling):**
   - **Batch 3B-1:** `25 / 100` (`25%`) audited; `0` critical/major defects; `3` minor defects remediated and re-verified (`25/25 PASS`).
   - **Batch 3B-2:** `32 / 316` (`10.1%`) audited (`12` in `5.3`, `11` in `7.1`, `9` in `8.2`); `0` critical/major defects; `1` minor arithmetic clarity item (`GS-V2-3B2-094`) remediated and re-verified (`32/32 PASS`).

---

## 4. Disclaimers & Known Limitations

- **Unmerged State:** Phase 1, Phase 2, Batch 3B-1, and Batch 3B-2 remain unmerged pending completion of Batches `3B-3`, `3B-4`, and `3B-5` (`1,076` records).
- **Illustrative Numerical Assumptions:** Prices, transport tariffs, and yield savings in synthetic rows are scenario premises labeled as illustrative and are **not** real-time market quotes.
- **Quarantined Splits Excluded:** `16,704` V1 mismatches, `13` Phase 1 rejects, and `523` Phase 2 non-approved records (`477` rejected, `15` reserved, `31` expert-review escalations) are strictly excluded from training pools.
