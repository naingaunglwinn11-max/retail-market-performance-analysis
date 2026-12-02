"""Check the shared PBIP structure and relationships using only synthetic data."""
import csv
import json
from pathlib import Path


def records(file):
    with file.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def verify(root):
    project, = root.glob("*.pbip")
    report_path = root / json.loads(project.read_text())["artifacts"][0]["report"]["path"]
    reference = json.loads((report_path / "definition.pbir").read_text())["datasetReference"]
    model = (report_path / reference["byPath"]["path"]).resolve()
    expressions = (model / "definition" / "expressions.tmdl").read_text()
    if r"C:\Portfolio\Retail\Data" not in expressions:
        raise ValueError("Unexpected shipped DataFolder parameter")
    settings = ("*.abf", "*.pbix", "localSettings.json")
    for pattern in settings:
        if next(root.rglob(pattern), None) is not None:
            raise ValueError(f"Private Power BI artifact matched {pattern}")
    for definition in root.rglob("*.json"):
        json.loads(definition.read_text())
    pages = json.loads((report_path / "definition/pages/pages.json").read_text())
    for page in pages["pageOrder"]:
        if not (report_path / "definition/pages" / page / "page.json").is_file():
            raise ValueError(f"Missing page {page}")
    data = root / "Data"
    keys = {
        name: {record[key] for record in records(data / f"Market_{name}.csv")}
        for name, key in (("Products", "product_id"), ("Customers", "customer_id"),
                          ("Regions", "region_id"), ("Stores", "store_id"), ("Calendar", "date"))
    }
    sales = [row for file in (data / "Market Transactions").glob("*.csv") for row in records(file)]
    returns = records(data / "Market_Returns_1997-1998.csv")
    stores = records(data / "Market_Stores.csv")
    relations = [
        (sales, ("product_id", "Products"), ("customer_id", "Customers"), ("store_id", "Stores"),
         ("stock_date", "Calendar"), ("transaction_date", "Calendar")),
        (returns, ("product_id", "Products"), ("store_id", "Stores"), ("return_date", "Calendar")),
        (stores, ("region_id", "Regions")),
    ]
    for rows, *links in relations:
        for column, table in links:
            missing = {row[column] for row in rows} - keys[table]
            if missing:
                raise ValueError(f"Orphan values for {column} in {table}: {len(missing)}")
    print(f"Verified {len(pages['pageOrder'])} report pages and {sum(len(r)-1 for r in relations)} fixture relationships.")


if __name__ == "__main__":
    verify(Path(__file__).resolve().parent / "power-bi")
