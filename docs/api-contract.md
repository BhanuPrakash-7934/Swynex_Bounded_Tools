# API Contract – Inventory / Stock Agent (Design Document)

This task implements bounded tools as Python functions, not a live web server.
This contract defines how those tools map to API routes and response codes,
as required by the submission checklist. Read routes are allowed; all
write routes are blocked by the approval boundary.

## Read-only routes (allowed)

### GET /inventory
- Maps to: load_inventory(file_path)
- Response 200: JSON list of all inventory records.
- Response 500: inventory CSV missing or unreadable.

### GET /stock/{sku}
- Maps to: get_stock(inventory, sku)
- Response 200: the matching product record.
- Response 404: SKU not found (function returns None).

### GET /low-stock
- Maps to: find_low_stock(inventory)
- Response 200: list of products where quantity <= reorder_level.
- Rows with malformed numbers are skipped, never cause errors.

### GET /restock-recommendations
- Maps to: recommend_restock(inventory)
- Response 200: list of {sku, name, current_quantity, reorder_level, suggested_order}.
- Recommendation only; triggers no purchase.

## Write routes (defined but blocked)

### POST /orders
- Would create a purchase order.
- Response 403 Forbidden: blocked by attempt_stock_change. Not implemented in this read-only version.

### PATCH /stock/{sku}
- Would modify a product's quantity.
- Maps to: attempt_stock_change(role, approved)
- Response 403 Forbidden when role is not owner/manager.
- Response 403 Forbidden when explicit approval is missing.
- Response 403 Forbidden even with valid role and approval: write actions are not implemented in this version.

## Response code summary

| Route | Method | Success | Failure |
|---|---|---|---|
| /inventory | GET | 200 | 500 |
| /stock/{sku} | GET | 200 | 404 |
| /low-stock | GET | 200 | – |
| /restock-recommendations | GET | 200 | – |
| /orders | POST | – | 403 (always) |
| /stock/{sku} | PATCH | – | 403 (always) |

## Assumptions and limitations

- No HTTP server runs in this task; routes are a design mapping of the bounded tools.
- All data comes from data/practice-data.csv (synthetic sample data, 24 rows).
- Duplicate SKUs exist in the supplied data; GET /stock/{sku} returns the first match.
- All write operations are intentionally blocked (bounded, read-only scope).