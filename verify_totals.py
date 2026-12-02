"""Reconcile capstone aggregate measures from an authorized local CSV copy."""
import argparse
import csv
import json
from decimal import Decimal
from pathlib import Path


def rows(data, filename):
    file = data / f"Market_{filename}.csv"
    if filename.startswith("Transactions_") and not file.is_file():
        file = data / "Market Transactions" / file.name
    with file.open(encoding="utf-8-sig", newline="") as handle:
        yield from csv.DictReader(handle)


def reconcile(data):
    products = {
        row["product_id"]: (Decimal(row["product_retail_price"]), Decimal(row["product_cost"]))
        for row in rows(data, "Products")
    }
    active_customers = set()
    line_count = units = 0
    revenue = cost = Decimal(0)
    for year in (1997, 1998):
        for row in rows(data, f"Transactions_{year}"):
            price, unit_cost = products[row["product_id"]]
            quantity = int(row["quantity"])
            line_count += 1
            units += quantity
            revenue += quantity * price
            cost += quantity * unit_cost
            active_customers.add(row["customer_id"])
    returns = sum(int(row["quantity"]) for row in rows(data, "Returns_1997-1998"))
    gross_profit = revenue - cost
    return {
        "sales_line_count": line_count,
        "sales_quantity": units,
        "gross_sales": round(revenue, 2),
        "cost_of_goods": round(cost, 2),
        "gross_profit": round(gross_profit, 2),
        "gross_margin": round(gross_profit / revenue, 5),
        "return_quantity": returns,
        "return_rate": round(Decimal(returns) / units, 6),
        "active_customers": len(active_customers),
        "registered_customers": sum(1 for _ in rows(data, "Customers")),
        "products": len(products),
        "stores": sum(1 for _ in rows(data, "Stores")),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("data", type=Path, help="Directory containing the original Market_*.csv files")
    parser.add_argument("baseline", type=Path, help="Local VALIDATION_BASELINE.json file")
    args = parser.parse_args()
    baseline = json.loads(args.baseline.read_text(), parse_float=Decimal)["expected"]
    actual = reconcile(args.data)
    for name, value in actual.items():
        print(f"{'PASS' if baseline.get(name) == value else 'FAIL'} {name}: {value}")
    raise SystemExit(actual != baseline)
