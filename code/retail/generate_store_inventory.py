import pandas as pd, random
from utils import output_path, random_date

rows = []
for i in range(20000):
    rows.append(
{"store_id":random.randint(0,499),"product_id":random.randint(0,9999),
"stock_qty":random.randint(0,500)})

pd.DataFrame(rows).to_csv(output_path("store_inventory.csv"), index=False)