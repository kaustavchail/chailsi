import pandas as pd, random
from utils import output_path, random_date

rows = []
for i in range(100):
    rows.append(
{"cost_center_id":i,"cost_center_name":f"CC_{i}"})

pd.DataFrame(rows).to_csv(output_path("cost_center.csv"), index=False)