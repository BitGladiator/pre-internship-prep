
from pathlib import Path
from collections import Counter, defaultdict, deque
from itertools import islice
import logging


logging.basicConfig(
    filename="app.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def read_employees(filename: str) -> list[tuple[str, str]]:
    file_path = Path(filename)

    if not file_path.exists():
        logging.error("Employee file not found")
        return []

    employees = []

    for line in file_path.read_text().splitlines():
        if "," in line:
            name, department = line.split(",", 1)
            employees.append((name.strip(), department.strip()))

    logging.info("Employee records loaded")

    return employees


def analyze_employees(employees: list[tuple[str, str]]) -> None:


    department_count = Counter(
        department for name, department in employees
    )

    print("EMPLOYEE COUNT BY DEPARTMENT")
    print(department_count)


    department_employees = defaultdict(list)

    for name, department in employees:
        department_employees[department].append(name)

    print("\nEMPLOYEES BY DEPARTMENT")

    for department, names in department_employees.items():
        print(department, ":", names)


    print("\nFIRST THREE EMPLOYEES")
    for employee in islice(employees, 3):
        print(employee)


    tasks = deque(["Generate Report", "Send Email", "Backup Data"])

    print("\nTASK QUEUE")

    while tasks:
        task = tasks.popleft()
        print("Processing:", task)

    logging.info("Employee analysis completed")


if __name__ == "__main__":
    employee_data = read_employees("employees.txt")

    if employee_data:
        analyze_employees(employee_data)
