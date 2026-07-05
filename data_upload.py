from sqlalchemy import create_engine
from dotenv import load_dotenv
import os
import pandas as pd

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")
print(DATABASE_URL)
engine = create_engine(DATABASE_URL)

df = pd.read_csv("accident.csv")
print(df.shape)
df.to_sql(
    "Accident_prediction",
    engine,
    if_exists="replace",
    index=False
)

print("Data uploaded successfully!")