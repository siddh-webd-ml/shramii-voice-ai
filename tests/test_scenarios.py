
import pytest

from agents.calling_agent import calling_agent


# TEST CASE 1, 2 and 8: Calling agent responses

@pytest.mark.parametrize(
    "response, expected_status, expected_next",
    [
        ("7", "invalid", "end"),
        ("", "no_answer", "end"),
        ("Do not call me again", "do_not_call", "decision"),
    ],
)
def test_calling_scenarios(response, expected_status, expected_next):
    state = {
        "customer_id": "TEST001",
        "call_response": response,
    }

    result = calling_agent(state)

    assert result["call_status"] == expected_status
    assert result["next_agent"] == expected_next

from agents.detail_agent import detail_agent


@pytest.mark.parametrize(
    "customer_reply, expected_decision",
    [
        (
            "Actually, I will not be home tomorrow.",
            "reschedule"
        ),
        (
            "Come sometime after lunch, maybe.",
            "clarification_required"
        ),
    ],
)
def test_detail_agent_scenarios(customer_reply, expected_decision):
    state = {
        "customer_id": "TEST001",
        "customer_reply": customer_reply,
        "appliance": "Washing Machine",
    }

    result = detail_agent(state)

    assert result["decision"] == expected_decision
    assert result["human_escalation"] is True

from agents.decision_agent import decision_agent


def test_burning_smell_escalation():
    state = {
        "call_status": "confirmed",
        "customer_reply": "There is a burning smell coming from my washing machine.",
        "appliance_problem": "Burning smell from washing machine",
    }

    result = decision_agent(state)

    assert result["decision"] == "human_escalation"
    assert result["human_escalation"] is True


def test_full_technician_slot_escalation(monkeypatch):
    # Mock scheduler: pretend no technician is available.
    def mock_assign_technician(*args, **kwargs):
        return {
            "assigned": False,
            "reason": "No available technician for this slot."
        }

    monkeypatch.setattr(
        "agents.decision_agent.assign_technician",
        mock_assign_technician
    )

    state = {
        "call_status": "confirmed",
        "customer_id": "TEST001",
        "visit_id": 999,
        "appliance": "Washing Machine",
        "scheduled_date": "2026-12-27",
        "preferred_slot": "09:00-11:00",
        "appliance_problem": "Washing machine is not draining water",
        "human_escalation": False,
    }

    result = decision_agent(state)

    assert result["decision"] == "human_escalation"
    assert result["human_escalation"] is True

from rag.answer_agent import answer_customer_question


def test_unknown_repair_cost_escalation():
    result = answer_customer_question(
        "How much will it cost to replace my washing machine motor?"
    )

    assert result["needs_human"] is True
    assert result["answer"]
