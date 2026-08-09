def format_account_context(account, tickets):
    """
    Combine account information and recent ticket information
    into a clean text context for the LLM.
    """

    products = ", ".join(account.get("products", []))

    primary_contact = account.get("primary_contact", {})

    contact_name = primary_contact.get("name", "Not available")
    contact_title = primary_contact.get("title", "Not available")

    escalation_notes = account.get("escalation_notes", [])

    if escalation_notes:
        escalation_text = "\n".join(
            f"- {note}" for note in escalation_notes
        )
    else:
        escalation_text = "None reported"

    nps_score = account.get("nps_score")

    if nps_score is None:
        nps_score = "Not available"

    context = f"""
CUSTOMER ACCOUNT INFORMATION
============================

Account ID: {account.get("account_id")}
Company: {account.get("company")}
TAM: {account.get("tam")}
Plan Tier: {account.get("plan_tier")}
ARR (USD): {account.get("arr_usd")}
Licensed Seats: {account.get("seats_licensed")}
Active Seats: {account.get("seats_active")}

Products: {products}

Health Status: {account.get("health_status")}
Usage Trend: {account.get("usage_trend")}

Open Tickets: {account.get("open_tickets")}
P1 Tickets in Last 30 Days: {account.get("p1_tickets_last_30d")}

Customer Since: {account.get("customer_since")}
Renewal Date: {account.get("renewal_date")}
Last QBR Date: {account.get("last_qbr_date")}

Primary Contact: {contact_name}
Contact Title: {contact_title}

NPS Score: {nps_score}
Last Login: {account.get("last_login_days_ago")} days ago

Active Integrations: {", ".join(account.get("integrations_active", []))}

Region: {account.get("region")}
Industry: {account.get("industry")}

Escalation Notes:
{escalation_text}


RECENT SUPPORT TICKETS — LAST 90 DAYS
=====================================
"""

    if not tickets:
        context += "\nNo support tickets were found in the last 90 days.\n"

    else:

        for ticket in tickets:

            context += f"""
Ticket ID: {ticket.get("ticket_id")}
Created At: {ticket.get("created_at")}
Subject: {ticket.get("subject")}
Product: {ticket.get("product")}
Product Area: {ticket.get("product_area")}
Category: {ticket.get("category")}
Priority: {ticket.get("urgency")}
Status: {ticket.get("status")}
Satisfaction Score: {ticket.get("satisfaction_score")}

Ticket Description:
{ticket.get("body")}

----------------------------------------
"""

    return context




## TEMPORARY TESTING ##

if __name__ == "__main__":

    from utils.account_loader import get_account_by_id
    from utils.ticket_loader import get_recent_tickets

    account_id = "ACC-3336"

    account = get_account_by_id(account_id)
    tickets = get_recent_tickets(account_id)

    context = format_account_context(account, tickets)

    print(context)