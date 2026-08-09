import os
import json


def load_tickets(ticket_path):
    """
    Load support tickets from tickets.json
    """

    with open(ticket_path, "r", encoding="utf-8") as file:
        tickets = json.load(file)

    return tickets


def load_accounts(account_path):
    """
    Load customer accounts from accounts.json
    """

    with open(account_path, "r", encoding="utf-8") as file:
        accounts = json.load(file)

    return accounts


def load_knowledge_base(kb_folder):
    """
    Load every markdown document from the knowledge base.
    """

    documents = []

    for root, dirs, files in os.walk(kb_folder):

        for file in files:

            if file.endswith(".md"):

                file_path = os.path.join(root, file)

                with open(file_path, "r", encoding="utf-8") as f:

                    content = f.read()

                documents.append(
                    {
                        "filename": file,
                        "path": file_path,
                        "content": content
                    }
                )

    return documents