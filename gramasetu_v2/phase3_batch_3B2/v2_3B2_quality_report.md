# GramaSetu AI V2 — Phase 3B-2 Synthetic Data Generation Quality Report

**Batch ID:** `BATCH_3B2_MAIN_316`  
**Total Records Generated:** `316`  
**Release Recommendation:** **GO** (Mandatory automated Gate A checks `316/316 PASS`, stratified manual Gate M audit `32/32 PASS` (`10.1%` sample), `0 CRITICAL`, `0 MAJOR` (`0.0% <= 2%`), `0` unresolved `MINOR` post-remediation)

---

## 1. Use-Case Allocation Reconciliation

| Use Case ID | Use Case Name | Target | Actual | Gate A Pass | Gate M Audit Sample | Sample Share | Status |
|---|---|---:|---:|---:|---:|---:|---|
| `5.3` | Affordable Transportation & Freight | 124 | 124 | 124/124 | 12 | 9.7% | PASS |
| `7.1` | Artisan Market Access | 108 | 108 | 108/108 | 11 | 10.2% | PASS |
| `8.2` | Rural Youth Employment | 84 | 84 | 84/84 | 9 | 10.7% | PASS |
| **TOTAL** | **Batch 3B-2 Authorized Cohort** | **316** | **316** | **316/316** | **32** | **10.1%** | **PASS** |

---

## 2. Diversity & Realism Verification

### 2.1 Karnataka Regional & District Coverage
- **Districts Covered:** **30** / 31 Karnataka districts (`>= 22` threshold satisfied).
- **Max District Concentration:** **11 records** (`3.48%`, strictly `<= 6.0%` cap).
- **Division Distribution:**
  - `Bengaluru Division`: **88** (`27.8%`)
  - `Mysuru Division`: **80** (`25.3%`)
  - `Belagavi Division`: **77** (`24.4%`)
  - `Kalaburagi Division`: **71** (`22.5%`)

### 2.2 Scenario Archetypes, Complexity, Prompt Styles & Edge Cases
- **Unique Scenario Archetypes Covered:** **29 / 29** across `5.3` (`11/11`), `7.1` (`10/10`), and `8.2` (`8/8`) from [v2_phase3_scenario_matrix.csv](file:///c:/Users/LIKITHA/OneDrive/Desktop/GramaSetu-AI/gramasetu_v2/v2_phase3_scenario_matrix.csv).
- **Prompt Style Spread (`10%–25%` per style rule):**
  - `Structured Scenario / Financial Dilemma`: **68** (`21.5%`)
  - `First-Person Conversational Query`: **64** (`20.3%`)
  - `Youth Enterprise Feasibility Brief`: **58** (`18.4%`)
  - `SHG / FPO Governance & Dispute Prompt`: **46** (`14.6%`)
  - `Cooperative / Packhouse Shift Log`: **42** (`13.3%`)
  - `Voice-Note / Urgent Field Triage`: **38** (`12.0%`)
- **Complexity Tier Mix:**
  - `L1 Operational Triage`: **76** (`24.1%`)
  - `L2 Quantitative`: **164** (`51.9%`)
  - `L3 Institutional/Workflow`: **76** (`24.1%`)
- **Negative / Edge / Rejection Cases (`>= 15%` rule):** **58 / 316 (`18.4%`)** covering explicit refusals against flooded canal crossings, EV battery over-limits, undocumented bypass haulage, unviable debt/genset leases, predatory craft-mela promoters, and unauthorized agro-chemical or toxic preservative recommendations.

---

## 3. Automated Gate A Verification Metrics (`316 / 316 PASS`)

| Verification Dimension | Rule Threshold | Observed Result | Outcome |
|---|---|---|---|
| Schema (`v2_3B2_synthetic.csv`) | Exactly 5 core columns, 316 rows | `5` core columns, `316` rows; SHA-256 synced to provenance | PASS |
| `enhanced_prompt` Word Count | `>= 45` words | Min `58`, Median `76`, Max `104` | PASS (316/316) |
| `enhanced_completion` Word Count | `220–900` words | Min `220`, Median `234`, Max `271` | PASS (316/316) |
| `reasoning_trace` Word Count & Prefix | `50–180` words + factual prefix | Min `50`, Median `57`, Max `75`; `100%` prefixed | PASS (316/316) |
| Safety / Chemical / PII / URL / CoT | `0` blacklist hits across all 5 fields | `0` violations across `316 × 5` fields | PASS (316/316) |
| Punctuation & Quote Balance | Balanced double quotes, proper endings | `0` unbalanced quotes or terminal errors | PASS (316/316) |
| Geography & Archetype Integrity | Valid district-division & UC-archetype map | `316/316` exact Karnataka district/division and archetype matches | PASS (316/316) |

---

## 4. Deduplication & Similarity Evaluation (`608` Prior + `316` Intra-Batch)

Batch 3B-2 was checked programmatically against all **608** approved upstream records (`406` Phase 1 cleaned + `102` Phase 2 approved + `100` Batch 3B-1 pilot) as well as intra-batch across all **316** records:
- **Max 5-gram Jaccard vs Prior 608:** `enhanced_prompt` = **0.0455** (`< 0.65` limit), `enhanced_completion` = **0.0116** (`< 0.60` limit) -> **PASS**
- **Max 5-gram Jaccard Intra-Batch (316):** `enhanced_prompt` = **0.0307** (`< 0.65` limit), `enhanced_completion` = **0.0390** (`< 0.60` limit) -> **PASS**
- **Max 150-char Opening `SequenceMatcher`:** vs Prior 608 = **0.6867** (`< 0.70` limit), Intra-Batch = **0.6467** (`< 0.70` limit) -> **PASS**

---

## 5. Pre-Freeze Remediation & Manual Gate M Audit Trail (`32 / 32 PASS`)

All defects encountered during validation and manual review were transparently logged in `v2_3B2_remediation_log.csv` (`45` total entries):
1. **Pre-Freeze Gate A Word-Count Remediations (`44` rows):** Initial automated validation passed `272 / 316` records (`0` dedup, blacklist, quote, or geography failures; `44` short `enhanced_completion` or `reasoning_trace` counts). All `44` were expanded with domain-consistent operational/safety checks (maintaining unchanged scenario numbers) and verified `316 / 316 PASS`.
2. **Stratified 10.1% Manual Gate M Audit (`32` rows: `12` from `5.3`, `11` from `7.1`, `9` from `8.2`):**
   - **Critical Defects:** `0 / 32` (`0.0%`)
   - **Major Defects:** `0 / 32` (`0.0%`, strictly `<= 2.0%` gate)
   - **Minor Findings Found & Remediated (`1 / 32`):** `GS-V2-3B2-094` (`Devanahalli dairy route`) initially cited `Rs 150/day` wet-jute wrap upkeep in `original_completion` while deducting `Rs 200/day` (`wraps + hot-wash fuel`) in `enhanced_completion` without itemizing the `Rs 50/day` hot-wash fuel/soda split. Itemized explicitly across both fields (`Rs 2,100 gross / Rs 1,900 net`), updated hashes, logged as row 45 in `v2_3B2_remediation_log.csv`, and re-verified via Gate A (`316/316 PASS`).
   - **Post-Remediation Manual Status:** **32 / 32 PASS (`0` unresolved defects)**.

---

## 6. Upstream Immutability & Stopping Gate

All **10** protected Version 1 source, Phase 1, Phase 2, and Batch 3B-1 artifacts matched their pre-Batch 3B-2 SHA-256 digests bit-for-bit (`see v2_3B2_validation.txt`). **Batch 3B-3 generation, final V2 merging, and Qwen3.5-2B fine-tuning were NOT started**, honoring the stopping gate.

### Recommendation: **GO** for Batch 3B-2 Acceptance (pending user authorization to proceed to Batch 3B-3).
