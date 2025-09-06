import os
import pandas as pd

from sqlalchemy import text
from sqlalchemy import create_engine

# region : Variables

PG_USER = "postgres"
PG_PASSWORD = "1309"

PG_HOST = "localhost"
PG_PORT = "5432"

PG_DB = "Sales_Data"

DATABASE_URL = f"postgresql://{PG_USER}:{PG_PASSWORD}@{PG_HOST}:{PG_PORT}/{PG_DB}"

DATA_DIR = os.path.join(os.getcwd(), "./Data")

# endregion

# region : Traitement des données

csv_files = [file for file in os.listdir(DATA_DIR) if file.endswith(".csv")]
df_list = []

for file in csv_files:

    path = os.path.join(DATA_DIR, file)
    print(f"Lecture de : {file}")
    df = pd.read_csv(path)

    df = df.dropna()
    df = df[df["Quantity Ordered"].str.isnumeric()]

    df["Quantity Ordered"] = df["Quantity Ordered"].astype(int)
    df["Price Each"] = df["Price Each"].astype(float)

    df.rename(columns={"Product": "product",
                       "Order ID": "order_id",
                       "Price Each": "price_each",
                       "Order Date": "order_date",
                      "Quantity Ordered": "quantity_ordered",
                       "Purchase Address": "purchase_address"}, inplace=True)

    df_list.append(df)

df_all = pd.concat(df_list, ignore_index=True)

# endregion

# region : Chargement des données

engine = create_engine(DATABASE_URL)

with engine.begin() as conn:

    conn.execute(text("DROP TABLE IF EXISTS sales;"))
    df_all.to_sql("sales", con=conn, if_exists="replace", index=False)

print("Données importées avec succès dans PostgreSQL")

# endregion