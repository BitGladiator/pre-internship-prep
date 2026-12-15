from pydantic import BaseModel, field_validator


class Company(BaseModel):
    name: str


class Employee(BaseModel):
    id: int
    name: str
    email: str
    company: Company

    @field_validator("name")
    @classmethod
    def validate_name(cls, value):
        if not value.strip():
            raise ValueError("Employee name cannot be empty")

        return value.strip()

    @field_validator("email")
    @classmethod
    def validate_email(cls, value):
        if "@" not in value:
            raise ValueError("Invalid email address")

        return value
