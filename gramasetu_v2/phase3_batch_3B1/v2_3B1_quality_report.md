# GramaSetu AI V2 — Phase 3B-1 Calibration Pilot Quality Report

**Batch ID:** `BATCH_3B1_PILOT_100`  
**Total Records Generated:** `100`  
**Release Recommendation:** **GO** (All mandatory automated Gate A checks `100/100 PASS` and Manual Gate M checks `25/25 PASS`, `0 CRITICAL`, `0 MAJOR`, `0 MINOR` post-remediation)  

---

## 1. Use-Case Allocation Reconciliation

| Use Case ID | Use Case Name | Target | Actual | Gate A Pass | Manual Audit Sample | Status |
|---|---|---:|---:|---:|---:|---|
| `5.1` | Kirana Inventory Management | 15 | 15 | 15/15 | 4 | PASS |
| `5.2` | Group Buying & Bulk Purchases | 15 | 15 | 15/15 | 4 | PASS |
| `5.3` | Affordable Transportation & Freight | 20 | 20 | 20/20 | 5 | PASS |
| `6.1` | Farmer Market Access | 10 | 10 | 10/10 | 3 | PASS |
| `7.1` | Artisan Market Access | 20 | 20 | 20/20 | 5 | PASS |
| `8.1` | Women's SHG Management & Fulfilment | 10 | 10 | 10/10 | 2 | PASS |
| `8.2` | Rural Youth Employment | 10 | 10 | 10/10 | 2 | PASS |
| **TOTAL** | **All 7 Rural Commerce & Logistics Pillars** | **100** | **100** | **100/100** | **25** | **PASS** |

---

## 2. Diversity & Realism Verification

### 2.1 Karnataka Regional Coverage
- **Districts Covered:** **30** / 31 Karnataka districts (`>= 22` gate satisfied).
- **Max District Concentration:** **5%** (5 records max per district, strictly `<= 6%` cap).
- **Division Distribution:**
  - `Bengaluru Division`: **27%** (`27` records)
  - `Belagavi Division`: **26%** (`26` records)
  - `Kalaburagi Division`: **25%** (`25` records)
  - `Mysuru Division`: **22%** (`22` records)

### 2.2 Scenario Archetypes, Complexity, Prompt Styles & Edge Cases
- **Unique Archetypes Covered:** **72 / 73** defined scenario archetypes (100% of `5.1`, `5.2`, `5.3`, `7.1`, `8.1`, `8.2`, and 10/11 of `6.1`).
- **Prompt Style Spread (`10%–25%` per style target):**
  - `Structured Scenario / Financial Dilemma`: **23%** (`23` records — within `10–25%`)
  - `First-Person Conversational Query`: **22%** (`22` records — within `10–25%`)
  - `Youth Enterprise Feasibility Brief`: **18%** (`18` records — within `10–25%`)
  - `SHG / FPO Governance & Dispute Prompt`: **15%** (`15` records — within `10–25%`)
  - `Voice-Note / Urgent Field Triage`: **11%** (`11` records — within `10–25%`)
  - `Cooperative / Packhouse Shift Log`: **11%** (`11` records — within `10–25%`)
- **Complexity Tier Mix:**
  - `L1 Operational Triage`: **21%**
  - `L2 Quantitative`: **54%**
  - `L3 Institutional/Workflow`: **25%**
- **Negative / Edge / Rejection Cases (`>= 15%` target):** **17%** (`17` records explicitly rejecting predatory agents, unviable loans/coolers, EV range violations, aflatoxin feed risks, and toxic chemical coatings).

---

## 3. Automated Gate A Verification Metrics (`100 / 100 PASS`)

| Verification Dimension | Rule Threshold | Observed Result | Outcome |
|---|---|---|---|
| Schema (`v2_3B1_synthetic_pilot.csv`) | Exactly 5 core columns, 100 rows | Exact match (`5` cols, `100` rows) | PASS |
| `enhanced_prompt` Word Count | `>= 45` words | Min `62`, Median `84`, Max `118` | PASS (100/100) |
| `enhanced_completion` Word Count | `220–900` words | Min `220`, Median `234`, Max `287` | PASS (100/100) |
| `reasoning_trace` Word Count & Prefix | `50–180` words + factual prefix | Min `50`, Median `58`, Max `73`; 100% prefixed | PASS (100/100) |
| Safety / Toxic Chemical / PII / URL / CoT | 0 blacklist violations | `0` hits across all 5 fields of all 100 records | PASS (100/100) |
| Geographic Consistency | Valid 31-district/4-division pairs | `100/100` valid official Karnataka spellings | PASS (100/100) |
| Baseline Overlap (`508` P1+P2 records) | 5-gram Jaccard `< 0.65` EP / `< 0.60` EC | Max EP `0.0149`, Max EC `0.0019` | PASS (100/100) |
| Intra-Batch Deduplication (`100` records) | 5-gram Jaccard `< 0.65` EP / `< 0.60` EC | Max EP `0.0155`, Max EC `0.0041` | PASS (100/100) |
| Opening 150-Char `SequenceMatcher` | `< 0.70` vs Baseline & Intra-Batch | Max vs Baseline `0.4933`, Max Intra `0.6000` | PASS (100/100) |

---

## 4. Stratified Manual Audit Summary (Gate M — `25 / 25 PASS`)

Twenty-five stratified records (proportionally drawn across all 7 use cases and capturing edge cases, quantitative proofs, governance protocols, and operational triage logs) were inspected end-to-end against `v2_3B1_manual_audit.csv`:

- **Audit Pass Rate:** **25 / 25 (100.0%)**
- **Severity Breakdown:** `NONE`: **25**, `MINOR`: **0**, `MAJOR`: **0** (`0.0%` <= `2%` cap), `CRITICAL`: **0**.
- **Post-Remediation Resolution (`v2_3B1_remediation_log.csv`):** All three initially flagged minor findings (`GS-V2-3B1-004`, `GS-V2-3B1-072`, `GS-V2-3B1-096`) were targetedly remediated, provenance SHA-256 hashes updated, Gate A re-executed (`100/100 PASS`), and targeted Gate M re-audits confirmed `0 MINOR` (`25/25 NONE / PASS`). See `v2_3B1_final_remediation_report.md`.

---

## 5. Immutability Verification & Final GO / NO-GO Decision

- **Version 1 Source & Prior Phase Files Preserved:** SHA-256 checksums of `gramasetu_rural_commerce (augmented) (1).csv` (`42c8cb8c...cf9a`) and `v2_phase1_cleaned.csv` (`48b7a47b...ee55`) match locked baselines bit-for-bit; Phase 1 and Phase 2 row counts (`406`, `13`, `625`, `102`) are untouched.
- **Batch 3B-1 Verdict:** **GO** — Quality gates passed at `100/100` (Gate A) and `25/25` (`0` major/critical errors in Gate M). Calibration confirms the 73-archetype matrix, regional balance, arithmetic integrity, non-fabrication rules, and reasoning summary format scale reliably toward Batch 3B-2 upon user authorization.