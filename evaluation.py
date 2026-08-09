import os
import sys
import json


# ============================================================
# PROJECT ROOT
# ============================================================

PROJECT_ROOT = os.path.dirname(
    os.path.abspath(__file__)
)

if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)


# ============================================================
# IMPORT TEST CASES
# ============================================================

from tests.evaluation_cases import (
    get_task1_test_cases,
    get_task2_test_cases
)


# ============================================================
# IMPORT TASK AGENTS
# ============================================================

from app.task1 import run_task1
from app.task2 import run_task2


# ============================================================
# DATA FILES
# ============================================================

TICKETS_FILE = os.path.join(
    PROJECT_ROOT,
    "data",
    "tickets.json"
)

ACCOUNTS_FILE = os.path.join(
    PROJECT_ROOT,
    "data",
    "accounts.json"
)


# ============================================================
# SAVED RESULTS
# ============================================================

EVALUATION_RESULTS_DIR = os.path.join(
    PROJECT_ROOT,
    "evaluation_results"
)

os.makedirs(
    EVALUATION_RESULTS_DIR,
    exist_ok=True
)


# ============================================================
# LOAD TICKETS
# ============================================================

with open(
    TICKETS_FILE,
    "r",
    encoding="utf-8"
) as f:
    tickets_data = json.load(f)


# ============================================================
# LOAD ACCOUNTS
# ============================================================

with open(
    ACCOUNTS_FILE,
    "r",
    encoding="utf-8"
) as f:
    accounts_data = json.load(f)


# ============================================================
# FIND TICKET
# ============================================================

def find_ticket(ticket_id):

    for ticket in tickets_data:

        if ticket.get("ticket_id") == ticket_id:
            return ticket

    return None


# ============================================================
# FIND ACCOUNT
# ============================================================

def find_account(account_id):

    for account in accounts_data:

        if account.get("account_id") == account_id:
            return account

    return None


# ============================================================
# SAVE RESULT
# ============================================================

def save_evaluation_result(
    filename,
    test_id,
    result
):

    filepath = os.path.join(
        EVALUATION_RESULTS_DIR,
        filename
    )

    if os.path.exists(filepath):

        try:

            with open(
                filepath,
                "r",
                encoding="utf-8"
            ) as f:

                data = json.load(f)

        except Exception:

            data = {}

    else:

        data = {}

    data[test_id] = result

    with open(
        filepath,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            data,
            f,
            indent=4,
            ensure_ascii=False
        )


# ============================================================
# LOAD SAVED RESULT
# ============================================================

def load_evaluation_result(
    filename,
    test_id
):

    filepath = os.path.join(
        EVALUATION_RESULTS_DIR,
        filename
    )

    if not os.path.exists(filepath):
        return None

    try:

        with open(
            filepath,
            "r",
            encoding="utf-8"
        ) as f:

            data = json.load(f)

    except Exception:

        return None

    return data.get(test_id)


# ============================================================
# DETECT GEMINI QUOTA ERROR
# ============================================================

def is_quota_error(error):

    error_text = str(error).lower()

    quota_keywords = [
        "resource_exhausted",
        "429",
        "quota exceeded",
        "generate_content_free_tier_requests"
    ]

    return any(
        keyword in error_text
        for keyword in quota_keywords
    )


# ============================================================
# TASK 1 SCORING
# ============================================================

def score_task1_result(
    test_case,
    ai_result
):

    expected = test_case.get(
        "expected",
        {}
    )

    passed = []
    failed = []

    # --------------------------------------------------------
    # Convert AI result to dictionary
    # --------------------------------------------------------

    if isinstance(ai_result, dict):

        result = ai_result

    else:

        try:

            result = json.loads(
                ai_result
            )

        except Exception:

            cleaned = str(
                ai_result
            ).strip()

            cleaned = (
                cleaned
                .replace("```json", "")
                .replace("```", "")
                .strip()
            )

            try:

                result = json.loads(
                    cleaned
                )

            except Exception:

                return (
                    0,
                    [],
                    list(expected.keys())
                )

    # --------------------------------------------------------
    # Compare fields
    # --------------------------------------------------------

    for field, expected_value in expected.items():

        actual_value = result.get(field)

        if actual_value is None:

            failed.append(field)
            continue

        expected_text = str(
            expected_value
        ).strip().lower()

        actual_text = str(
            actual_value
        ).strip().lower()

        if actual_text == expected_text:

            passed.append(field)

        elif expected_text in actual_text:

            passed.append(field)

        else:

            failed.append(field)

    total = len(passed) + len(failed)

    score = (
        len(passed) / total * 100
        if total > 0
        else 0
    )

    return (
        score,
        passed,
        failed
    )


# ============================================================
# TASK 2 SCORING
# ============================================================

def score_task2_result(
    test_case,
    ai_result
):

    expected = test_case.get(
        "expected",
        {}
    )

    passed = []
    failed = []

    if isinstance(
        ai_result,
        dict
    ):

        ai_text = json.dumps(
            ai_result,
            ensure_ascii=False
        )

    else:

        ai_text = str(
            ai_result
        )

    ai_text_lower = (
        ai_text
        .strip()
        .lower()
    )

    for field, expected_value in expected.items():

        expected_text = str(
            expected_value
        ).strip().lower()

        if expected_text in ai_text_lower:

            passed.append(field)

        else:

            failed.append(field)

    total = len(passed) + len(failed)

    score = (
        len(passed) / total * 100
        if total > 0
        else 0
    )

    return (
        score,
        passed,
        failed
    )


# ============================================================
# TASK 1 EVALUATION
# ============================================================

def run_task1_evaluation():

    print()
    print("=" * 70)
    print("TASK 1 AUTOMATED EVALUATION")
    print("=" * 70)

    test_cases = get_task1_test_cases()

    total_score = 0
    completed_tests = 0

    quota_exhausted = False

    for case in test_cases:

        test_id = case["test_id"]
        ticket_id = case["ticket_id"]

        print()
        print("-" * 70)

        print(
            f"{test_id} | "
            f"{ticket_id} | "
            f"{case['name']}"
        )

        print("-" * 70)

        ticket = find_ticket(ticket_id)

        if ticket is None:

            print("❌ Ticket not found")
            continue

        subject = ticket.get(
            "subject",
            ""
        )

        body = ticket.get(
            "description",
            ""
        )

        print(
            f"Subject: {subject}"
        )

        # ----------------------------------------------------
        # SAVED RESULT
        # ----------------------------------------------------

        saved_result = load_evaluation_result(
            "task1_results.json",
            test_id
        )

        if saved_result is not None:

            print()
            print("♻ Using saved AI result...")

            ai_result = saved_result

        else:

            if quota_exhausted:

                print()
                print(
                    "⏭ Skipped because Gemini quota "
                    "is exhausted."
                )

                continue

            print()
            print("🤖 Calling Gemini...")

            try:

                ai_result = run_task1(
                    subject,
                    body
                )

                save_evaluation_result(
                    "task1_results.json",
                    test_id,
                    ai_result
                )

            except Exception as e:

                print()
                print(
                    f"❌ Gemini/API error: {e}"
                )

                if is_quota_error(e):

                    print()
                    print(
                        "🚫 Gemini quota is exhausted."
                    )

                    print(
                        "Stopping new Gemini calls "
                        "for Task 1."
                    )

                    quota_exhausted = True

                continue

        # ----------------------------------------------------
        # SCORE
        # ----------------------------------------------------

        score, passed, failed = score_task1_result(
            case,
            ai_result
        )

        total_score += score
        completed_tests += 1

        print()
        print("Expected fields:")

        for key, value in case["expected"].items():

            print(
                f"{key}: {value}"
            )

        print()
        print("Passed:")

        if passed:

            for item in passed:

                print(
                    f"✅ {item}"
                )

        else:

            print("None")

        print()
        print("Failed:")

        if failed:

            for item in failed:

                print(
                    f"❌ {item}"
                )

        else:

            print("None")

        print()
        print(
            f"Score: {score:.2f}%"
        )

    # --------------------------------------------------------
    # FINAL SCORE
    # --------------------------------------------------------

    average_score = (
        total_score / completed_tests
        if completed_tests > 0
        else 0
    )

    print()
    print("=" * 70)
    print("TASK 1 FINAL SCORE")
    print("=" * 70)

    print(
        f"Total test cases: {len(test_cases)}"
    )

    print(
        f"Completed: {completed_tests}"
    )

    print(
        f"Not executed: "
        f"{len(test_cases) - completed_tests}"
    )

    print(
        f"Average score: {average_score:.2f}%"
    )

    print("=" * 70)


# ============================================================
# TASK 2 EVALUATION
# ============================================================

def run_task2_evaluation():

    print()
    print("=" * 70)
    print("TASK 2 AUTOMATED EVALUATION")
    print("=" * 70)

    test_cases = get_task2_test_cases()

    total_score = 0
    completed_tests = 0

    quota_exhausted = False

    for case in test_cases:

        test_id = case["test_id"]
        account_id = case["account_id"]

        print()
        print("-" * 70)

        print(
            f"{test_id} | "
            f"{account_id} | "
            f"{case['name']}"
        )

        print("-" * 70)

        account = find_account(account_id)

        if account is None:

            print("❌ Account not found")
            continue

        print(
            f"Company: "
            f"{account.get('company')}"
        )

        # ----------------------------------------------------
        # SAVED RESULT
        # ----------------------------------------------------

        saved_result = load_evaluation_result(
            "task2_results.json",
            test_id
        )

        if saved_result is not None:

            print()
            print("♻ Using saved AI result...")

            ai_result = saved_result

        else:

            if quota_exhausted:

                print()
                print(
                    "⏭ Skipped because Gemini quota "
                    "is exhausted."
                )

                continue

            print()
            print("🤖 Calling Gemini...")

            try:

                ai_result = run_task2(
                    account_id
                )

                save_evaluation_result(
                    "task2_results.json",
                    test_id,
                    ai_result
                )

            except Exception as e:

                print()
                print(
                    f"❌ Gemini/API error: {e}"
                )

                if is_quota_error(e):

                    print()
                    print(
                        "🚫 Gemini quota is exhausted."
                    )

                    print(
                        "Stopping new Gemini calls "
                        "for Task 2."
                    )

                    quota_exhausted = True

                continue

        # ----------------------------------------------------
        # SCORE
        # ----------------------------------------------------

        score, passed, failed = score_task2_result(
            case,
            ai_result
        )

        total_score += score
        completed_tests += 1

        print()
        print("Expected fields:")

        for key, value in case["expected"].items():

            print(
                f"{key}: {value}"
            )

        print()
        print("Passed:")

        if passed:

            for item in passed:

                print(
                    f"✅ {item}"
                )

        else:

            print("None")

        print()
        print("Failed:")

        if failed:

            for item in failed:

                print(
                    f"❌ {item}"
                )

        else:

            print("None")

        print()
        print(
            f"Score: {score:.2f}%"
        )

    # --------------------------------------------------------
    # FINAL SCORE
    # --------------------------------------------------------

    average_score = (
        total_score / completed_tests
        if completed_tests > 0
        else 0
    )

    print()
    print("=" * 70)
    print("TASK 2 FINAL SCORE")
    print("=" * 70)

    print(
        f"Total test cases: {len(test_cases)}"
    )

    print(
        f"Completed: {completed_tests}"
    )

    print(
        f"Not executed: "
        f"{len(test_cases) - completed_tests}"
    )

    print(
        f"Average score: {average_score:.2f}%"
    )

    print("=" * 70)


# ============================================================
# MAIN
# ============================================================

if __name__ == "__main__":

    print()
    print("=" * 70)
    print("ZYCUS AI ASSESSMENT EVALUATION")
    print("=" * 70)

    run_task1_evaluation()

    run_task2_evaluation()

    print()
    print("=" * 70)
    print("EVALUATION FINISHED")
    print("=" * 70)

    print()
    print(
        "Saved results directory:"
    )

    print(
        EVALUATION_RESULTS_DIR
    )