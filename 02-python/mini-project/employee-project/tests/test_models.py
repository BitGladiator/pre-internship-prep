import unittest
from pydantic import ValidationError
from models import Employee


class TestEmployeeModel(unittest.TestCase):

    def test_valid_employee(self):
        employee_data = {
            "id": 101,
            "name": "Rahul",
            "email": "rahul@gmail.com",
            "company": {
                "name": "Tech Company"
            }
        }

        employee = Employee.model_validate(employee_data)

        self.assertEqual(employee.id, 101)
        self.assertEqual(employee.name, "Rahul")
        self.assertEqual(employee.company.name, "Tech Company")

    def test_name_is_cleaned(self):
        employee_data = {
            "id": 102,
            "name": "  Priya  ",
            "email": "priya@gmail.com",
            "company": {
                "name": "ABC Company"
            }
        }

        employee = Employee.model_validate(employee_data)

        self.assertEqual(employee.name, "Priya")

    def test_invalid_email(self):
        employee_data = {
            "id": 103,
            "name": "Aman",
            "email": "invalid-email",
            "company": {
                "name": "ABC Company"
            }
        }

        with self.assertRaises(ValidationError):
            Employee.model_validate(employee_data)


if __name__ == "__main__":
    unittest.main()