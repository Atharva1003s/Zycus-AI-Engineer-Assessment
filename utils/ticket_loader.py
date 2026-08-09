import json
from pathlib import Path
from datetime import datetime, timedelta


def load_tickets():
    """
    Load all support tickets from tickets.json.
    """

    file_path = (
        Path(__file__).resolve().parent.parent
        / "data"
        / "tickets.json"
    )

    with open(file_path, "r", encoding="utf-8") as file:
        tickets = json.load(file)

    return tickets


def get_recent_tickets(account_id, days=90):
    """
    Get tickets for a specific account from the last N days.
    """

    tickets = load_tickets()

    cutoff_date = datetime.now() - timedelta(days=days)

    recent_tickets = []

    for ticket in tickets:

        # Check whether ticket belongs to the account
        if ticket.get("account_id") != account_id:
            continue

        created_at = ticket.get("created_at")

        if not created_at:
            continue

        try:
            ticket_date = datetime.fromisoformat(
                created_at.replace("Z", "+00:00")
            )

        except ValueError:
            continue

        # Remove timezone information if necessary
        if ticket_date.tzinfo is not None:
            ticket_date = ticket_date.replace(tzinfo=None)

        # Keep only tickets from the last 90 days
        if ticket_date >= cutoff_date:
            recent_tickets.append(ticket)

    return recent_tickets


if __name__ == "__main__":

    account_id = "ACC-3336"

    tickets = get_recent_tickets(account_id)

    print(f"Found {len(tickets)} recent tickets.")

    for ticket in tickets:

        print("\n-----------------------------")

        print("Ticket ID:", ticket.get("ticket_id"))
        print("Created:", ticket.get("created_at"))
        print("Subject:", ticket.get("subject"))
        print("Status:", ticket.get("status"))
        print("Priority:", ticket.get("urgency"))