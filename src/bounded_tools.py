"""
Swynex Internship - Task 01
Bounded Tools for an Inventory Management / Stock Agent.

This program reads inventory data from a CSV file.
The tools in this starter version are read-only.
"""

import csv
from pathlib import Path


def hello():
    print("Swynex Bounded Tools Project Started Successfully!")


def load_inventory(file_path):
    """Read inventory records from a CSV file."""
    with open(file_path, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        inventory = list(reader)
    return inventory

def to_int(value):
    """Convert a CSV text value to an integer, or None if invalid."""
    try:
        return int(value)
    except (ValueError, TypeError):
        return None

def get_stock(inventory, sku):
    """Find one product by its SKU. Returns the product, or None if not found."""
    for product in inventory:
        if product["sku"] == sku:
            return product
    return None
def find_low_stock(inventory):
    """Return products where quantity is less than or equal to reorder_level."""
    low_stock = []
    for product in inventory:
        quantity = to_int(product["quantity"])
        reorder_level = to_int(product["reorder_level"])
        if quantity is None or reorder_level is None:
            continue
        if quantity <= reorder_level:
            low_stock.append(product)
    return low_stock

def recommend_restock(inventory):
    """Recommend products to restock. Read-only: does NOT purchase or modify stock."""
    recommendations = []
    for product in find_low_stock(inventory):
        quantity = to_int(product["quantity"])
        reorder_level = to_int(product["reorder_level"])
        suggested_order = (reorder_level * 2) - quantity
        recommendations.append({
            "sku": product["sku"],
            "name": product["name"],
            "current_quantity": quantity,
            "reorder_level": reorder_level,
            "suggested_order": suggested_order,
        })
    return recommendations


ALLOWED_WRITE_ROLES = {"owner", "manager"}

def attempt_stock_change(role, approved):
    """Approval boundary. Blocks all stock changes in this read-only version."""
    if role not in ALLOWED_WRITE_ROLES:
        return "BLOCKED: role '" + str(role) + "' is not allowed to change stock."
    if not approved:
        return "BLOCKED: explicit approval is required."
    return "BLOCKED: write actions are not implemented in this read-only version."

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_FILE = PROJECT_ROOT / "data" / "practice-data.csv"

if __name__ == "__main__":
    hello()
    inventory = load_inventory(DATA_FILE)
    print("Inventory loaded successfully!")
    print("Total products:", len(inventory))
    if inventory:
        print("First product:", inventory[0])
    else:
        print("The inventory CSV has no product rows.")
    print("Lookup SKU-001:", get_stock(inventory, "SKU-001"))
    print("Lookup SKU-999:", get_stock(inventory, "SKU-999"))
    print("Low stock items:", len(find_low_stock(inventory)))
    print("Restock recommendations:")
    for item in recommend_restock(inventory):
        print(" -", item["sku"], item["name"], "| order:", item["suggested_order"])
    print(attempt_stock_change("viewer", False))
    print(attempt_stock_change("owner", False))
    print(attempt_stock_change("owner", True))



    