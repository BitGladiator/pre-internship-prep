
from pydantic import BaseModel, Field, ValidationError, field_validator


class Employee(BaseModel):
    employee_id: int
    name: str = Field(min_length=2)
    age: int = Field(ge=18)
    department: str
    salary: float = Field(gt=0)
    email: str

    @field_validator("name")
    @classmethod
    def validate_name(cls, value):
        if not value.strip():
            raise ValueError("Name cannot be empty")

        return value.strip()

    @field_validator("email")
    @classmethod
    def validate_email(cls, value):
        if "@" not in value:
            raise ValueError("Invalid email address")

        return value


def validate_employee(data: dict) -> None:
    try:
        employee = Employee(**data)

        print("VALID EMPLOYEE")
        print(employee.model_dump())

    except ValidationError as error:
        print("INVALID EMPLOYEE")
        print(error)


if __name__ == "__main__":

    valid_data = {
        "employee_id": 101,
        "name": "Rahul",
        "age": 25,
        "department": "IT",
        "salary": 50000,
        "email": "rahul@gmail.com"
    }

    invalid_data = {
        "employee_id": 102,
        "name": "Priya",
        "age": 16,
        "department": "HR",
        "salary": -1000,
        "email": "priya"
    }

    validate_employee(valid_data)

    print()

    validate_employee(invalid_data)
