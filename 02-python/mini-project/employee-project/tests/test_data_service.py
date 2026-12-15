import unittest
import tempfile
import csv
from pathlib import Path

from models import Employee
from data_service import validate_employees, save_employees


class TestDataService(unittest.TestCase):

    def test_validate_employees(self):
        raw_users = [
            {
                "id": 101,
                "name": "Rahul",
                "email": "rahul@gmail.com",
                "company": {
                    "name": "Tech Company"
                }
            }
        ]

        employees = validate_employees(raw_users)

        self.assertEqual(len(employees), 1)
        self.assertEqual(employees[0].name, "Rahul")

    def test_invalid_employee_is_skipped(self):
        raw_users = [
            {
                "id": 102,
                "name": "Priya",
                "email": "invalid-email",
                "company": {
                    "name": "ABC Company"
                }
            }
        ]

        employees = validate_employees(raw_users)

        self.assertEqual(len(employees), 0)

    def test_save_employees_to_csv(self):
        employees = [
            Employee(
                id=101,
                name="Rahul",
                email="rahul@gmail.com",
                company={"name": "Tech Company"}
            )
        ]

        with tempfile.TemporaryDirectory() as temp_dir:
            filename = Path(temp_dir) / "employees.csv"

            save_employees(employees, str(filename))

            with filename.open("r", newline="", encoding="utf-8") as file:
                rows = list(csv.DictReader(file))

            self.assertEqual(len(rows), 1)
            self.assertEqual(rows[0]["Name"], "Rahul")
            self.assertEqual(rows[0]["Organization"], "Tech Company")


if __name__ == "__main__":
    unittest.main()