# Reproducibility Guide: GramaSetu AI V1 & V2 Pipeline

This guide documents every verified script, dataset artifact, SHA-256 immutability lock, and reproduction status inside the `GramaSetu-AI` repository root.

---

## 1. Environment & Repository Status

- **Runtime:** Python 3.x (workspace `__pycache__` indicates Python `3.14`, using standard library modules `csv`, `hashlib`, `json`, `re`, `difflib`, `collections`, `concurrent.futures`, `pathlib`, `statistics`).
- **Git Status:** Local Git repository initialized on branch `main` with [`.gitignore`](.gitignore) excluding virtual environments, credentials, caches, model checkpoints, >100 MB source files, and unreviewed/rejected CSVs. **No GitHub remote (`origin`) is configured or pushed yet.**
- **Package Manifest (`requirements.txt`):** **Not present** in workspace; existing data pipeline scripts rely on Python standard library, whereas downstream `Qwen3.5-2B` LoRA training dependencies are not yet added.

---

## 2. Script Inventory & Reproduction Scope

### Root Data Audit & V2 Scripts (Committed in Workspace)

| Script | Purpose | Input -> Output | Safe to Re-Run? |
|---|---|---|---|
| [`run_pipeline.py`](run_pipeline.py) | Executes full 19,929-row V1 batch audit using [`gramasetu_auditor.py`](gramasetu_auditor.py) | `gramasetu_rural_commerce (augmented) (1).csv` -> `gramasetu_audit_output/*` | Overwrites V1 audit CSVs if re-run |
| [`independent_validator.py`](independent_validator.py) | Independent reconciliation & SHA-256 check across V1 audit files | `gramasetu_audit_output/*` -> `independent_validation_report.txt` | Read-only check + report write |
| [`execute_phase1.py`](execute_phase1.py) | Executes Phase 1 quarantine (`13`) & factual trace backfills (`78`) -> `406` clean baseline | `relevant_records.csv` -> `gramasetu_v2/v2_phase1_*` | Do not re-run without backup |
| [`execute_phase2.py`](execute_phase2.py) | Executes Phase 2 validation of `625` Tier-1 candidates (`102` approved) | `needs_review_records.csv` -> `gramasetu_v2/v2_phase2_*` | Do not re-run without backup |
| [`build_phase3a_artifacts.py`](build_phase3a_artifacts.py) | Builds Phase 3A `73`-archetype matrix, blueprint, quality gates, and batch plan | Spec -> `gramasetu_v2/v2_phase3_*` | Do not overwrite approved specs |
| [`generate_phase3a_pilot.py`](generate_phase3a_pilot.py) | Exploratory pre-blueprint 100-row pilot runner using `scenario_data_part1/2.py` | -> `gramasetu_v2/phase3_pilot/*` | Superseded pilot; keep archived |

> **Transparency Note on Phase 3B Generation Scripts:** Batch 3B-1 (`100` records) and Batch 3B-2 (`316` records) bespoke synthesis modules, Gate A deduplication scripts, and report generators were executed in an external staging scratch workspace (not committed) and emitted immutable CSVs, provenance manifests, remediation logs, and SHA-256 validation logs inside [`phase3_batch_3B1/`](gramasetu_v2/phase3_batch_3B1/v2_3B1_validation.txt) and [`phase3_batch_3B2/`](gramasetu_v2/phase3_batch_3B2/v2_3B2_validation.txt). They are **not yet packaged inside the workspace root**.
>
> **Transparency Note on Training/Evaluation Scripts:** No `Qwen3.5-2B` LoRA training scripts, YAML configs, or benchmark evaluation scripts exist in the repository yet.

---

## 3. Verification Commands (Read-Only Integrity & SHA-256 Audit)

To independently verify row counts, schemas, and upstream SHA-256 immutability without modifying any dataset:

```powershell
python -c "
import csv, hashlib
from pathlib import Path

files = [
    ('V1 Source', 'gramasetu_rural_commerce (augmented) (1).csv', '42c8cb8cd9216fabff362349f050ef534686b6878b96f7f0c35e1812a888cf9a'),
    ('P1 Cleaned', 'gramasetu_v2/v2_phase1_cleaned.csv', '48b7a47b05d8d25ca03d2867815974d6e4031147d6cf1fed2dc1a8ce34edee55'),
    ('P1 Rejected', 'gramasetu_v2/v2_phase1_rejected.csv', '3a6713804e1d40e1671baedb1afa662ad983c4c63888e87d84871e084e16884a'),
    ('P2 Tier1 All', 'gramasetu_v2/v2_phase2_tier1_validation.csv', 'a36b651f7320f29ba9aaf3b3afcb12185bddab6fc02b978048abb9b468f54654'),
    ('P2 Approved', 'gramasetu_v2/v2_phase2_approved.csv', '748e37d810cd9b6d95fbd80218b8bca7ddd31e85851066588ec9bf72fde4c0fc'),
    ('3B-1 Pilot', 'gramasetu_v2/phase3_batch_3B1/v2_3B1_synthetic_pilot.csv', '25f03eba7d17f61c787e7f5d00430f2ba9e2f535886f619526fb49293ebaed42'),
    ('3B-2 Batch', 'gramasetu_v2/phase3_batch_3B2/v2_3B2_synthetic.csv', '88d562132be5f4d7268524023b36b8356a879467c6361681e54aea4e91861b7a'),
]
for label, rel, expected in files:
    h = hashlib.sha256(Path(rel).read_bytes()).hexdigest()
    rows = sum(1 for _ in csv.reader(open(rel, encoding='utf-8'))) - 1
    status = 'MATCH' if h == expected else 'MISMATCH'
    print(f'{label:12s} | rows={rows:5d} | {status} | {h}')
"
```

---

## 4. Verified File Checksums Reference

- **V1 Source (`19,929` rows):** `42c8cb8cd9216fabff362349f050ef534686b6878b96f7f0c35e1812a888cf9a`
- **Phase 1 Cleaned (`406` rows):** `48b7a47b05d8d25ca03d2867815974d6e4031147d6cf1fed2dc1a8ce34edee55`
- **Phase 2 Approved (`102` rows):** `748e37d810cd9b6d95fbd80218b8bca7ddd31e85851066588ec9bf72fde4c0fc`
- **Batch 3B-1 Synthetic (`100` rows):** `25f03eba7d17f61c787e7f5d00430f2ba9e2f535886f619526fb49293ebaed42`
- **Batch 3B-2 Synthetic (`316` rows):** `88d562132be5f4d7268524023b36b8356a879467c6361681e54aea4e91861b7a`
- **Batch 3B-2 Provenance (`316` rows):** `8b54dcb6c3d3527727b562842fc244bc892ad9c98f2a4dcd2e3fd68cc9ae8e74`
- **Batch 3B-2 Validation (`316` rows):** `d02eaf9d951b407ab4c99ea45dc31b635ef5830ee60bcb450e3f0d0e904a0790`
- **Batch 3B-2 Manual Audit (`32` rows):** `5be208fddaa5e76e3bd033b262cb5edee9a8eaf1b4b60ab9af326df820d48b79`
- **Batch 3B-2 Remediation Log (`45` rows):** `84cde48a70403cfee82496f4d9a522cd706d4225929076cb79c6dbdad8b24b4e`
