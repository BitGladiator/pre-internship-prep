import asyncio
import logging

from pathlib import Path

from api_client import fetch_all_users
from data_service import validate_employees, save_employees
from analyzer import analyze_employees


def setup_logging():
    Path("logs").mkdir(parents=True, exist_ok=True)

    logging.basicConfig(
        filename="logs/app.log",
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )


async def main():
    setup_logging()

    logging.info("Application started")

    print("Fetching employee data...")

    raw_users = await fetch_all_users()

    logging.info("Fetched %d records", len(raw_users))

    employees = validate_employees(raw_users)

    logging.info("Validated %d employees", len(employees))

    if not employees:
        print("No valid employee records found.")
        logging.warning("No valid employee records found")
        return

    save_employees(employees, "data/employees.csv")

    analyze_employees("data/employees.csv")

    logging.info("Application completed successfully")


if __name__ == "__main__":
    asyncio.run(main())
