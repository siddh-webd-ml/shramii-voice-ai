
from datetime import datetime, timezone

from database.postgres import get_connection
from database.mongodb import get_database


def persist_call(state: dict) -> dict:
    customer_id = state.get("customer_id")
    visit_id = state.get("visit_id")
    call_response = state.get("call_response", "")
    call_status = state.get("call_status", "unknown")
    call_transcript = state.get("call_transcript", "")

    # 1. Save call response and opt-out preference in PostgreSQL
    conn = get_connection()

    try:
        with conn.cursor() as cur:
            cur.execute(
                """
                INSERT INTO call_responses
                (visit_id, response_type, response_value)
                VALUES (%s, %s, %s)
                RETURNING response_id
                """,
                (visit_id, call_status, call_response)
            )

            response_id = cur.fetchone()[0]

            # Permanently save customer's opt-out preference
            if call_status == "do_not_call" and customer_id:
                cur.execute(
                    """
                    UPDATE customers
                    SET do_not_call = TRUE
                    WHERE customer_id = %s
                    """,
                    (customer_id,)
                )

        conn.commit()

    except Exception:
        conn.rollback()
        raise

    finally:
        conn.close()

    # 2. Save transcript and call details in MongoDB
    db = get_database()

    db.call_transcripts.insert_one({
        "customer_id": customer_id,
        "visit_id": visit_id,
        "response_id": response_id,
        "call_response": call_response,
        "call_status": call_status,
        "transcript": call_transcript,
        "created_at": datetime.now(timezone.utc)
    })

    return {}
