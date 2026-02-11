import pandas as pd, random
from utils import output_path, random_date

rows = []
for i in range(50000):
    rows.append(
{"movement_id":i,"product_id":random.randint(0,9999),
"movement_type":random.choice(["IN","OUT"]),
"movement_date":random_date().strftime("%Y-%m-%d")})

pd.DataFrame(rows).to_csv(output_path("inventory_movements.csv"), index=False)