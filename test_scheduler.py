
from datetime import date, timedelta

from agents.scheduler import assign_technician

tomorrow = date.today() + timedelta(days=1)

result = assign_technician(
    visit_id=1,
    appliance="Washing Machine",
    scheduled_date=tomorrow,
    preferred_slot="09:00-11:00"
)

print("\nScheduling Result:")
print(result)
