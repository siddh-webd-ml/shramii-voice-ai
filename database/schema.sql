
CREATE TABLE IF NOT EXISTS customers (
    customer_id VARCHAR(10) PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    phone VARCHAR(20) NOT NULL UNIQUE,
    do_not_call BOOLEAN NOT NULL DEFAULT FALSE
);

CREATE TABLE IF NOT EXISTS technicians (
    technician_id VARCHAR(10) PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    skills TEXT[] NOT NULL,
    working_hours VARCHAR(20) NOT NULL
);

CREATE TABLE IF NOT EXISTS visits (
    visit_id SERIAL PRIMARY KEY,
    customer_id VARCHAR(10) NOT NULL
        REFERENCES customers(customer_id),
    technician_id VARCHAR(10)
        REFERENCES technicians(technician_id),
    appliance VARCHAR(50) NOT NULL,
    scheduled_date DATE NOT NULL,
    preferred_slot VARCHAR(20),
    visit_status VARCHAR(20) NOT NULL DEFAULT 'booked',
    address TEXT,
    problem_description TEXT
);

CREATE TABLE IF NOT EXISTS waiting_list (
    waiting_id VARCHAR(10) PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    phone VARCHAR(20) NOT NULL,
    appliance VARCHAR(50) NOT NULL,
    preferred_slot VARCHAR(20),
    priority VARCHAR(20) DEFAULT 'normal'
);

CREATE TABLE IF NOT EXISTS call_responses (
    response_id SERIAL PRIMARY KEY,
    visit_id INTEGER REFERENCES visits(visit_id),
    response_type VARCHAR(30) NOT NULL,
    response_value TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
