
from dataclasses import dataclass


@dataclass(frozen=True)
class Employee:
    employee_id: int
    name: str
    department: str
    monthly_salary: float

    @property
    def annual_salary(self) -> float:
        return self.monthly_salary * 12


@dataclass(frozen=True)
class PayrollSummary:
    employee_count: int
    total_monthly_salary: float

    @property
    def average_monthly_salary(self) -> float:
        if self.employee_count == 0:
            return 0.0

        return self.total_monthly_salary / self.employee_count


def calculate_payroll(employees: list[Employee]) -> PayrollSummary:
    total = sum(employee.monthly_salary for employee in employees)

    return PayrollSummary(
        employee_count=len(employees),
        total_monthly_salary=total
    )


if __name__ == "__main__":
    employees: list[Employee] = [
        Employee(101, "Rahul", "IT", 50000.0),
        Employee(102, "Priya", "HR", 40000.0),
        Employee(103, "Aman", "IT", 60000.0)
    ]

    print("EMPLOYEE DETAILS")

    for employee in employees:
        print(employee)
        print("Annual salary:", employee.annual_salary)

    summary = calculate_payroll(employees)

    print("\nPAYROLL SUMMARY")
    print("Employee count:", summary.employee_count)
    print("Total monthly salary:", summary.total_monthly_salary)
    print("Average monthly salary:", summary.average_monthly_salary)

    print("\nEQUALITY CHECK")
    another_rahul = Employee(101, "Rahul", "IT", 50000.0)
    print(employees[0] == another_rahul)
