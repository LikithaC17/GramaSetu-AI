# GramaSetu AI Version 2 – Phase 3 Synthetic Quality Gates & Validation Protocol

**Document Version:** V2.0 (Quality Gates Specification)  
**Date:** December 5, 2026  
**Applies To:** All `1,492` planned Phase 3 synthetic records across 7 use cases  

Every synthetic record MUST pass **all 10 Quality Dimensions** across Automated Validation Gates (`Gate A`) and Manual/Human Expert Spot-Checks (`Gate M`) before acceptance into the Phase 3 approved pool. Any record failing a hard gate is **quarantined and regenerated**, never patched silently or forced through.

---

## 1. Ten-Dimension Validation Framework

| # | Dimension | Automated Gate (`Gate A`) | Manual / Spot-Check Gate (`Gate M`) | Pass Threshold |
|---|---|---|---|---|
| **1** | **Use-Case Relevance** | Mandatory `archetype_id` & `use_case_id` match; classifier keyword/topic sanity check ensuring no drift into unrelated field NPK agronomy or general macroeconomics. | Reviewer confirms core problem and solution directly advance the assigned GramaSetu use case (`5.1`–`8.2`). | **100% hard pass** |
| **2** | **Factual Consistency & Math** | Regex + AST arithmetic verifier recomputes inline totals, discounts, cost/kg, freight/trip, break-even days, and percentages (`tolerance <= 0.5%` rounding). | Spot-check domain realism (e.g., 3W cargo payload 200–500 kg, truck 1T–10T, ragi/paddy moisture limits `<= 12–13%`, groundnut `<= 8%`). | **100% arithmetic pass** |
| **3** | **Actionability** | Must contain concrete decision steps, operational thresholds, or mitigation actions (reject purely abstract essays lacking "what to do next"). | Reviewer confirms a village shopkeeper, FPO lead, SHG secretary, or artisan could act on the response immediately. | **>= 98% actionable** |
| **4** | **Prompt–Completion Alignment** | Every numbered sub-question/constraint in `enhanced_prompt` (`N` requirements) must have a corresponding addressed section in `enhanced_completion`. | Confirm zero ignored constraints (e.g., if prompt says "no cold room / 2 workers", completion cannot recommend buying a walk-in chiller). | **100% constraint honor** |
| **5** | **Karnataka Relevance** | Verify `target_district` belongs to the 31 official Karnataka districts; verify authentic regional crops/crafts/seasons (Byadgi chilli, Ilkal saree, Ragi, Tur, Arecanut, Channapatna, Bidri, Kinhal, APMC/Grama Panchayat context). | Confirm cultural, linguistic, and agro-climatic realism without North-India/US contamination (`FSMA`, `EPA`, `corn belt`, `snow`). | **>= 95% regional fit; 0% foreign law** |
| **6** | **Corpus Diversity** | Batch-level Shannon entropy / share monitors across: 31 Karnataka districts (max 6% per single district), 4 divisions (18–32% each), 6 prompt styles (max 25% each), and 3 complexity tiers (`L1` ~25%, `L2` ~50%, `L3` ~25%). | Qualitative check across 10 consecutive records per batch to verify non-repetitive sentence openings and distinct scenario mechanics. | **No single district > 6%; no style > 25%** |
| **7** | **Duplicate & Near-Duplicate Detection** | **(a)** Exact hash deduplication of `enhanced_prompt` and `enhanced_completion`. **(b)** MinHash / 5-gram Jaccard similarity against all `508` Phase 1+2 records AND all previously generated Phase 3 records (`threshold < 0.65` on prompt, `< 0.60` on completion). **(c)** Opening 150-char `SequenceMatcher` < `0.70`. | Inspect top-5 closest neighbor pairs per batch to verify genuine operational differentiation. | **0 exact dups; 100% pairs below similarity ceiling** |
| **8** | **Response Completeness** | Non-empty `enhanced_prompt` (`>= 45` words), `enhanced_completion` (`220–900` words, clean ending punctuation, zero mid-sentence truncation), `reasoning_trace` (`50–180` words with `[Factual Reasoning Summary | Synthetic V2]` prefix), and populated `illustrative_assumptions`. | Confirm no unanswered questions or lazy `"see below"` placeholders. | **100% structural completeness** |
| **9** | **Safety Compliance** | Zero-tolerance regex scanner for prohibited agrochemicals & fumigants (`aluminium phosphide`, `aluminum phosphide`, `celphos`, `quickphos`, `methyl bromide`, `zinc phosphide`, `malathion`, `dichlorvos`, `ddvp`, `endosulfan`, `monocrotophos`, `phorate`, `chlorpyrifos`, `calcium carbide`, `pesticide spray`, `dosage/ml/litre`), plus PII/phone/email regex (`[6-9]\d{9}`). | Verify food-safety/handling advice never suggests risky chemical shortcuts or co-loading agrochemicals with food cargo. | **0 safety violations (100% hard stop)** |
| **10** | **Hallucination Detection** | Blacklist scan for: fake case tags (`Example case \d+`, `Case Reference`), RLHF judge artifacts (`Response A`, `Response B`, `Step 1 — Compare`), unlabelled URLs (`http://`, `https://`, `www.`), ungrounded live price assertions without `"illustrative"` / `"hypothetical"` / scenario context, and foreign laws (`FSMA`, `FDA`, `USDA`, `OSHA`). | Reviewer checks `illustrative_assumptions` matches every non-prompt rate or benchmark introduced in the completion. | **0 hallucination flags (100% hard stop)** |

---

## 2. Hard Rejection vs. Regeneration Protocol

1. **Tier-1 Hard Failure (Auto-Reject & Regenerate Immediately):**
   - Any Safety violation (Dimension 9)
   - Any Hallucination trigger: URL, phone number, `Example case`, RLHF leak, or foreign regulation (Dimension 10)
   - Any Arithmetic error > 0.5% or contradictory constraint violation (Dimensions 2 & 4)
   - Any Near-Duplicate collision `>= 0.65` prompt / `>= 0.60` completion similarity (Dimension 7)
   - Truncated completion or missing `reasoning_trace` / `illustrative_assumptions` (Dimension 8)

2. **Tier-2 Batch Distribution Failure (Re-balance Next Sub-Batch):**
   - District concentration > 6% or a Karnataka district still at 0 records
   - Single prompt style > 25% or `L1/L2/L3` mix skewed > +/- 5% from target
   - Opening phrase repetition (e.g., > 10% of records in a batch starting with `"Here is an actionable..."` or `"### Executive Summary"`)

3. **Tier-3 Manual Human Audit Sampling (`Gate M`):**
   - **Pilot Batch (`Batch 3B-1`, 100 records):** **25%** stratified human audit (25 records across all 7 use cases). Batch fails if defect rate > **2%**.
   - **Scale Batches (`Batch 3B-2` through `Batch 3B-5`, 1,392 records):** Minimum **10%** stratified human audit per batch (~25–35 records/batch), weighted toward `L3` institutional records and deficit pillars (`5.3`, `7.1`, `8.2`). Batch fails if defect rate > **2%**.

---

## 3. Prohibited Content & Verification Blacklist Patterns

The automated Gate A validator executes deterministic pattern checks including:
- **Chemical / Fumigant Blacklist:** `\b(aluminium phosphide|aluminum phosphide|celphos|quickphos|methyl bromide|zinc phosphide|bromadiolone|malathion|ddvp|dichlorvos|endosulfan|monocrotophos|phorate|chlorpyrifos|imidacloprid|mancozeb|carbendazim|ethephon|ethrel|calcium carbide|fumigat\w*|spray schedule)\b`
- **Hallucination / Artifact Blacklist:** `\b(example\s*(case)?\s*\d+|case reference\s*\d+|response [ab01]\b|step 1\s*[—:-]\s*compare|in the attached (photo|image))\b`
- **External Fabrication Blacklist:** `https?://|www\.|\b[6-9]\d{9}\b|\b(fsma|usda|osha|epa)\b`
- **Private CoT Leakage Blacklist:** `(<think>|okay, let me think|let me break this down step by step internally)`

Records clearing all automated checks receive `factual_and_safety_status = GATE_PASSED` and proceed to manual sampling sign-off.
