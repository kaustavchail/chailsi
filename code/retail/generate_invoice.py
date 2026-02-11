import pandas as pd, random
from utils import output_path, random_date

rows = []
for i in range(200000):
    rows.append(
{"invoice_id":i,"order_id":i,"invoice_date":random_date().strftime("%Y-%m-%d")})

pd.DataFrame(rows).to_csv(output_path("invoice.csv"), index=False)