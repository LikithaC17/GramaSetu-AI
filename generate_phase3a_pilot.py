import csv
import os
import hashlib
import time
from collections import Counter

PILOT_DIR = "gramasetu_v2/phase3_pilot"
os.makedirs(PILOT_DIR, exist_ok=True)

SOURCE_FILE = "gramasetu_rural_commerce (augmented) (1).csv"
EXPECTED_SRC_HASH = "42c8cb8cd9216fabff362349f050ef534686b6878b96f7f0c35e1812a888cf9a"

def get_hash(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while chunk := f.read(65536):
            h.update(chunk)
    return h.hexdigest()

print("Verifying source file immutability...")
assert get_hash(SOURCE_FILE) == EXPECTED_SRC_HASH, "Source file hash mismatch!"
print("Source file intact.")
