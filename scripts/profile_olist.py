import csv

with open("data/raw/olist/olist_customers_dataset.csv", encoding="utf-8", newline="") as file:
    rows = list(csv.DictReader(file))

print(len(rows))


customer_unique_set = set(row["customer_unique_id"] for row in rows)



customer_id_set  = set(row["customer_id"] for row in rows)

print(len(customer_unique_set))

count = sum( 1 for row in rows if row["customer_id"].strip() == "")

print(count)



print(len(customer_id_set))