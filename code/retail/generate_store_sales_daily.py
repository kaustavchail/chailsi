import pandas as pd, random
from utils import output_path, random_date

rows = []
for i in range(100000):
    rows.append(
{"store_id":random.randint(0,499),
"sales_date":random_date().strftime("%Y-%m-%d"),
"sales_amount":round(random.uniform(5000,500000),2)})

pd.DataFrame(rows).to_csv(output_path("store_sales_daily.csv"), index=False)