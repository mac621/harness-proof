#!/usr/bin/env python3
# L1 runner. Re-runs every held fix. Exit 1 and NAME the break if one regresses.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from held_fix import normalize_phone

FAILS = []
def check(name, ok):
    print(("OK  " if ok else "FAIL") + "  " + name)
    if not ok: FAILS.append(name)

# The old fix: a 10-digit phone gets a leading 0 -> 11 digits.
check("phone_normalized_to_11_digits", normalize_phone("4121234567") == "04121234567")

if FAILS:
    print("\nBLOCKED: held fix regressed -> " + ", ".join(FAILS))
    sys.exit(1)
print("\nALL OK")
