# Swynex Internship – Task 01: Bounded Tools

An Inventory Management / Stock Agent with bounded, read-only tools.
It inspects stock, finds low-stock products, and recommends restocking.
It never purchases anything and never modifies inventory data.

## Project structure

- data/ – supplied CSV files (never edited)
- src/bounded_tools.py – the bounded tools
- tests/test_bounded_tools.py – validation tests (10 cases)
- evidence/ – saved terminal outputs proving the tools and tests work
- docs/ – tool contract documentation

## How to run

From the project root folder:

    python src/bounded_tools.py
    python tests/test_bounded_tools.py

## The bounded tools

| Tool | Purpose | Writes data? |
|---|---|---|
| load_inventory(file_path) | Read inventory records from the CSV | No |
| get_stock(inventory, sku) | Find one product by SKU, or None if not found | No |
| find_low_stock(inventory) | List products where quantity <= reorder_level | No |
| recommend_restock(inventory) | Suggest order amounts (recommendation only) | No |
| attempt_stock_change(role, approved) | Approval boundary – blocks all write actions | No |

## Safety boundaries

- All tools are read-only. No purchases, no stock modification.
- CSV values are converted safely with to_int(); malformed rows are skipped, not crashed on.
- attempt_stock_change blocks writes unless role is owner/manager AND approval is explicit – and even then, writes are not implemented in this version.

## Data notes

- The practice CSV contains 24 rows; 12 are low stock.
- Some SKUs appear more than once with different names (duplicate rows in the supplied data). get_stock returns the first match. The original CSVs were kept unchanged.