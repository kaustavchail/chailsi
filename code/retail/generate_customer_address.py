import pandas as pd, random
from utils import output_path, random_date

rows = []
for i in range(50000):
    rows.append(
{"address_id":i,"customer_id":i,"city":random.choice(["Delhi","Mumbai","London","NY"]),
"state":"NA","pincode":random.randint(100000,999999)})

pd.DataFrame(rows).to_csv(output_path("customer_address.csv"), index=False)