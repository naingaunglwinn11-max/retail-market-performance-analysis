"""Generate deterministic fictional CSV fixtures for the archived Retail PBIP."""
import csv
from datetime import date, timedelta
from pathlib import Path

DATA = Path(__file__).resolve().parent / "power-bi" / "Data"


def write(relative, headers, rows):
    path = DATA / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(headers.split(","))
        writer.writerows(rows)


def main():
    locations = (("Demo North", "USA"), ("Demo West", "Canada"), ("Demo South", "Mexico"))
    write("Market_Regions.csv", "region_id,sales_district,sales_region",
          [(i, area, country) for i, (area, country) in enumerate(locations, 1)])
    stores = []
    for i in range(1, 7):
        region = (i - 1) % 3 + 1
        area, country = locations[region - 1]
        stores.append((i, region, "Market" if i % 2 else "Express", f"Demo Store {i:02d}",
                       "Fictional location", area, area, country, f"202-555-01{i:02d}",
                       "1995-01-01", "1996-01-01", 8000 + 1200 * i, 4300 + 800 * i))
    write("Market_Stores.csv", "store_id,region_id,store_type,store_name,store_street_address,store_city,store_state,store_country,store_phone,first_opened_date,last_remodel_date,total_sqft,grocery_sqft", stores)
    products = [(i, ("Demo Orchard", "Demo Pantry", "Demo Grove")[(i - 1) % 3],
                 f"Demo Product {i:02d}", f"D-SKU-{i:03d}", i + 2, i, 1, i % 2, (i + 1) % 2)
                for i in range(1, 13)]
    write("Market_Products.csv", "product_id,product_brand,product_name,product_sku,product_retail_price,product_cost,product_weight,recyclable,low_fat", products)
    customer_rows = []
    for i in range(1, 49):
        area, country = locations[(i - 1) % 3]
        customer_rows.append((i, f"DEMO-{i:03d}", "Demo", f"Customer-{i:03d}", "Fictional location",
                              area, area, "DEMO", country, date(1937+i, 6, 1), ("S", "M")[i % 2],
                              ("$10K - $30K", "$30K - $50K", "$50K - $70K")[i % 3],
                              ("F", "M")[i % 2], i % 3, i % 2, ("Graduate", "Secondary")[i % 2],
                              "1996-01-01", ("Basic", "Plus")[i % 2],
                              ("Service", "Operations")[i % 2], ("N", "Y")[i % 2]))
    write("Market_Customers.csv", "customer_id,customer_acct_num,first_name,last_name,customer_address,customer_city,customer_state_province,customer_postal_code,customer_country,birthdate,marital_status,yearly_income,gender,total_children,num_children_at_home,education,acct_open_date,member_card,occupation,homeowner", customer_rows)
    start = date(1997, 1, 1)
    days = (date(1999, 1, 1) - start).days
    write("Market_Calendar.csv", "date", ((start + timedelta(days=offset),) for offset in range(days)))
    returns = []
    for year in (1997, 1998):
        transactions = []
        for month in range(1, 13):
            for product in range(1, 13):
                sold = date(year, month, 14)
                store = (product + month) % (4 if year == 1997 else 6) + 1
                customer = (product + 7 * month) % 48 + 1
                quantity = (product + month) % 5 + (2 if year == 1998 else 1)
                transactions.append((sold, sold - timedelta(days=5), product, customer, store, quantity))
                if product % 4 == 0:
                    returns.append((sold + timedelta(days=3), product, store, 1))
        write(f"Market Transactions/Market_Transactions_{year}.csv", "transaction_date,stock_date,product_id,customer_id,store_id,quantity", transactions)
    write("Market_Returns_1997-1998.csv", "return_date,product_id,store_id,quantity", returns)


if __name__ == "__main__":
    main()
