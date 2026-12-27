
from database.postgres import get_connection

conn = get_connection()
cur = conn.cursor()

queries = {
    "Customers": "SELECT COUNT(*) FROM customers",
    "Technicians": "SELECT COUNT(*) FROM technicians",
    "Visits": "SELECT COUNT(*) FROM visits",
    "Waiting list": "SELECT COUNT(*) FROM waiting_list"
}

for name, query in queries.items():
    cur.execute(query)
    count = cur.fetchone()[0]
    print(f"{name}: {count}")

print("\nTechnician details:")

cur.execute("""
    SELECT technician_id, name, skills, working_hours
    FROM technicians
    ORDER BY technician_id
""")

for row in cur.fetchall():
    print(row)

cur.close()
conn.close()
