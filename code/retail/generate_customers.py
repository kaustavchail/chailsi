import pandas as pd, random
from utils import output_path, random_date

rows = []
for i in range(50000):
    rows.append(
{"customer_id":i,"customer_name":f"Customer_{i}","email":f"cust{i}@mail.com",
"phone":"+91"+str(random.randint(6000000000,9999999999)),
"country":random.choice(["IN","US","UK"]),
"signup_date":random_date().strftime("%Y-%m-%d")})

pd.DataFrame(rows).to_csv(output_path("customers.csv"), index=False)