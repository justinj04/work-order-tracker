import json
from pathlib import Path


def load_work_orders(file_path):
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            work_orders = json.load(file)

            if not isinstance(work_orders, list):
                print(
                    "Error: JSON data must contain a list of work orders."
                )
                return None

            return work_orders

    except FileNotFoundError:
        print("Work-order file not found. Starting with empty data.")
        return []

    except json.JSONDecodeError as error:
        print("\nError: The work_orders.json file contains invalid JSON.")
        print("Details:", error)
        return None

    except OSError as error:
        print(f"\nError reading work orders: {error}")
        return None


def save_work_orders(work_orders, file_path):
    try:
        Path(file_path).parent.mkdir(parents=True, exist_ok=True)

        with open(file_path, "w", encoding="utf-8") as file:
            json.dump(work_orders, file, indent=4)

        return True

    except OSError as error:
        print(f"\nError saving work orders: {error}")
        return False
