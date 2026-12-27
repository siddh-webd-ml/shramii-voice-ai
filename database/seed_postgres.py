import json
from pathlib import Path
from datetime import date, timedelta

from postgres import get_connection


BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"


def load_json(filename):
    file_path = DATA_DIR / filename

    with open(file_path, "r", encoding="utf-8-sig") as file:
        return json.load(file)


def seed_database():
    customers = load_json("customers.json")
    technicians = load_json("technicians.json")
    waiting_list = load_json("waiting_list.json")

    # Tomorrow's actual date
    tomorrow = date.today() + timedelta(days=1)

    with get_connection() as conn:

        # 1. Insert customers
        for customer in customers:
            conn.execute(
                """
                INSERT INTO customers (customer_id, name, phone)
                VALUES (%s, %s, %s)
                ON CONFLICT (customer_id)
                DO UPDATE SET
                    name = EXCLUDED.name,
                    phone = EXCLUDED.phone
                """,
                (
                    customer["customer_id"],
                    customer["name"],
                    customer["phone"]
                )
            )

        # 2. Insert technicians
        for technician in technicians:
            conn.execute(
                """
                INSERT INTO technicians
                (technician_id, name, skills, working_hours)
                VALUES (%s, %s, %s, %s)
                ON CONFLICT (technician_id)
                DO UPDATE SET
                    name = EXCLUDED.name,
                    skills = EXCLUDED.skills,
                    working_hours = EXCLUDED.working_hours
                """,
                (
                    technician["technician_id"],
                    technician["name"],
                    technician["skills"],
                    technician["working_hours"]
                )
            )

        # 3. Insert visits
        for customer in customers:
            conn.execute(
                """
                INSERT INTO visits
                (customer_id, appliance, scheduled_date,
                 preferred_slot, visit_status)
                SELECT %s, %s, %s, %s, 'booked'
                WHERE NOT EXISTS (
                    SELECT 1 FROM visits
                    WHERE customer_id = %s
                    AND scheduled_date = %s
                )
                """,
                (
                    customer["customer_id"],
                    customer["appliance"],
                    tomorrow,
                    customer["preferred_slot"],
                    customer["customer_id"],
                    tomorrow
                )
            )

        # 4. Insert waiting-list customers
        for person in waiting_list:
            conn.execute(
                """
                INSERT INTO waiting_list
                (waiting_id, name, phone, appliance,
                 preferred_slot, priority)
                VALUES (%s, %s, %s, %s, %s, %s)
                ON CONFLICT (waiting_id)
                DO UPDATE SET
                    name = EXCLUDED.name,
                    phone = EXCLUDED.phone,
                    appliance = EXCLUDED.appliance,
                    preferred_slot = EXCLUDED.preferred_slot,
                    priority = EXCLUDED.priority
                """,
                (
                    person["customer_id"],
                    person["name"],
                    person["phone"],
                    person["appliance"],
                    person["preferred_slot"],
                    person["priority"]
                )
            )

        print("Database seeding completed!")
        print(f"Appointments date: {tomorrow}")


if __name__ == "__main__":
    seed_database()