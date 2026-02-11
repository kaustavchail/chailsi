import pandas as pd, random
from utils import output_path, random_date

rows = []
for i in range(20000):
    rows.append(
{"return_id":i,"order_id":random.randint(0,199999),
"reason":"DAMAGED"})

pd.DataFrame(rows).to_csv(output_path("returns.csv"), index=False)