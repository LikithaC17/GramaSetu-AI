import csv
import hashlib
import os
from collections import Counter

SOURCE_FILE = "gramasetu_rural_commerce (augmented) (1).csv"
OUTPUT_DIR = "gramasetu_audit_output"

complete_path = os.path.join(OUTPUT_DIR, "complete_audit.csv")
relevant_path = os.path.join(OUTPUT_DIR, "relevant_records.csv")
needs_review_path = os.path.join(OUTPUT_DIR, "needs_review_records.csv")
mismatch_path = os.path.join(OUTPUT_DIR, "mismatch_records.csv")
clean_path = os.path.join(OUTPUT_DIR, "cleaned_gramasetu_dataset.csv")

def get_hash(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while chunk := f.read(65536):
            h.update(chunk)
    return h.hexdigest()

print("="*60)
print("INDEPENDENT VALIDATION OF AUDIT OUTPUTS")
print("="*60)

# 1. Source file hash check
source_size = os.path.getsize(SOURCE_FILE)
current_source_hash = get_hash(SOURCE_FILE)
recorded_hash = "42c8cb8cd9216fabff362349f050ef534686b6878b96f7f0c35e1812a888cf9a"
print(f"Source file: {SOURCE_FILE}")
print(f"Source size: {source_size:,} bytes")
print(f"Current source hash : {current_source_hash}")
print(f"Recorded audit hash  : {recorded_hash}")
print(f"Source unchanged     : {current_source_hash == recorded_hash}")

# Count records directly in source file
with open(SOURCE_FILE, "r", encoding="utf-8", errors="replace") as f:
    r = csv.reader(f)
    next(r)
    source_record_count = sum(1 for _ in r)
print(f"Actual source record count: {source_record_count}")

# 2. Complete audit inspection
all_indices = []
classifications = Counter()
use_cases = Counter()
cross_tab = Counter()
issue_categories = Counter()

with open(complete_path, "r", encoding="utf-8", errors="replace") as f:
    r = csv.DictReader(f)
    for row in r:
        idx = int(row["row_index"])
        all_indices.append(idx)
        classifications[row["classification"]] += 1
        use_cases[row["use_case"]] += 1
        cross_tab[(row["classification"], row["use_case"])] += 1
        issue_categories[row["issue_category"]] += 1

print("\n--- COMPLETE_AUDIT.CSV METRICS ---")
print(f"Total rows in complete_audit: {len(all_indices)}")
print(f"Unique row indices: {len(set(all_indices))}")
print(f"Duplicate row indices: {len(all_indices) - len(set(all_indices))}")
print(f"Index range: [{min(all_indices)}, {max(all_indices)}]")
is_continuous = (min(all_indices) == 0 and max(all_indices) == 19928 and len(set(all_indices)) == 19929)
print(f"Continuous sequence [0..19928]: {is_continuous}")

print("\nActual Classification Counts:")
for k, v in classifications.items():
    print(f"  {k}: {v}")

print("\nActual Use-Case Counts across ALL records:")
for k, v in use_cases.most_common():
    print(f"  {k}: {v}")

print("\nCross-Tabulation [Classification x Use Case]:")
for (c, u), count in sorted(cross_tab.items()):
    print(f"  {c:<15} | {u:<45} | {count}")

# 3. Split files inspection
def inspect_split(path, expected_class):
    with open(path, "r", encoding="utf-8", errors="replace") as f:
        r = csv.DictReader(f)
        indices = []
        wrong_classes = []
        for row in r:
            idx = int(row["row_index"])
            indices.append(idx)
            if row["classification"] != expected_class:
                wrong_classes.append((idx, row["classification"]))
        return indices, wrong_classes

rel_indices, rel_wrong = inspect_split(relevant_path, "RELEVANT")
rev_indices, rev_wrong = inspect_split(needs_review_path, "NEEDS_REVIEW")
mis_indices, mis_wrong = inspect_split(mismatch_path, "MISMATCH")

print("\n--- SPLIT FILES METRICS ---")
print(f"relevant_records.csv count    : {len(rel_indices)} (Wrong class: {len(rel_wrong)})")
print(f"needs_review_records.csv count: {len(rev_indices)} (Wrong class: {len(rev_wrong)})")
print(f"mismatch_records.csv count    : {len(mis_indices)} (Wrong class: {len(mis_wrong)})")

sum_split = len(rel_indices) + len(rev_indices) + len(mis_indices)
print(f"Sum of split files: {sum_split} vs Complete Audit: {len(all_indices)}")

# Check disjointness
set_rel = set(rel_indices)
set_rev = set(rev_indices)
set_mis = set(mis_indices)

print(f"Overlap Rel & Rev: {len(set_rel & set_rev)}")
print(f"Overlap Rel & Mis: {len(set_rel & set_mis)}")
print(f"Overlap Rev & Mis: {len(set_rev & set_mis)}")
print(f"Union of all three sets: {len(set_rel | set_rev | set_mis)}")

# 4. Cleaned dataset check
clean_rows = []
with open(clean_path, "r", encoding="utf-8", errors="replace") as f:
    r = csv.reader(f)
    clean_header = next(r)
    clean_rows = list(r)

print("\n--- CLEANED_GRAMASETU_DATASET.CSV METRICS ---")
print(f"Cleaned dataset rows: {len(clean_rows)}")
print(f"Cleaned dataset columns: {clean_header}")
print(f"Expected 5 columns: {clean_header == ['original_prompt', 'original_completion', 'enhanced_prompt', 'enhanced_completion', 'reasoning_trace']}")
print(f"Row count matches relevant_records: {len(clean_rows) == len(rel_indices)}")

# Check exact 1-to-1 match with relevant_records
matches_1to1 = True
with open(relevant_path, "r", encoding="utf-8", errors="replace") as f:
    r = csv.DictReader(f)
    for i, (rel_row, clean_row) in enumerate(zip(r, clean_rows)):
        cols = [
            rel_row["original_prompt"],
            rel_row["original_completion"],
            rel_row["enhanced_prompt"],
            rel_row["enhanced_completion"],
            rel_row["reasoning_trace"]
        ]
        if cols != clean_row:
            matches_1to1 = False
            print(f"Row {i} mismatch between relevant and clean!")
            break
print(f"1-to-1 exact content alignment with relevant_records: {matches_1to1}")

# 5. Locate Discrepancies and Affected Row Indices
print("\n--- DETAILED DISCREPANCY ANALYSIS ---")
# Finding any row where classification == 'MISMATCH' but use_case != 'None / Out of Scope'
discrepancies = []
with open(complete_path, "r", encoding="utf-8", errors="replace") as f:
    r = csv.DictReader(f)
    for row in r:
        c = row["classification"]
        u = row["use_case"]
        if c == "MISMATCH" and u != "None / Out of Scope":
            discrepancies.append(row)
        elif c == "RELEVANT" and u == "None / Out of Scope":
            discrepancies.append(row)
        elif c == "NEEDS_REVIEW" and u != "General Indian Agriculture / Agronomy":
            discrepancies.append(row)

print(f"Number of cross-tabulation boundary discrepancies: {len(discrepancies)}")
for d in discrepancies:
    print(f"\nDiscrepant Record Found:")
    print(f"  Row Index: {d['row_index']}")
    print(f"  Classification: {d['classification']}")
    print(f"  Issue Category: {d['issue_category']}")
    print(f"  Use Case: {d['use_case']}")
    print(f"  Explanation: {d['short_explanation']}")
    print(f"  Enhanced Prompt: {repr(d['enhanced_prompt'][:100])}")
    print(f"  Enhanced Completion: {repr(d['enhanced_completion'][:100])}")
    print(f"  Enhanced Completion Length: {len(d['enhanced_completion'].strip())} chars")
