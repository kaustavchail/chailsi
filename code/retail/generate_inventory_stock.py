import pandas as pd, random
from utils import output_path, random_date

rows = []
for i in range(20000):
    rows.append(
{"product_id":random.randint(0,9999),"warehouse_id":random.randint(0,99),
"quantity":random.randint(0,1000)})

pd.DataFrame(rows).to_csv(output_path("inventory_stock.csv"), index=False)