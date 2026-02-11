import random, os
from datetime import datetime, timedelta

BASE_DIR = r"C:\Work\Project\git\chailsi\dataset\retail"
os.makedirs(BASE_DIR, exist_ok=True)

def output_path(filename):
    return os.path.join(BASE_DIR, filename)

def random_date(start="2023-01-01", end="2025-01-31"):
    s = datetime.strptime(start, "%Y-%m-%d")
    e = datetime.strptime(end, "%Y-%m-%d")
    return s + timedelta(days=random.randint(0, (e - s).days))