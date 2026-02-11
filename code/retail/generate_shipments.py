import pandas as pd, random
from utils import output_path, random_date

rows = []
for i in range(180000):
    rows.append(
{"shipment_id":i,"order_id":i,
"shipment_status":random.choice(["SHIPPED","DELIVERED"])})

pd.DataFrame(rows).to_csv(output_path("shipments.csv"), index=False)