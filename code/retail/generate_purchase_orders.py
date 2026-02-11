import pandas as pd, random
from utils import output_path, random_date

rows = []
for i in range(10000):
    rows.append(
{"po_id":i,"supplier_id":random.randint(0,499),
"po_date":random_date().strftime("%Y-%m-%d")})

pd.DataFrame(rows).to_csv(output_path("purchase_orders.csv"), index=False)