import pandas as pd, random
from utils import output_path, random_date

rows = []
for i in range(400000):
    rows.append(
{"order_item_id":i,"order_id":random.randint(0,199999),
"product_id":random.randint(0,9999),
"quantity":random.randint(1,5)})

pd.DataFrame(rows).to_csv(output_path("order_items.csv"), index=False)