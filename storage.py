
import json
import shutil
from pathlib import Path

DATA_FILE = Path(__file__).with_name("transactions.json")
BACKUP_FILE = Path(__file__).with_name("transactions_backup.json")


def load_transactions():
    if not DATA_FILE.exists():
        return {}

    try:
        with open(DATA_FILE, "r") as file:
            data = json.load(file)

        if not isinstance(data, dict):
            print("Warning: Transaction data has an invalid format.")
            return {}

        return data

    except json.JSONDecodeError:
        print("Error: transactions.json contains invalid JSON.")
        print("Your original file has not been changed.")
        return {}

    except OSError as error:
        print("Error reading transaction data:", error)
        return {}


def save_transactions(transactions):
    try:
        # Create a backup before replacing existing data
        if DATA_FILE.exists():
            shutil.copy2(DATA_FILE, BACKUP_FILE)

        with open(DATA_FILE, "w") as file:
            json.dump(transactions, file, indent=4)

        print("Transaction data saved successfully.")

    except (OSError, TypeError, ValueError) as error:
        print("Error saving transaction data:", error)

