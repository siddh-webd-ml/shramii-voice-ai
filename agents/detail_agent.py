
from pydantic import BaseModel, Field
from typing import Optional


class CustomerDetails(BaseModel):
    appliance_problem: str = Field(
        description="Customer's appliance problem in English"
    )

    address_landmark: str = Field(
        description="Customer's address and nearby landmark"
    )

    preferred_slot: Optional[str] = Field(
        description="Preferred visit slot: 09:00-11:00, 11:00-13:00, 13:00-15:00, or 15:00-17:00. Null if unclear."
    )

    language: str = Field(
        description="Language used by customer: Hindi, English, or Hinglish"
    )

    needs_human: bool = Field(
        description="True if information is unclear, contradictory, or needs human assistance"
    )

    reason: str = Field(
        description="Short reason for escalation, or empty string if not needed"
    )

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
import os

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    google_api_key=os.getenv("GEMINI_API_KEY")
)

structured_llm = llm.with_structured_output(CustomerDetails)


def detail_agent(state: dict) -> dict:

    customer_reply = state.get("customer_reply", "")

    prompt = f"""
    You are a customer support agent for a home appliance repair company.

    Extract the following information from the customer's reply.

    Rules:
    1. Understand Hindi, English and Hinglish.
    2. Translate the appliance problem into English.
    3. Extract the address and nearby landmark.
    4. Map preferred time to one of these fixed slots:
       09:00-11:00
       11:00-13:00
       13:00-15:00
       15:00-17:00
    5. If the information is unclear, set needs_human to true.
    6. Never invent missing information.
    7. If the customer says they cannot attend the confirmed visit,
       identify that the visit needs rescheduling.

    Customer reply:
    {customer_reply}
    """

    result = structured_llm.invoke(prompt)

    reply_lower = customer_reply.lower()

    reschedule_keywords = [
        "reschedule",
        "not be home",
        "not available",
        "change the time",
        "kisi aur time",
        "nahi aa paunga",
        "ghar par nahi",
        "time change"
    ]

    uncertain_keywords = [
        "maybe",
        "perhaps",
        "not sure",
        "sometime",
        "kahi bhi",
        "shayad",
        "pata nahi"
    ]

    is_reschedule = any(
        keyword in reply_lower
        for keyword in reschedule_keywords
    )

    is_uncertain = any(
        keyword in reply_lower
        for keyword in uncertain_keywords
    )

    if is_reschedule:
        decision = "reschedule"

    elif is_uncertain:
        decision = "clarification_required"

    else:
        decision = "collect_details"

    return {
        "appliance_problem": result.appliance_problem,
        "address_landmark": result.address_landmark,
        "preferred_slot": result.preferred_slot,
        "human_escalation": result.needs_human,
        "decision_reason": result.reason,
        "decision": decision,
        "next_agent": "decision"
    }
