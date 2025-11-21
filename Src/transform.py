import pandas as pd
import re

def extracting_data_from_dynamo(df):

    df=df.drop_duplicates()

    df["name"]=df["name"].astype(str).str.strip().str.title().str.replace(r'^(mr|mrs|miss|smt|prof|dr|shri)\.?', '', case=False, regex=True)

    df["email"]=df.apply(
        lambda row: f"{row['name'].lower().replace(' ', '')}@gmail.com"
        if pd.isna(row["email"]) else row["email"].lower(),
        axis=1
    )

    df["phone"]=df["phone"].astype(str).str.replace(r"[A-Za-z]", '', regex=True).str.replace(r"\D", "", regex=True)

    df["phone"]=df.apply(
        lambda row: "0000000000" if pd.isna(row["phone"]) else row["phone"],
        axis=1
    )

    df["phone"]=df.apply(
        lambda row: f"({row["phone"][:3]}) {row["phone"][3:6]}-{row["phone"][6:10]}"
        if len(row["phone"]) >= 10 else row["phone"],
        axis=1
    )

    df["registration_date"] = pd.to_datetime(df["registration_date"], errors='coerce')

    df[["first_name", "last_name"]]=(df["name"].astype(str).str.strip().str.split(" ", n=1, expand=True))
    

    df["loyalty_status"]=df["loyalty_status"].astype(str).str.strip()

    df = df[["customer_id", "first_name", "last_name", "address", "email", "phone", "registration_date", "loyalty_status"]]

    df=df.sort_values(by=["customer_id"])

    return df

   