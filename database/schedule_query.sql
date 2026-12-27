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
WHERE v.scheduled_date = CURRENT_DATE + INTERVAL '1 day'
ORDER BY t.name, v.preferred_slot;