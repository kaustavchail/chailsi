import pandas as pd, random
from utils import output_path, random_date

rows = []
for i in range(200000):
    rows.append(
{"order_id":i,"tax_amount":round(random.uniform(10,500),2)})

pd.DataFrame(rows).to_csv(output_path("tax_details.csv"), index=False)