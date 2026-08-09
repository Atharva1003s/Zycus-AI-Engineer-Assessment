import os
import sys

from dotenv import load_dotenv

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage, SystemMessage

# Allow imports from project root
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

if PROJECT_ROOT not in sys.path:
    sys.path.append(PROJECT_ROOT)

from prompts.triage_prompt import TRIAGE_SYSTEM_PROMPT
from utils.rag import search_knowledge_base


load_dotenv()


# ============================================================
# LLM
# ============================================================

llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    temperature=0
)


# ============================================================
# TASK 1 FUNCTION
# ============================================================

def run_task1(ticket_subject, ticket_body):

    """
    Runs the Intelligent Ticket Triage Agent.

    Input:
        ticket_subject -> Ticket subject
        ticket_body    -> Ticket description/body

    Output:
        AI-generated triage result
    """

    # --------------------------------------------------------
    # 1. Create ticket text
    # --------------------------------------------------------

    ticket_text = f"""
Subject:
{ticket_subject}

Body:
{ticket_body}
"""


    # --------------------------------------------------------
    # 2. Search Knowledge Base
    # --------------------------------------------------------

    documents = search_knowledge_base(ticket_text)


    # --------------------------------------------------------
    # 3. Create KB context
    # --------------------------------------------------------

    if documents:

        context = "\n\n".join(
            [doc.page_content for doc in documents]
        )

    else:

        context = "No relevant knowledge-base information found."


    # --------------------------------------------------------
    # 4. Create messages
    # --------------------------------------------------------

    messages = [

        SystemMessage(
            content=TRIAGE_SYSTEM_PROMPT
        ),

        HumanMessage(
            content=f"""
Customer Ticket

{ticket_text}


Knowledge Base

{context}
"""
        )
    ]


    # --------------------------------------------------------
    # 5. Call Gemini
    # --------------------------------------------------------

    response = llm.invoke(messages)


    # --------------------------------------------------------
    # 6. Return result
    # --------------------------------------------------------

    return response.content


# ============================================================
# MANUAL TEST
# ============================================================

if __name__ == "__main__":

    ticket_subject = "Dashboard Crash"

    ticket_body = """
Whenever we upload a CSV file,
the dashboard crashes immediately.

This started after version 5.2 update.
"""


    result = run_task1(
        ticket_subject,
        ticket_body
    )


    print("\n")
    print("=" * 60)
    print("TRIAGE RESULT")
    print("=" * 60)

    print(result)

    print("=" * 60)