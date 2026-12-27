# Integration Design — Shramii Voice AI

## 1. System Overview

The Voice AI Agent integrates with an existing home-appliance repair booking platform. The booking platform remains the source of truth for appointments, while Shramii manages customer confirmation, detail collection, technician scheduling, and human escalation.

**Proposed architecture (production integration):**

```text
                 BOOKING PLATFORM
                        |
                  Booking API
                        |
                  API Integration
                        |
                  LangGraph Agent
                        |
          +-------------+-------------+
          |             |             |
       Calling        Detail       Decision
        Agent         Agent         Agent
          |             |             |
       Telephony     Gemini LLM    Scheduler
       Provider        + RAG          |
          |             |        PostgreSQL
          |             |        + MongoDB
          +-------------+             |
                        |         Human Review
                   Webhooks           Queue
                        |
                Booking Platform
```

## 2. Proposed API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/v1/visits?date=YYYY-MM-DD` | Fetch tomorrow's booked visits |
| GET | `/api/v1/technicians` | Fetch technician availability and skills |
| POST | `/api/v1/calls/initiate` | Initiate a customer confirmation call |
| POST | `/api/v1/calls/webhook` | Receive call status and keypad responses |
| POST | `/api/v1/visits/{visit_id}/confirm` | Confirm a repair visit |
| PATCH | `/api/v1/visits/{visit_id}` | Update visit details or reschedule |
| POST | `/api/v1/visits/{visit_id}/cancel` | Cancel a visit |
| POST | `/api/v1/escalations` | Create a human-review request |

These are proposed integration contracts, not currently implemented HTTP endpoints.

## 3. Webhook Events

The telephony provider and booking platform communicate asynchronously through webhooks.

| Event | Action |
|---|---|
| `call.completed` | Save the customer's response and transcript |
| `call.no_answer` | Record no-answer status |
| `call.failed` | Log the failure and schedule a retry if permitted |
| `visit.confirmed` | Update the booking status |
| `visit.cancelled` | Release the slot and check the waiting list |
| `visit.rescheduled` | Update the appointment slot |
| `human.escalated` | Notify the human support team |

Webhook requests should be authenticated, validated, and processed idempotently to avoid duplicate updates.

## 4. Database Responsibilities

### PostgreSQL — Transactional Data

| Table | Responsibility |
|---|---|
| `customers` | Customer details and do-not-call preference |
| `visits` | Appointment status, date, slot, technician |
| `technicians` | Technician details, skills, working hours |
| `waiting_list` | Customers waiting for an available slot |
| `call_responses` | Keypad responses and call status |

A unique constraint/index on technician, appointment date, and time slot prevents double booking.

### MongoDB — Agent Activity

| Collection | Responsibility |
|---|---|
| `call_transcripts` | Conversation transcripts and call outcomes |
| `extracted_details` | Structured customer information |
| `agent_decisions` | Decisions and explanations |
| `human_escalations` | Cases waiting for human review |

## 5. Failure Handling

| Failure | System Response |
|---|---|
| Customer does not answer | Save `no_answer`; retry according to configured policy |
| Invalid keypad input | Save response and provide another prompt or end the call |
| Telephony provider unavailable | Log failure and retry with backoff |
| LLM/API timeout | Retry a limited number of times; escalate if unresolved |
| Missing customer details | Ask a clarification question or escalate |
| Unknown repair price | Do not guess; route to human support |
| Burning smell or electrical hazard | Mark urgent and escalate |
| Technician slot unavailable | Check waiting list; otherwise escalate |
| Duplicate webhook | Use event ID/idempotency key to prevent duplicate processing |
| Database unavailable | Do not confirm the booking; log the error and retry safely |
| Customer opted out | Block further call attempts and preserve the preference |

## 6. Booking and Scheduling Safety

1. Check the customer's do-not-call preference before initiating a call.
2. Verify that the visit still exists and is eligible for confirmation.
3. Check technician skill and slot availability before assignment.
4. Use a database transaction and unique constraint to prevent double booking.
5. Promote a compatible waiting-list customer when a slot is released.
6. Escalate unresolved conflicts to a human representative.

## 7. Security and Reliability

- Authenticate API requests and verify webhook signatures.
- Store API keys in environment variables or a secrets manager.
- Use idempotency keys for booking updates and webhook processing.
- Maintain audit logs for calls, scheduling decisions, and escalations.
- Respect customer consent and do-not-call preferences.
- Use retry limits and exponential backoff for transient failures.

**Implementation status:** The current assignment prototype implements the agent workflow, text simulation, database persistence, scheduling logic, RAG, and human-escalation records. The APIs, webhooks, and live telephony integration above describe the proposed production architecture.