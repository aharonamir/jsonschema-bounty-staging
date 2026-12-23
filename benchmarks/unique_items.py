"""Time the `uniqueItems` check on an array of objects.

Objects cannot be sorted, so the check has to compare them against each other. Run from the repository root:

    python benchmarks/unique_items.py
"""

import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from jsonschema import Draft202012Validator  # noqa: E402

COUNT = 1200
ITEMS = [{"id": number, "name": f"item-{number}", "tags": [number % 7, number % 11]} for number in range(COUNT)]
VALIDATOR = Draft202012Validator({"type": "array", "uniqueItems": True})

start = time.perf_counter()
for _ in range(3):
    assert VALIDATOR.is_valid(ITEMS)
assert not VALIDATOR.is_valid([*ITEMS, dict(ITEMS[-1])])
print(f"uniqueItems on {COUNT} objects: {time.perf_counter() - start:.2f}s")
