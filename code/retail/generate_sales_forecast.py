import pandas as pd, random
from utils import output_path, random_date

rows = []
for i in range(365):
    rows.append(
{"forecast_date":random_date().strftime("%Y-%m-%d"),
"expected_sales":round(random.uniform(100000,1000000),2)})

pd.DataFrame(rows).to_csv(output_path("sales_forecast.csv"), index=False)