import os
import sys
import json

from dotenv import load_dotenv

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import SystemMessage, HumanMessage


# --------------------------------------------------
# Add project root to Python path
# --------------------------------------------------

PROJECT_ROOT = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

if PROJECT_ROOT not in sys.path:
    sys.path.append(PROJECT_ROOT)


# --------------------------------------------------
# Project imports
# --------------------------------------------------

from utils.account_loader import get_account_by_id
from utils.ticket_loader import get_recent_tickets
from utils.account_context import format_account_context

from prompts.account_health_prompt import ACCOUNT_HEALTH_SYSTEM_PROMPT




# --------------------------------------------------
# Load environment variables
# --------------------------------------------------

load_dotenv()


# --------------------------------------------------
# Initialize Gemini
# --------------------------------------------------

llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    temperature=0
)


# ==================================================
# TASK 2 FUNCTION
# ==================================================

def run_task2(account_id):

    """
    Runs the Customer Account Health & Risk Agent.

    Input:
        account_id -> Customer account ID

    Output:
        AI-generated account health brief
    """

    # --------------------------------------------------
    # 1. Load Account
    # --------------------------------------------------

    account = get_account_by_id(account_id)

    if account is None:
        return {
            "error": f"Account {account_id} not found."
        }


    # --------------------------------------------------
    # 2. Load recent tickets
    # --------------------------------------------------

    tickets = get_recent_tickets(
        account_id,
        days=90
    )


    # --------------------------------------------------
    # 3. Create combined context
    # --------------------------------------------------

    context = format_account_context(
        account,
        tickets
    )


    # --------------------------------------------------
    # 4. Create messages for Gemini
    # --------------------------------------------------

    messages = [

        SystemMessage(
            content=ACCOUNT_HEALTH_SYSTEM_PROMPT
        ),

        HumanMessage(
            content=f"""
Analyze the following customer account.

{context}

Prepare the required account health brief.
"""
        )
    ]


    # --------------------------------------------------
    # 5. Call Gemini
    # --------------------------------------------------

    response = llm.invoke(messages)


    # --------------------------------------------------
    # 6. Return result
    # --------------------------------------------------

    return response.content


# ==================================================
# MANUAL TEST
# ==================================================

if __name__ == "__main__":

    account_id = input(
        "Enter Account ID: "
    ).strip()


    result = run_task2(account_id)


    print("\n")
    print("=" * 70)
    print("ACCOUNT HEALTH BRIEF")
    print("=" * 70)

    print(result)

    print("=" * 70)