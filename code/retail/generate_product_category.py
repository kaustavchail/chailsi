import pandas as pd, random
from utils import output_path, random_date

rows = []
for i in range(50):
    rows.append(
{"category_id":i,"category_name":f"Category_{i}"})

pd.DataFrame(rows).to_csv(output_path("product_category.csv"), index=False)