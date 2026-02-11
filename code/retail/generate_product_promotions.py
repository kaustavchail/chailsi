import pandas as pd, random
from utils import output_path, random_date

rows = []
for i in range(20000):
    rows.append(
{"product_id":random.randint(0,9999),
"promo_id":random.randint(0,999)})

pd.DataFrame(rows).to_csv(output_path("product_promotions.csv"), index=False)