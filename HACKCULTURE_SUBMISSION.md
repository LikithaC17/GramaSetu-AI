# HackCulture / Adaptive Intelligence Challenge — Final Submission Text (GramaSetu AI V2)

All fields below use strictly verified results as of **2026-12-19** (`924` canonical curated records on disk; V2 model training not yet completed).

---

### 1. Project Title
**GramaSetu AI V2 — Domain-Curated Intelligence for Rural Commerce and Logistics**

### 2. Problem Statement
Rural micro-enterprises across India—kirana shops, smallholder farmers, artisan clusters, women's self-help groups (SHGs), local transporters, and rural youth—lose margin to fragmented wholesale purchasing, idle return freight, monsoon post-harvest spoilage, predatory intermediaries, and informal cash leakage. Meanwhile, public "augmented" rural-commerce datasets fail catastrophically when used uncleaned: an exhaustive audit of our 19,929-record Version 1 corpus revealed **97.90% contamination** (`16,704` foreign/unrelated/corrupted mismatches and `2,806` uncertain agronomic items), leaving only `419` raw relevant records—of which `13` still carried latent defects.

### 3. Proposed Solution
GramaSetu AI V2 delivers a strictly audited, provenance-tracked, Karnataka-grounded **rural commerce and logistics corpus** (`924` canonical curated records verified to date out of a `2,000`-record V2 roadmap) paired with a prepared zero-leakage **`Qwen3.5-2B` LoRA** adaptation pipeline covering seven rural livelihood pillars:
1. **5.1 Kirana Inventory Management** (`139 / 400` curated)
2. **5.2 Group Buying & Bulk Purchases** *(Primary Theme Anchor, `207 / 500` curated)*
3. **5.3 Affordable Transportation & Freight** (`200 / 300` curated)
4. **6.1 Farmer Market Access** (`88 / 300` curated)
5. **7.1 Artisan Market Access** (`140 / 200` curated)
6. **8.1 Women's SHG Management & Fulfilment** (`50 / 200` curated)
7. **8.2 Rural Youth Employment** (`100 / 100` curated — milestone complete)

### 4. Innovation and Uniqueness
- **Evidence-Gated Rejection Over Quota Filling:** In Phase 2, instead of forcing `400` questionable Tier-1 records through, only **`102` (`16.3%`)** of `625` candidates passed inspection (`477` rejected, `15` reserved, `31` escalated for expert verification).
- **6-Axis Anti-Templating & Negative-ROI Realism (`>= 15%` Edge Cases):** Phase 3B synthetic scenarios span `73` non-overlapping archetypes, `30 / 31` Karnataka districts across all `4` divisions, `6` field communication voices, and `18.0%` (`75 / 416`) explicit rejection scenarios—training models to say **no** to predatory craft-mela promoters, unviable debt/coolers, EV range violations, flooded crossings, and toxic chemical shortcuts.
- **Dual-Gate Verification (`Gate A` + `Gate M`) & Separate Provenance:** Every synthetic record links via SHA-256 checksum to companion manifests (`is_synthetic = TRUE`), clears automated safety/math/dedup checks (`Gate A`), and undergoes stratified human-style arithmetic/domain audit (`Gate M`).

### 5. Technical Architecture
- **Five-Column Instruction-Alignment Schema:** `original_prompt`, `original_completion`, `enhanced_prompt`, `enhanced_completion`, `reasoning_trace` (concise factual reasoning summaries prefixed cleanly, never private chain-of-thought leaks).
- **Stratified Adaption-Ready Splits (`gramasetu_v2/adaption_bundle/`):** `924` canonical records exported as `.csv`, `.jsonl`, and SFT `*_sft.jsonl` (`739` train / `92` validation / `93` held-out test, verified **0** cross-split prompt SHA-256 leakage).
- **Target Model Pipeline:** `Qwen/Qwen3.5-2B` with LoRA fine-tuning via Adaption's AutoScientist workflow (`not yet executed`).

### 6. Adaptive Intelligence Platform Usage
- **Planned & Prepared:** Constructed and formatted the `924`-record curated corpus and stratified SFT splits specifically for Adaption (`https://adaptionlabs.ai`) Adaptive Data import, AutoScientist LoRA tuning, Visualize inspection, evaluation, and export.
- **Actual Observed Blocker:** Automated browser workflow reached `https://adaptionlabs.ai/app/auth`, where interactive sign-in inside the isolated built-in browser context blocked authenticated access (`HTTP 400` on session refresh), and local compute is CPU-only (`torch 2.14.1+cpu`, no GPU). Consequently, live Adaption cloud import, AutoScientist training, Visualize export, and model export remain **unexecuted pending interactive platform login**. Prior V1 Colab exploration (`GramaSetu_AI.ipynb`) is preserved separately in repository history.

### 7. Dataset Creation and Quality
- **V1 Source Audit (`19,929` rows):** `419` Relevant (`2.10%`), `2,806` Needs Review (`14.08%`), `16,704` Mismatch (`83.82%`), independently reconciled (`independent_validation_report.txt`).
- **V2 Phase 1 (`406` approved / `13` quarantined):** Cleaned baseline with `78` synthetically backfilled factual reasoning traces (`v2_phase1_change_log.csv`).
- **V2 Phase 2 (`102` approved / `625` audited):** Strict domain/factual/safety vetting.
- **V2 Phase 3B-1 (`100` synthetic) & Phase 3B-2 (`316` synthetic):** Combined **`416` synthetic records** passing **`416 / 416` Gate A** (max 5-gram Jaccard `0.0455` prompt / `0.0116` completion vs upstream; `0` chemical/URL/PII blacklist hits) and **`57 / 57` Gate M** (`25/25` in `3B-1` after `3` minor fixes; `32/32` in `3B-2` after `1` minor arithmetic clarity fix + `44` pre-freeze word-count remediations).
- *Disclosure:* All `416` Phase 3B synthetic records present **illustrative operational scenarios and are not independently verified real-world facts**.

### 8. Model Training Methodology
- **Planned Approach:** Parameter-efficient LoRA customization of `Qwen/Qwen3.5-2B` on the stratified V2 SFT splits (`739` train / `92` val / `93` held-out test), preserving factual `reasoning_trace` before structured operational recommendations.
- **Current Honest Status:** **Model training is NOT complete.** Zero V2 LoRA checkpoints or adapters currently exist locally or in the repository; Phase 3B Batches `3B-3` through `3B-5` (`1,076` records) remain uncreated.

### 9. Evaluation Results
- **Dataset Quality & Audit Evaluation (Completed):** `19,929` V1 records audited (`100%` reconciled); `924` canonical V2 records curated; `416/416` Gate A automated checks pass; `57/57` stratified Gate M manual reviews pass (`0` critical defects, `0` major defects, `4` minor fixes logged and re-verified).
- **LLM Baseline & Fine-Tuned Evaluation (Not Completed):** Zero-shot `Qwen/Qwen3.5-2B` vs LoRA fine-tuned held-out test evaluations have **not** been executed yet (`0` synthetic accuracy/improvement claims fabricated).

### 10. Real-World Impact
Once fine-tuned on the completed V2 corpus and validated with Krishi Vigyan Kendras (KVKs), Farmer Producer Organizations (FPOs), and district craft/SHG offices, GramaSetu AI aims to equip rural shopkeepers, growers, SHG secretaries, village youth micro-carriers, and artisan clusters across Karnataka with transparent cost/break-even arithmetic, cooperative transport pooling rules, non-chemical post-harvest preservation hygiene, and scam/bad-debt refusal guardrails. **Current prototype disclaimer:** All prototype recommendations require real-world domain verification prior to live field deployment.

### 11. GitHub Repository URL
https://github.com/LikithaC17/GramaSetu-AI

### 12. Hugging Face URL
Not published (no V2 model weights or dataset release uploaded yet).

### 13. Kaggle URL
Not published (no Kaggle release uploaded yet).

### 14. Demo or Supporting Resource Links
- Live Inference Demo: Not deployed yet.
- Supporting Documentation in GitHub Repo:
  - [`README.md`](README.md) | [`TECHNICAL_REPORT.md`](TECHNICAL_REPORT.md) | [`DATASET_CARD.md`](DATASET_CARD.md) | [`MODEL_CARD.md`](MODEL_CARD.md) | [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md) | [`SUBMISSION_CHECKLIST.md`](SUBMISSION_CHECKLIST.md)
  - Dataset & Validation Charts: [`visualizations/`](visualizations/01_v1_to_v2_audit_funnel.png)
  - Adaption-Ready `924`-Record Bundle & Splits: [`gramasetu_v2/adaption_bundle/bundle_manifest.json`](gramasetu_v2/adaption_bundle/bundle_manifest.json)
