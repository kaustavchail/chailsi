import pandas as pd, random
from utils import output_path, random_date

rows = []
for i in range(500):
    rows.append(
{"supplier_id":i,"supplier_name":f"Supplier_{i}","country":"IN"})

pd.DataFrame(rows).to_csv(output_path("suppliers.csv"), index=False)