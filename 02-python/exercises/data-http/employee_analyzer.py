
import pandas as pd
import requests


def analyze_employees(filename):
    df = pd.read_csv(filename)

    print("ALL EMPLOYEES")
    print(df)

    print("\nAVERAGE SALARY")
    print(df["Salary"].mean())

    print("\nEMPLOYEES FROM IT")
    it_employees = df[df["Department"] == "IT"]
    print(it_employees)

    print("\nDEPARTMENT-WISE AVERAGE SALARY")
    print(df.groupby("Department")["Salary"].mean())


def fetch_user():
    url = "https://jsonplaceholder.typicode.com/users/1"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        user = response.json()

        print("\nAPI USER DETAILS")
        print("Name:", user["name"])
        print("Email:", user["email"])

    except requests.exceptions.RequestException as error:
        print("API request failed:", error)


if __name__ == "__main__":
    analyze_employees("employees.csv")
    fetch_user()
