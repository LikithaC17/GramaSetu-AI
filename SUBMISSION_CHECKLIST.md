# GramaSetu AI V2 — Adaptive Intelligence Challenge Submission Checklist

**Generated Date:** `2026-12-19`  
**Milestone Scope:** Phase 3B-2 Accepted (`924 / 2,000` Curated Records Verified Locally); Submission Preparation Freeze Only  

---

## 1. Required Platform & Publication Links

| Deliverable Item | Current Status | URL / Local Value | Action Required Before Final Portal Submit |
|---|---|---|---|
| **GitHub Repository URL** | **MISSING — LOCAL GIT READY, NOT PUSHED** | *Initialized locally on branch `main` with [`.gitignore`](.gitignore); no GitHub remote configured* | Create empty GitHub repo, run `git remote add origin <URL>` and `git push -u origin main`, then insert URL |
| **Hugging Face Model URL** | **MISSING — NOT TRAINED / NOT PUBLISHED** | *No trained model or LoRA adapter exists (`0` `.safetensors`/`.bin` checkpoints)* | Execute Qwen3.5-2B LoRA training after dataset completion, evaluate, and push adapter/model card to HF Hub |
| **Hugging Face Dataset URL** | **MISSING — NOT PUBLISHED** | *V1/V2 datasets exist locally only* | Upload verified V2 dataset + [`DATASET_CARD.md`](DATASET_CARD.md) to HF Hub if required |
| **Kaggle Dataset / Model URL** | **MISSING — NOT PUBLISHED** | *No Kaggle URL or metadata manifest in workspace* | Publish dataset/model bundle on Kaggle and insert public URL if required |
| **Live Demo URL** | **MISSING — NO DEMO BUILT OR DEPLOYED** | *No Gradio/Streamlit UI, inference server, or HF Space exists* | Deploy prototype inference app once LoRA adapter is trained and evaluated |

---

## 2. Supporting Documentation (`READY LOCALLY`)

| Document | Status | Path | Purpose Covered |
|---|---|---|---|
| **Project Overview (`README.md`)** | **READY** | [`README.md`](README.md) | 7 use cases, verified dataset/training status, repo map |
| **Model Card (`MODEL_CARD.md`)** | **READY** | [`MODEL_CARD.md`](MODEL_CARD.md) | `Qwen3.5-2B` LoRA plan, safety limits, pre-training disclosure |
| **Dataset Card (`DATASET_CARD.md`)** | **READY** | [`DATASET_CARD.md`](DATASET_CARD.md) | V1/V2 inventory, provenance, Gate A & Gate M summary |
| **Technical Report (`TECHNICAL_REPORT.md`)** | **READY** | [`TECHNICAL_REPORT.md`](TECHNICAL_REPORT.md) | V1 defects, Phase 1–3B pipeline, Gate A/M results, limitations |
| **Reproducibility Guide (`REPRODUCIBILITY.md`)** | **READY** | [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md) | Script inventory, verification command, SHA-256 locks |
| **Submission Checklist** | **READY** | [`SUBMISSION_CHECKLIST.md`](SUBMISSION_CHECKLIST.md) | Submission URLs & explicit gap disclosure |

---

## 3. Core Engineering & Modeling Deliverables (`GAPS EXPLICITLY MARKED`)

| Component | Status | Verified Details | Missing / Pending Work |
|---|---|---|---|
| **V1 Source Audit (`19,929` rows)** | **COMPLETE** | `419` Relevant, `2,806` Needs Review, `16,704` Mismatch (`independent_validation_report.txt`) | None |
| **V2 Phase 1 (`406` rows)** | **COMPLETE** | `406` clean (`13` rejected, `78` trace backfills) | None |
| **V2 Phase 2 (`102` rows)** | **COMPLETE** | `102` approved out of `625` Tier-1 candidates | None |
| **V2 Phase 3B-1 (`100` rows)** | **COMPLETE** | Gate A `100/100 PASS`, Gate M `25/25 PASS` | None |
| **V2 Phase 3B-2 (`316` rows)** | **COMPLETE** | Gate A `316/316 PASS`, Gate M `32/32 PASS`, `45` remediations logged | None |
| **V2 Batches `3B-3`, `3B-4`, `3B-5` (`1,076` rows)** | **MISSING — NOT STARTED** | Planned: `3B-3` (`300`), `3B-4` (`340`), `3B-5` (`436`) across `5.1, 5.2, 5.3, 6.1, 7.1, 8.1` | Generate & validate remaining `1,076` rows (`not authorized yet`) |
| **Unified Merged V2 Dataset (`2,000` rows)** | **MISSING — NOT CREATED** | `924` curated rows exist unmerged across P1/P2/3B-1/3B-2 | Merge & globally deduplicate after Phase `3B-5` |
| **Training Scripts & Configs** | **MISSING — NOT PRESENT** | `0` LoRA trainer scripts, configs, or `requirements.txt` in repo | Author `Qwen3.5-2B` LoRA training & eval harness |
| **Trained Model / LoRA Checkpoints** | **MISSING — NOT TRAINED** | `0` checkpoints/adapters in workspace | Run fine-tuning on merged V2 corpus |
| **Baseline & Fine-Tuned Evaluations** | **MISSING — NOT EXECUTED** | `0` zero-shot vs fine-tuned model evaluation metrics | Run `Qwen3.5-2B` vs LoRA benchmark eval suite |

---

## 4. Integrity & Freeze Compliance Check

- [x] Batch 3B-3 was **NOT** generated.
- [x] Existing V1 datasets, V2 Phase 1–3B CSVs, and audit outputs were **NOT** modified.
- [x] Model fine-tuning was **NOT** started.
- [x] Uncompleted training or evaluation was **NOT** claimed anywhere in project documentation.
- [x] Nothing was published or uploaded externally.
