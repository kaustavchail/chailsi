import pandas as pd, random
from utils import output_path, random_date

rows = []
for i in range(1000):
    rows.append(
{"promo_id":i,"promo_name":f"PROMO_{i}","discount_pct":random.randint(5,50)})

pd.DataFrame(rows).to_csv(output_path("promotions.csv"), index=False)