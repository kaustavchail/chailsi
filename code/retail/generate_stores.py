import pandas as pd, random
from utils import output_path, random_date

rows = []
for i in range(500):
    rows.append(
{"store_id":i,"store_name":f"Store_{i}","city":random.choice(["Delhi","Mumbai","Chennai"])})

pd.DataFrame(rows).to_csv(output_path("stores.csv"), index=False)