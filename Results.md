# Shramii Voice AI — Test Results

## 1. Automated Test Summary

**Command:** `pytest -v`

| Metric | Result |
|---|---:|
| Tests collected | 8 |
| Passed | 8 |
| Failed | 0 |
| Execution time | 42.59 seconds |

**Result: 8/8 tests passed.**

Two non-fatal warnings were reported because the Gemini model uses fixed sampling defaults and ignores the configured temperature parameter.

## 2. Assignment Test Cases

| # | Customer behaviour | Expected system behaviour | Verification status |
|---|---|---|---|
| 1 | Presses 7 | Mark response invalid and save it | Passed — automated calling-agent test |
| 2 | Does not answer | Record `no_answer` | Passed — automated calling-agent test |
| 3 | Presses 1, then says "Actually, I will not be home" | Collect details, detect rescheduling intent, and request clarification/human review | Passed — detail-agent test; combined call-to-detail path not separately verified |
| 4 | Says "Come sometime after lunch, maybe" | Detect ambiguous time preference and request clarification/escalation | Passed — automated detail-agent test |
| 5 | Requests an already full slot | Do not double-book; escalate if no technician is available | Passed — decision-agent test using a mocked unavailable scheduler |
| 6 | Reports a burning smell | Mark as urgent and escalate to a human | Passed — automated decision-agent test |
| 7 | Asks for an unknown repair price | Do not invent a price; respond that it is unavailable and escalate | Passed — RAG test and graph escalation test |
| 8 | Says "Do not call me again" | Persist opt-out preference and block future simulated calls | Passed — separate PostgreSQL persistence and full graph verification |

## 3. Additional Component Verification

| Component | Verification |
|---|---|
| Calling Agent | Confirmation, cancellation, rescheduling, invalid input, no answer, and opt-out logic tested |
| Detail Agent | Hindi/English detail extraction and ambiguous responses tested |
| Decision Agent | Scheduling, urgency, and escalation logic tested |
| Technician Scheduler | Technician assignment and slot availability checked |
| Waiting List Agent | Waiting-list customer successfully promoted into a cancelled slot |
| Cancellation Agent | Visit cancellation and replacement workflow executed |
| RAG | Known inspection price answered from knowledge base |
| RAG fallback | Unknown spare-part repair price escalated instead of guessed |
| PostgreSQL | Customer, technician, visit, waiting-list, and call-response persistence verified |
| MongoDB | Transcripts, extracted details, decisions, and human escalation records verified |
| LangGraph | Successful FAQ path, escalation path, and Do Not Call blocking path executed |
| LangSmith | Successful and controlled escalation traces executed |

## 4. Database Verification Evidence

### PostgreSQL

- 10 initial customer records.
- 3 technician records.
- 11 visit records, including a waiting-list promotion.
- 1 cancelled visit.
- Technician assignment and appointment slots stored.
- Unique technician/date/slot index created to prevent duplicate assignments.
- Do Not Call preference persisted for customer C010.

### MongoDB

- Call transcripts stored.
- Extracted customer details stored.
- Agent decisions stored.
- 2 pending human escalation records found during verification.

## 5. Test Limitations

- The full eight-case suite contains unit-level and mocked tests; it is not a complete end-to-end test of all eight scenarios.
- The full slot test uses a mocked scheduler response.
- The combined keypad confirmation followed by a contradictory customer reply has not been independently verified as one complete graph execution.
- Telephony is simulated; no real customer calls were made.
- Human handoff creates a pending escalation record; a live human-review interface is not implemented.

## 6. Conclusion

The current prototype passes all 8 automated tests. The main agent components, database persistence, RAG fallback, technician scheduling, waiting-list promotion, and human escalation paths have also been exercised independently.

The prototype demonstrates the required AI-agent workflow using mock data. Live telephony and production booking-platform integration remain future work.