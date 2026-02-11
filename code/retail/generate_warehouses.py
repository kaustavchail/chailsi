import pandas as pd, random
from utils import output_path, random_date

rows = []
for i in range(100):
    rows.append(
{"warehouse_id":i,"location":random.choice(["Delhi","BLR","Hyd"])})

pd.DataFrame(rows).to_csv(output_path("warehouses.csv"), index=False)