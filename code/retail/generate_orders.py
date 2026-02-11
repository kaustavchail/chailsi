import pandas as pd, random
from utils import output_path, random_date

rows = []
for i in range(200000):
    rows.append(
{"order_id":i,"customer_id":random.randint(0,49999),
"order_date":random_date().strftime("%Y-%m-%d"),
"status":random.choice(["SUCCESS","FAILED","PENDING"]),
"total_amount":round(random.uniform(100,20000),2)})

pd.DataFrame(rows).to_csv(output_path("orders.csv"), index=False)