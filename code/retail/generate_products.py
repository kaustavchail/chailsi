import pandas as pd, random
from utils import output_path, random_date

rows = []
for i in range(10000):
    rows.append(
{"product_id":i,"product_name":f"Product_{i}",
"category_id":random.randint(1,50),"brand":random.choice(["BrandA","BrandB","BrandC"])})

pd.DataFrame(rows).to_csv(output_path("products.csv"), index=False)