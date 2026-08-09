import json
from pathlib import Path


def load_accounts():
    """
    Load all customer account records from accounts.json.
    """

    file_path = Path(__file__).resolve().parent.parent / "data" / "accounts.json"

    with open(file_path, "r", encoding="utf-8") as file:
        accounts = json.load(file)

    return accounts


def get_account_by_id(account_id):
    """
    Find and return an account using its account_id.
    """

    accounts = load_accounts()

    for account in accounts:
        if account.get("account_id") == account_id:
            return account

    return None


if __name__ == "__main__":
    account = get_account_by_id("ACC-3336")

    if account:
        print("Account found:")
        print(json.dumps(account, indent=4))
    else:
        print("Account not found.")