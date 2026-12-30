"""
Tests for Swynex bounded tools.
Run from the project root:  python tests/test_bounded_tools.py
"""

import sys
from pathlib import Path

# Let Python find our code inside the src folder
sys.path.append(str(Path(__file__).resolve().parent.parent / "src"))

from bounded_tools import to_int, get_stock, find_low_stock, attempt_stock_change

# Small fake inventory made only for testing
SAMPLE_INVENTORY = [
    {"sku": "SKU-100", "name": "Test A", "quantity": "10", "reorder_level": "5", "role": "owner"},
    {"sku": "SKU-200", "name": "Test B", "quantity": "4", "reorder_level": "5", "role": "viewer"},
    {"sku": "SKU-300", "name": "Test C", "quantity": "5", "reorder_level": "5", "role": "owner"},
    {"sku": "SKU-400", "name": "Bad Data", "quantity": "abc", "reorder_level": "", "role": "owner"},
]

passed = 0
failed = 0

def check(name, condition):
    global passed, failed
    if condition:
        passed += 1
        print("PASS:", name)
    else:
        failed += 1
        print("FAIL:", name)

# Test 1: valid SKU is found
product = get_stock(SAMPLE_INVENTORY, "SKU-100")
check("valid SKU returns the product", product is not None and product["name"] == "Test A")

# Test 2: unknown SKU returns None
check("unknown SKU returns None", get_stock(SAMPLE_INVENTORY, "SKU-999") is None)

# Test 3: boundary case - quantity equal to reorder_level counts as low stock
low = find_low_stock(SAMPLE_INVENTORY)
low_skus = [p["sku"] for p in low]
check("boundary item (5 == 5) is low stock", "SKU-300" in low_skus)
check("healthy item (10 > 5) is NOT low stock", "SKU-100" not in low_skus)
check("malformed data row is skipped safely", "SKU-400" not in low_skus)

# Test 4: safe number conversion
check("to_int converts '7' to 7", to_int("7") == 7)
check("to_int returns None for bad text", to_int("abc") is None)

# Test 5: approval boundary always blocks
check("wrong role is blocked", attempt_stock_change("viewer", True).startswith("BLOCKED"))
check("missing approval is blocked", attempt_stock_change("owner", False).startswith("BLOCKED"))
check("writes not implemented is blocked", attempt_stock_change("owner", True).startswith("BLOCKED"))

print()
print("Total:", passed + failed, "| Passed:", passed, "| Failed:", failed)