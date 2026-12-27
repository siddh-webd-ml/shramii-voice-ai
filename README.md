# Shramii — Voice AI Agent for Repair Visit Management

An AI-powered repair visit coordination system built with **LangGraph, LangChain, Gemini, PostgreSQL, MongoDB, and LangSmith**.

The system simulates customer calls, confirms or reschedules repair visits, extracts customer details, assigns technicians, fills cancelled slots from a waiting list, answers FAQ questions using RAG, and escalates uncertain or urgent cases to a human representative.

> **Project scope:** This is a text-based simulation using fictional customer and technician data. Live telephony integration is not implemented.

## 1. Key Features

- Simulated customer calling with confirmation, cancellation, rescheduling, invalid input, and no-answer handling.
- Hindi/English customer detail extraction into structured data.
- Technician assignment based on appliance skills and slot availability.
- Waiting-list promotion when a booked visit is cancelled.
- RAG-based FAQ and inspection-price answers.
- Human escalation for urgent, unclear, or unsupported queries.
- Do-not-call preference stored in PostgreSQL and checked before processing a simulated call.
- PostgreSQL for structured operational data.
- MongoDB for transcripts, extracted details, decisions, and escalation records.
- LangSmith tracing for observing agent execution.

## 2. Tech Stack

| Technology | Purpose |
|---|---|
| Python | Main application |
| LangGraph | Multi-agent workflow and conditional routing |
| LangChain | LLM integration and structured output |
| Gemini | Detail extraction and RAG responses |
| PostgreSQL | Customers, visits, technicians, and call responses |
| MongoDB | Agent logs, transcripts, and escalations |
| LangSmith | Agent tracing and debugging |
| Pydantic | Structured data validation |
| Docker Compose | Local database services |

## 3. Agent Architecture

The system contains three primary agents:

1. **Calling Agent:** Processes the simulated customer response and determines whether the visit is confirmed, cancelled, rescheduled, invalid, or unanswered.
2. **Detail Agent:** Extracts the appliance problem, address landmark, preferred slot, and language.
3. **Decision Agent:** Assigns a technician, processes cancellations, or escalates the case.

Supporting components include the Knowledge Agent, Waiting List Agent, Cancellation Agent, Persistence Agent, and Human Handoff Agent.

### Workflow

```text
                  START
                    |
             Customer Question?
                /       \
              Yes        No
               |          |
          Knowledge     Calling
            Agent        Agent
               |          |
               |      Persist Call
               |          |
               |     Conditional Route
               |       /       \
               |    Detail    Decision
               |      |          |
               |  Persist      Persist
               |  Details     Decision
               |       \         /
               |       Human Handoff?
               |          |
               +-------- END
```

## 4. Database Design

### PostgreSQL — Operational Data

PostgreSQL stores relational data:

- `customers`
- `technicians`
- `visits`
- `waiting_list`
- `call_responses`

A unique partial index prevents the same technician from being assigned to two visits in the same date and time slot.

The `do_not_call` field stores customer opt-out preferences.

### MongoDB — Agent Data

MongoDB stores flexible documents:

- `call_transcripts`
- `extracted_details`
- `agent_decisions`
- `human_escalations`

This separation keeps transactional booking data independent from agent-generated logs.

### Example: Tomorrow's Technician Schedule

```sql
SELECT
    t.technician_id,
    t.name AS technician_name,
    v.visit_id,
    c.customer_id,
    c.name AS customer_name,
    v.appliance,
    v.scheduled_date,
    v.preferred_slot,
    v.visit_status
FROM visits v
JOIN technicians t
    ON v.technician_id = t.technician_id
JOIN customers c
    ON v.customer_id = c.customer_id
WHERE v.scheduled_date =
    (CURRENT_TIMESTAMP AT TIME ZONE 'Asia/Kolkata')::date + 1
    AND v.visit_status = 'booked'
ORDER BY t.name, v.preferred_slot;
```

### Example: Find Pending Human Escalations

```javascript
db.human_escalations.find({
    status: "pending"
}).pretty()
```

## 5. RAG Knowledge Base

The knowledge base is maintained in:

- `rag/faq.md`
- `rag/price_list.md`

The retriever loads these documents, creates embeddings, and retrieves relevant context for customer questions.

The answer agent uses retrieved context to generate a response.

**Important:** The agent must