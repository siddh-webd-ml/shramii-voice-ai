
from datetime import date

from agents.waiting_list_agent import fill_cancelled_slot

result = fill_cancelled_slot(
    appliance="Washing Machine",
    scheduled_date=date(2026, 12, 27),
    preferred_slot="13:00-15:00"
)

print("\nWaiting List Result:")
print(result)
