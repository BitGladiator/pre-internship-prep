import csv
from pathlib import Path

from pydantic import ValidationError

from models import Employee


def validate_employees(raw_users: list[dict]) -> list[Employee]:
    valid_employees = []

    for user in raw_users:
        try:
            employee = Employee.model_validate(user)
            valid_employees.append(employee)

        except ValidationError as error:
            print("Invalid employee data:", error)

    return valid_employees


def save_employees(employees: list[Employee], filename: str) -> None:
    file_path = Path(filename)
    file_path.parent.mkdir(parents=True, exist_ok=True)

    with file_path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["ID", "Name", "Email", "Organization"]
        )

        writer.writeheader()

        for employee in employees:
            writer.writerow({
                "ID": employee.id,
                "Name": employee.name,
                "Email": employee.email,
                "Organization": employee.company.name
            })

    print(f"Saved {len(employees)} employees to {filename}")
