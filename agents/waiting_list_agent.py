
from database.postgres import get_connection


def fill_cancelled_slot(
    appliance: str,
    scheduled_date,
    preferred_slot: str
) -> dict:

    conn = get_connection()

    try:
        with conn.cursor() as cur:

            # Find a waiting-list customer matching the appliance and slot.
            cur.execute(
                """
                SELECT waiting_id, name, phone, appliance, priority
                FROM waiting_list
                WHERE appliance = %s
                AND preferred_slot = %s
                ORDER BY
                    CASE WHEN priority = 'high' THEN 0 ELSE 1 END,
                    waiting_id
                FOR UPDATE SKIP LOCKED
                LIMIT 1
                """,
                (appliance, preferred_slot)
            )

            customer = cur.fetchone()

            if not customer:
                return {
                    "filled": False,
                    "reason": "No matching waiting-list customer found."
                }

            waiting_id, name, phone, appliance, priority = customer

            # Find an available technician with matching skills.
            cur.execute(
                """
                SELECT t.technician_id, t.name
                FROM technicians t
                WHERE %s = ANY(t.skills)
                AND NOT EXISTS (
                    SELECT 1
                    FROM visits v
                    WHERE v.technician_id = t.technician_id
                    AND v.scheduled_date = %s
                    AND v.preferred_slot = %s
                )
                ORDER BY t.technician_id
                LIMIT 1
                """,
                (appliance, scheduled_date, preferred_slot)
            )

            technician = cur.fetchone()

            if not technician:
                return {
                    "filled": False,
                    "reason": "No available technician for replacement."
                }

            technician_id, technician_name = technician

            # Add waiting-list customer to customers table.
            cur.execute(
                """
                INSERT INTO customers (customer_id, name, phone)
                VALUES (%s, %s, %s)
                ON CONFLICT (customer_id) DO NOTHING
                """,
                (waiting_id, name, phone)
            )

            # Create a new visit using the freed slot.
            cur.execute(
                """
                INSERT INTO visits (
                    customer_id,
                    technician_id,
                    appliance,
                    scheduled_date,
                    preferred_slot,
                    visit_status
                )
                VALUES (%s, %s, %s, %s, %s, 'booked')
                """,
                (
                    waiting_id,
                    technician_id,
                    appliance,
                    scheduled_date,
                    preferred_slot
                )
            )

            # Remove the promoted customer from waiting list.
            cur.execute(
                """
                DELETE FROM waiting_list
                WHERE waiting_id = %s
                """,
                (waiting_id,)
            )

            conn.commit()

            return {
                "filled": True,
                "customer_name": name,
                "technician_name": technician_name,
                "technician_id": technician_id,
                "reason": "Waiting-list customer successfully scheduled."
            }

    except Exception:
        conn.rollback()
        raise

    finally:
        conn.close()
