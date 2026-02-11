import pandas as pd, random
from utils import output_path, random_date

rows = []
for i in range(10000):
    rows.append(
{"product_id":i,"price":round(random.uniform(50,5000),2),
"currency":"INR","effective_date":random_date().strftime("%Y-%m-%d")})

pd.DataFrame(rows).to_csv(output_path("product_pricing.csv"), index=False)