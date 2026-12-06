
import csv
import uuid
import re

from pathlib import Path
from datetime import datetime, timezone
from guardrails import check_input


# 1. Project paths

BASE_DIR = Path(__file__).resolve().parent.parent

TICKET_DIR = BASE_DIR / "tickets"
TICKET_DIR.mkdir(exist_ok=True)

TICKET_FILE = TICKET_DIR / "support_tickets.csv"


# 2. Determine ticket priority

def determine_priority(query):

    query = query.lower()

    critical_keywords = [
        "fraud",
        "hacked",
        "unauthorized",
        "stolen",
        "fraudulent"
    ]

    high_keywords = [
        "payment dispute",
        "refund delayed",
        "legal complaint",
        "money deducted"
    ]

    medium_keywords = [
        "complaint",
        "human agent",
        "human",
        "real person"
    ]

    if any(word in query for word in critical_keywords):
        return "Critical"

    if any(word in query for word in high_keywords):
        return "High"

    if any(word in query for word in medium_keywords):
        return "Medium"

    return "Low"


# 3. Generate and save support ticket

def create_ticket(query, reason, intent="unknown"):

    safety = check_input(query)

    if safety["status"] == "blocked":
        raise ValueError("Blocked input cannot be stored.")

    ticket_id = "SS-" + uuid.uuid4().hex[:10].upper()

    ticket = {
        "ticket_id": ticket_id,
        "timestamp": datetime.now(
            timezone.utc
        ).isoformat(),
        "intent": intent,
        "reason": reason,
        "priority": determine_priority(query),
        "status": "Open"
    }

    file_exists = (
        TICKET_FILE.exists()
        and TICKET_FILE.stat().st_size > 0
    )

    with open(
        TICKET_FILE,
        mode="a",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=list(ticket.keys())
        )

        if not file_exists:
            writer.writeheader()

        writer.writerow(ticket)

    return ticket


# 4. Test escalation independently

if __name__ == "__main__":

    test_queries = [
        "My account has been hacked",
        "I have a payment dispute",
        "I want to speak to a human agent"
    ]

    for query in test_queries:

        ticket = create_ticket(
            query=query,
            reason="Human assistance required"
        )

        print("\nCustomer Query:", query)
        print("Ticket Created Successfully!")

        for key, value in ticket.items():
            print(f"{key}: {value}")

    print("\nTickets saved at:", TICKET_FILE)
