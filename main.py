from pathlib import Path

from work_orders.analytics import display_analytics
from work_orders.manager import (
    close_work_order,
    create_work_order,
    manage_filters_and_sorting,
    manage_work_order_listing,
    update_work_order,
)
from work_orders.storage import load_work_orders


FILE_PATH = Path(__file__).parent / "data" / "work_orders.json"


def display_menu():
    print("\n====================================")
    print("         WORK ORDER TRACKER")
    print("====================================")
    print("1. Create Work Order")
    print("2. List Work Orders")
    print("3. Update Work Order")
    print("4. Filter Work Orders")
    print("5. Close Work Order")
    print("6. View Analytics")
    print("7. Exit")
    print("====================================")


def main():
    work_orders = load_work_orders(FILE_PATH)

    if work_orders is None:
        print(
            "\nApplication cannot start because the work-order data "
            "could not be loaded."
        )
        raise SystemExit(1)

    while True:
        display_menu()
        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            create_work_order(work_orders, FILE_PATH)

        elif choice == "2":
            manage_work_order_listing(work_orders)

        elif choice == "3":
            order_id = input(
                "\nEnter Work Order ID to update: "
            ).strip()
            update_work_order(work_orders, order_id, FILE_PATH)

        elif choice == "4":
            manage_filters_and_sorting(work_orders)

        elif choice == "5":
            order_id = input(
                "\nEnter Work Order ID to close: "
            ).strip()
            close_work_order(work_orders, order_id, FILE_PATH)

        elif choice == "6":
            display_analytics(work_orders)

        elif choice == "7":
            print("\nThank you for using Work Order Tracker!")
            print("Exiting application...")
            break

        else:
            print("\nInvalid choice!")
            print("Please enter a number between 1 and 7.")


if __name__ == "__main__":
    main()
