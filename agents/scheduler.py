
from database.postgres import get_connection


def assign_technician(
    visit_id: int,
    appliance: str,
    scheduled_date,
    preferred_slot: str
) -> dict:
    """
    Assign an available technician based on appliance skill
    and requested time slot.
    """

    conn = get_connection()

    try:
        with conn.cursor() as cur:

            # Find technicians who have the required skill
            # and are not already booked in this slot.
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
                """,
                (appliance, scheduled_date, preferred_slot)
            )

            technicians = cur.fetchall()

            if not technicians:
                return {
                    "assigned": False,
                    "technician_id": None,
                    "technician_name": None,
                    "reason": "No available technician for this appliance and slot.",
                    "human_escalation": True
                }

            # Try available technicians one by one.
            for technician_id, technician_name in technicians:
                cur.execute(
                    """
                    UPDATE visits
                    SET technician_id = %s,
                        preferred_slot = %s
                    WHERE visit_id = %s
                    AND technician_id IS NULL
                    """,
                    (technician_id, preferred_slot, visit_id)
                )

                if cur.rowcount == 1:
                    conn.commit()

                    return {
                        "assigned": True,
                        "technician_id": technician_id,
                        "technician_name": technician_name,
                        "reason": "Technician assigned successfully.",
                        "human_escalation": False
                    }

            conn.rollback()

            return {
                "assigned": False,
                "technician_id": None,
                "technician_name": None,
                "reason": "Visit was already assigned or slot became unavailable.",
                "human_escalation": True
            }

    except Exception:
        conn.rollback()
        raise

    finally:
        conn.close()
