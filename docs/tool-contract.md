# Tool Contract – Swynex Task 01 Bounded Tools

This document defines each tool's purpose, inputs, outputs, validation rules,
role restrictions, and the approval boundary.

## 1. load_inventory(file_path)
- Purpose: Read inventory records from a CSV file.
- Inputs: file_path – path to a CSV file with columns sku, name, quantity, reorder_level, role.
- Outputs: A list of dictionaries, one per CSV row. All values are text.
- Validation: File is opened read-only with UTF-8 encoding. No rows are changed.
- Role restrictions: None (read-only).

## 2. to_int(value)
- Purpose: Safely convert a CSV text value to an integer.
- Inputs: value – any text value from the CSV.
- Outputs: An integer, or None if the value is not a valid number.
- Validation: Catches ValueError and TypeError instead of crashing on malformed data.

## 3. get_stock(inventory, sku)
- Purpose: Look up one product by SKU.
- Inputs: inventory – list from load_inventory; sku – text SKU code.
- Outputs: The first matching product dictionary, or None if not found.
- Validation: Unknown SKU returns None (clear not-found result, no crash).
- Note: The supplied data contains duplicate SKUs; the first match is returned.

## 4. find_low_stock(inventory)
- Purpose: List products where quantity <= reorder_level.
- Inputs: inventory list.
- Outputs: List of low-stock products. Boundary rule: quantity EQUAL to reorder_level counts as low stock.
- Validation: quantity and reorder_level are converted with to_int(); rows with malformed numbers are skipped.

## 5. recommend_restock(inventory)
- Purpose: Produce a restock recommendation list ONLY.
- Inputs: inventory list.
- Outputs: List of {sku, name, current_quantity, reorder_level, suggested_order}.
  suggested_order = (reorder_level * 2) - quantity.
- Boundary: Does NOT purchase anything and does NOT modify inventory.

## 6. attempt_stock_change(role, approved) – Approval boundary
- Purpose: Guard any future stock-changing action.
- Inputs: role – text role name; approved – True/False explicit approval.
- Outputs: Always a BLOCKED message in this version.
- Rules, checked in order:
  1. Role must be in ALLOWED_WRITE_ROLES ("owner", "manager") – otherwise BLOCKED.
  2. approved must be exactly True – otherwise BLOCKED.
  3. Even with valid role and approval, write actions are not implemented in this read-only version – BLOCKED.

## Global boundaries
- All tools are read-only; the original CSV files in data/ are never modified.
- No real purchases, orders, or stock changes are performed anywhere.
- Evidence of runs and tests is stored in evidence/.