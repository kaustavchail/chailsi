import pandas as pd, random
from utils import output_path, random_date

rows = []
for i in range(200000):
    rows.append(
{"payment_id":i,"order_id":i,
"payment_mode":random.choice(["UPI","CARD","COD"]),
"payment_status":"SUCCESS"})

pd.DataFrame(rows).to_csv(output_path("payments.csv"), index=False)