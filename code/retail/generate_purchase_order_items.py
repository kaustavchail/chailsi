import pandas as pd, random
from utils import output_path, random_date

rows = []
for i in range(30000):
    rows.append(
{"po_item_id":i,"po_id":random.randint(0,9999),
"product_id":random.randint(0,9999),"qty":random.randint(10,500)})

pd.DataFrame(rows).to_csv(output_path("purchase_order_items.csv"), index=False)