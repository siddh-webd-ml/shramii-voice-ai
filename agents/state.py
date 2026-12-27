
from typing import TypedDict, Optional


class AgentState(TypedDict, total=False):

    # Customer information
    customer_id: str
    customer_name: str
    visit_id: int

    # Calling Agent
    call_response: str
    call_status: str
    call_transcript: str

    # Detail Agent
    customer_reply: str
    appliance_problem: str
    address_landmark: str
    preferred_slot: str

    # Decision Agent
    decision: str
    decision_reason: str
    human_escalation: bool

    # Workflow control
    next_agent: str

    appliance: str
    scheduled_date: object
    technician_id: str
    technician_name: str
    replacement_result: dict
    customer_question: str
    rag_answer: str
    rag_sources: list
    rag_reason: str
    human_handoff_status: str