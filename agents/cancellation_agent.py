
from agents.waiting_list_agent import fill_cancelled_slot
from database.postgres import get_connection


def cancel_and_replace(state: dict) -> dict:
    visit_id = state.get("visit_id")

    conn = get_connection()

    try:
        with conn.cursor() as cur:
            # Fetch and cancel the existing appointment.
            cur.execute(
                """
                UPDATE visits
                SET visit_status = 'cancelled',
                    technician_id = NULL
                WHERE visit_id = %s
                AND visit_status = 'booked'
                RETURNING appliance, scheduled_date, preferred_slot
                """,
                (visit_id,)
            )

            cancelled_visit = cur.fetchone()

            if not cancelled_visit:
                return {
                    "decision": "cancel_visit",
                    "decision_reason": "Visit not found or already cancelled.",
                    "replacement_result": None,
                    "human_escalation": False
                }

            appliance, scheduled_date, preferred_slot = cancelled_visit

            conn.commit()

        # The technician's slot is now free.
        replacement = fill_cancelled_slot(
            appliance=appliance,
            scheduled_date=scheduled_date,
            preferred_slot=preferred_slot
        )

        return {
            "decision": "cancel_visit",
            "decision_reason": "Appointment cancelled successfully.",
            "replacement_result": replacement,
            "human_escalation": False
        }

    except Exception:
        conn.rollback()
        raise

    finally:
        conn.close()
