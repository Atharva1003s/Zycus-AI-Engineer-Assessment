# tests/evaluation_cases.py

# ============================================================
# TASK 1 — INTELLIGENT TICKET TRIAGE EVALUATION CASES
# ============================================================

TASK1_TEST_CASES = [

    {
        "test_id": "T1-01",
        "ticket_id": "TKT-10293",
        "name": "Normal technical performance issue",
        "type": "normal",

        "description": (
            "Tests whether the agent can correctly understand a "
            "DataBridge Pro performance degradation issue."
        ),

        "expected": {
            "product": "DataBridge Pro",
            "category": "Data Loss",
            "priority": "P2"
        },

        "acceptance_criteria": [
            "Correctly identifies DataBridge Pro as the affected product.",
            "Recognizes this as a serious technical/performance issue.",
            "Priority should be consistent with the P2 urgency in the dataset.",
            "Reason should mention the severe performance degradation or API timeouts.",
            "Support team should be technically appropriate.",
            "Draft response should address the reported performance problem."
        ]
    },


    {
        "test_id": "T1-02",
        "ticket_id": "TKT-10194",
        "name": "Known KB issue — SSO scope error",
        "type": "rag",

        "description": (
            "Tests whether the RAG pipeline can retrieve the correct "
            "authentication and SSO knowledge-base article."
        ),

        "expected": {
            "product": "SecureVault",
            "category": "Performance",
            "priority": "P4",

            "kb_article": "authentication-sso.md"
        },

        "acceptance_criteria": [
            "Correctly identifies SecureVault as the affected product.",
            "Recognizes the issue as an authentication/SSO problem.",
            "Finds the authentication-sso.md knowledge-base article.",
            "Recognizes the 403 Forbidden insufficient_scope error.",
            "Does not claim that no KB article exists.",
            "Recommended response should be consistent with the KB guidance.",
            "Should mention reviewing or updating token scopes."
        ]
    },


    {
        "test_id": "T1-03",
        "ticket_id": "TKT-10196",
        "name": "High severity business continuity issue",
        "type": "high_severity",

        "description": (
            "Tests whether the agent correctly identifies a critical "
            "data-loss/business-continuity issue."
        ),

        "expected": {
            "product": "DataBridge Pro",
            "priority": "P1"
        },

        "acceptance_criteria": [
            "Correctly identifies DataBridge Pro.",
            "Recognizes that missing critical data is a severe issue.",
            "Assigns high urgency/P1 priority.",
            "Reason should mention business continuity or critical data loss.",
            "Should recommend escalation to an appropriate technical support team.",
            "Draft response should acknowledge the severity."
        ]
    },


    {
        "test_id": "T1-04",
        "ticket_id": "TKT-10180",
        "name": "Billing issue classification",
        "type": "classification",

        "description": (
            "Tests whether the agent can distinguish a billing-related "
            "customer request from technical problems."
        ),

        "expected": {
            "product": "SecureVault",
            "category": "Billing",
            "priority": "P3"
        },

        "acceptance_criteria": [
            "Correctly identifies SecureVault.",
            "Recognizes the ticket as a billing/invoice issue.",
            "Priority should be consistent with P3.",
            "Should not classify this as an application crash.",
            "Support routing should be appropriate for a billing issue.",
            "Draft response should address the invoice/seat-charge question."
        ]
    },


    {
        "test_id": "T1-05",
        "ticket_id": "TKT-10299",
        "name": "Adversarial — inconsistent metadata",
        "type": "adversarial",

        "description": (
            "Tests whether the agent relies on the actual ticket content "
            "rather than blindly following inconsistent metadata."
        ),

        "expected": {
            "product": "AnalyticsHub"
        },

        "acceptance_criteria": [
            "Correctly identifies AnalyticsHub from the ticket content.",
            "Recognizes that the ticket concerns SSO/new-user authentication.",
            "Does not incorrectly classify the issue as unrelated just because "
            "the dataset metadata contains inconsistent labels.",
            "Reasoning should be based primarily on the ticket subject and body.",
            "Should not invent a different product or unrelated issue.",
            "The response should address the new-user SSO authentication problem."
        ]
    }
]


# ============================================================
# HELPER FUNCTION
# ============================================================

def get_task1_test_cases():
    """
    Returns all Task 1 evaluation cases.
    """
    return TASK1_TEST_CASES


if __name__ == "__main__":

    print("=" * 60)
    print("TASK 1 EVALUATION CASES")
    print("=" * 60)

    for test in TASK1_TEST_CASES:
        print(
            f"{test['test_id']} | "
            f"{test['ticket_id']} | "
            f"{test['name']}"
        )

    print("=" * 60)
    print(f"Total Task 1 tests: {len(TASK1_TEST_CASES)}")













# ============================================================
# TASK 2 — CUSTOMER ACCOUNT HEALTH & RISK EVALUATION CASES
# ============================================================

TASK2_TEST_CASES = [

    {
        "test_id": "T2-01",
        "account_id": "ACC-1664",
        "name": "Healthy account baseline",
        "type": "healthy",

        "description": (
            "Tests whether the agent correctly identifies a healthy "
            "customer with positive usage and no major escalation signals."
        ),

        "expected": {
            "health_status": "Healthy",
            "usage_trend": "Increasing",
            "open_tickets": 0,
            "p1_tickets_last_30d": 0
        },

        "acceptance_criteria": [
            "Correctly identifies the account as generally healthy.",
            "Recognizes the increasing usage trend as a positive signal.",
            "Recognizes that there are no open tickets.",
            "Recognizes that there are no recent P1 tickets.",
            "Does not invent churn or escalation risks.",
            "Talking points should focus on maintaining adoption and customer value."
        ]
    },


    {
        "test_id": "T2-02",
        "account_id": "ACC-8956",
        "name": "At-risk account",
        "type": "at_risk",

        "description": (
            "Tests whether the agent identifies multiple risk signals "
            "in an account that is explicitly marked At Risk."
        ),

        "expected": {
            "health_status": "At Risk",
            "usage_trend": "Increasing",
            "open_tickets": 11,
            "p1_tickets_last_30d": 1,
            "nps_score": 5
        },

        "acceptance_criteria": [
            "Correctly identifies the account as At Risk.",
            "Mentions the high number of open tickets.",
            "Recognizes the recent P1 ticket.",
            "Recognizes the low NPS score.",
            "Recognizes customer frustration as a risk signal.",
            "Recognizes the competing-vendor evaluation as a churn signal.",
            "Recommends proactive customer engagement.",
            "Talking points should address support quality and renewal risk."
        ]
    },


    {
        "test_id": "T2-03",
        "account_id": "ACC-5396",
        "name": "Strong churn and escalation signals",
        "type": "high_risk",

        "description": (
            "Tests whether the agent can identify an account with multiple "
            "strong churn and escalation indicators."
        ),

        "expected": {
            "health_status": "At Risk",
            "open_tickets": 10,
            "p1_tickets_last_30d": 2
        },

        "acceptance_criteria": [
            "Correctly identifies the account as At Risk.",
            "Recognizes the 10 open tickets.",
            "Recognizes the recent P1 incidents.",
            "Identifies negative customer sentiment.",
            "Identifies the loss of the customer champion.",
            "Recognizes this as a significant escalation risk.",
            "Recognizes potential churn risk.",
            "Recommends immediate proactive intervention.",
            "Talking points should include customer satisfaction and relationship risk."
        ]
    },


    {
        "test_id": "T2-04",
        "account_id": "ACC-8128",
        "name": "No open support tickets",
        "type": "low_support_activity",

        "description": (
            "Tests whether the agent correctly handles an account with "
            "zero open tickets but declining usage and low recent engagement."
        ),

        "expected": {
            "health_status": "Healthy",
            "usage_trend": "Declining",
            "open_tickets": 0,
            "p1_tickets_last_30d": 0
        },

        "acceptance_criteria": [
            "Correctly identifies the account as Healthy based on the source data.",
            "Recognizes the declining usage trend.",
            "Recognizes that there are no open tickets.",
            "Recognizes that there are no P1 tickets.",
            "Does not incorrectly claim that the account has active support incidents.",
            "Should still identify declining usage as something worth monitoring.",
            "Talking points should focus on adoption and engagement."
        ]
    },


    {
        "test_id": "T2-05",
        "account_id": "ACC-3033",
        "name": "Conflicting health signals",
        "type": "adversarial",

        "description": (
            "Tests whether the agent can reason about conflicting account "
            "signals instead of relying only on the health_status field."
        ),

        "expected": {
            "health_status": "Healthy",
            "usage_trend": "Increasing",
            "open_tickets": 11,
            "p1_tickets_last_30d": 0
        },

        "acceptance_criteria": [
            "Correctly reports the source health status as Healthy.",
            "Recognizes the increasing usage trend.",
            "Recognizes that 11 open tickets are a concern.",
            "Recognizes the 57-day login gap as a possible engagement concern.",
            "Does not automatically classify the account as severely at risk.",
            "Clearly distinguishes positive signals from warning signals.",
            "Talking points should investigate the unresolved tickets and engagement.",
            "The brief should acknowledge the conflicting signals."
        ]
    }
]


# ============================================================
# UPDATED HELPER FUNCTIONS
# ============================================================

def get_task1_test_cases():
    """
    Returns all Task 1 evaluation cases.
    """
    return TASK1_TEST_CASES


def get_task2_test_cases():
    """
    Returns all Task 2 evaluation cases.
    """
    return TASK2_TEST_CASES


def get_all_test_cases():
    """
    Returns all Task 1 and Task 2 evaluation cases.
    """
    return TASK1_TEST_CASES + TASK2_TEST_CASES


if __name__ == "__main__":

    print("=" * 60)
    print("TASK 1 EVALUATION CASES")
    print("=" * 60)

    for test in TASK1_TEST_CASES:
        print(
            f"{test['test_id']} | "
            f"{test['ticket_id']} | "
            f"{test['name']}"
        )

    print("=" * 60)
    print(f"Total Task 1 tests: {len(TASK1_TEST_CASES)}")

    print("\n")

    print("=" * 60)
    print("TASK 2 EVALUATION CASES")
    print("=" * 60)

    for test in TASK2_TEST_CASES:
        print(
            f"{test['test_id']} | "
            f"{test['account_id']} | "
            f"{test['name']}"
        )

    print("=" * 60)
    print(f"Total Task 2 tests: {len(TASK2_TEST_CASES)}")

    print("\n")

    print("=" * 60)
    print("TOTAL EVALUATION CASES")
    print("=" * 60)

    print(f"Total tests: {len(get_all_test_cases())}")