import pandas as pd


def analyze_employees(filename: str) -> None:
    df = pd.read_csv(filename)

    print("\nEMPLOYEE RECORDS")
    print(df[["ID", "Name", "Organization"]])

    print("\nTOTAL EMPLOYEES")
    print(len(df))

    print("\nEMPLOYEES BY ORGANIZATION")
    print(df.groupby("Organization").size())

    print("\nEMAIL ADDRESSES")
    print(df["Email"])
