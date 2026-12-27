
from database.postgres import get_connection


def calling_agent(state: dict) -> dict:
    """
    Checks customer contact preference before processing
    the simulated call response.
    """

    customer_id = state.get("customer_id")

    # 1. Check permanent Do Not Call preference
    if customer_id:
        conn = get_connection()

        try:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    SELECT do_not_call
                    FROM customers
                    WHERE customer_id = %s
                    """,
                    (customer_id,)
                )
                customer = cur.fetchone()

        finally:
            conn.close()

        if customer and customer[0]:
            return {
                "call_status": "blocked_do_not_call",
                "call_transcript": (
                    "Call blocked because customer opted out "
                    "of further calls."
                ),
                "next_agent": "end"
            }

    # 2. Process simulated customer response
    response = state.get("call_response", "").strip().lower()

    if response == "":
        return {
            "call_status": "no_answer",
            "call_transcript": "Customer did not answer the call.",
            "next_agent": "end"
        }

    if response == "1":
        return {
            "call_status": "confirmed",
            "call_transcript": "Customer pressed 1 to confirm the visit.",
            "next_agent": "detail"
        }

    elif response == "2":
        return {
            "call_status": "cancelled",
            "call_transcript": "Customer pressed 2 to cancel the visit.",
            "next_agent": "decision"
        }

    elif response == "3":
        return {
            "call_status": "reschedule",
            "call_transcript": "Customer pressed 3 to reschedule the visit.",
            "next_agent": "detail"
        }

    elif any(phrase in response for phrase in [
        "do not call",
        "don't call",
        "stop calling",
        "don't contact",
        "do not contact",
        "never call"
    ]):
        return {
            "call_status": "do_not_call",
            "call_transcript": "Customer requested no further calls.",
            "next_agent": "decision"
        }

    else:
        return {
            "call_status": "invalid",
            "call_transcript": f"Customer entered an invalid response: {response}",
            "next_agent": "end"
        }
