from mongodb import get_database


def seed_mongodb():
    db = get_database()

    # Create collections if they don't exist
    collections = [
        "call_transcripts",
        "extracted_details",
        "agent_decisions"
    ]

    for collection in collections:
        if collection not in db.list_collection_names():
            db.create_collection(collection)

    # Sample transcript
    db.call_transcripts.update_one(
        {"call_id": "CALL001"},
        {
            "$set": {
                "call_id": "CALL001",
                "customer_id": "C001",
                "transcript": "Yes, I confirm tomorrow's visit.",
                "language": "English",
                "call_status": "answered"
            }
        },
        upsert=True
    )

    # Sample extracted customer details
    db.extracted_details.update_one(
        {"call_id": "CALL001"},
        {
            "$set": {
                "call_id": "CALL001",
                "customer_id": "C001",
                "appliance_problem": "Washing machine not draining",
                "address_landmark": "Near City Mall",
                "preferred_slot": "09:00-11:00",
                "language": "English"
            }
        },
        upsert=True
    )

    # Sample agent decision
    db.agent_decisions.update_one(
        {"call_id": "CALL001"},
        {
            "$set": {
                "call_id": "CALL001",
                "customer_id": "C001",
                "decision": "confirmed",
                "reason": "Customer confirmed the scheduled visit.",
                "human_escalation": False
            }
        },
        upsert=True
    )

    # Index for finding human escalations
    db.agent_decisions.create_index("human_escalation")

    print("MongoDB setup completed!")
    print("Collections:", db.list_collection_names())


if __name__ == "__main__":
    seed_mongodb()