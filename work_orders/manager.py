from datetime import date, datetime

from work_orders.storage import save_work_orders
from work_orders.validators import (
    validate_date,
    validate_due_date,
    validate_non_empty_text,
    validate_priority,
    validate_status,
    validate_unique_work_order_id,
    validate_work_order_id,
)


def generate_work_order_id(work_orders):
    number = 1

    while True:
        new_id = f"WO-{number:03d}"

        try:
            validate_work_order_id(new_id)
            validate_unique_work_order_id(new_id, work_orders)
            return new_id
        except ValueError:
            number += 1


def create_work_order(work_orders, file_path):
    print("\n========== CREATE WORK ORDER ==========\n")

    while True:
        try:
            title = validate_non_empty_text(
                input("Enter work order title: "), "Title"
            )
            break
        except ValueError as error:
            print("Error:", error)

    while True:
        try:
            description = validate_non_empty_text(
                input("Enter description: "), "Description"
            )
            break
        except ValueError as error:
            print("Error:", error)

    print("\nSelect priority:")
    print("1. Low")
    print("2. Medium")
    print("3. High")
    priority_options = {"1": "Low", "2": "Medium", "3": "High"}

    while True:
        try:
            choice = input("Enter priority: ").strip()
            if choice not in priority_options:
                raise ValueError("Please select 1, 2, or 3.")
            priority = validate_priority(priority_options[choice])
            break
        except ValueError as error:
            print("Error:", error)

    today = date.today()
    while True:
        try:
            due_date = validate_date(
                input("\nEnter due date (YYYY-MM-DD): ")
            )
            validate_due_date(due_date, today)
            break
        except ValueError as error:
            print("Error:", error)

    work_order_id = generate_work_order_id(work_orders)
    new_work_order = {
        "id": work_order_id,
        "title": title,
        "description": description,
        "status": validate_status("Open"),
        "priority": priority,
        "created_date": today.isoformat(),
        "due_date": due_date.isoformat(),
        "closed_date": None,
    }
    work_orders.append(new_work_order)

    if save_work_orders(work_orders, file_path):
        print("\nWork order saved successfully.")
        print("Work Order ID:", new_work_order["id"])
        print("Title:", new_work_order["title"])
        print("Description:", new_work_order["description"])
        print("Status:", new_work_order["status"])
        print("Priority:", new_work_order["priority"])
        print("Created Date:", new_work_order["created_date"])
        print("Due Date:", new_work_order["due_date"])
        print("Closed Date:", new_work_order["closed_date"])
        print("\nWork order created successfully!")
        return new_work_order

    work_orders.remove(new_work_order)
    print("Error: Could not save work order.")
    return None


def list_work_orders(work_orders):
    print("\n========== ALL WORK ORDERS ==========\n")

    if not work_orders:
        print("No work orders found.")
        return

    for order in work_orders:
        print("------------------------------------")
        print("ID       :", order["id"])
        print("Title    :", order["title"])
        print("Status   :", order["status"])
        print("Priority :", order["priority"])
        print("Due Date :", order["due_date"])

    print("------------------------------------")
    print("Total Work Orders:", len(work_orders))


def find_work_order(work_orders, order_id):
    try:
        order_id = validate_work_order_id(order_id)
    except ValueError as error:
        print("Error:", error)
        return None

    for order in work_orders:
        if order["id"].upper() == order_id:
            return order

    return None


def update_work_order(work_orders, order_id, file_path):
    order = find_work_order(work_orders, order_id)

    if order is None:
        print("\nWork order not found!")
        return

    if order["status"] == "Closed":
        print("\nClosed work orders cannot be updated.")
        return

    print("\n========== UPDATE WORK ORDER ==========")
    print("Work Order ID:", order["id"])
    print("Press Enter without typing to keep the existing value.\n")

    print("Current title:", order["title"])
    new_title = input("Enter new title: ").strip()
    if new_title:
        order["title"] = new_title

    print("\nCurrent description:", order["description"])
    new_description = input("Enter new description: ").strip()
    if new_description:
        order["description"] = new_description

    print("\nCurrent priority:", order["priority"])
    print("1. Low")
    print("2. Medium")
    print("3. High")
    priority_options = {"1": "Low", "2": "Medium", "3": "High"}

    while True:
        new_priority = input("Enter new priority (1-3): ").strip()
        if new_priority == "":
            break
        if new_priority in priority_options:
            order["priority"] = priority_options[new_priority]
            break
        print("Invalid priority. Enter 1, 2, or 3.")

    print("\nCurrent due date:", order["due_date"])
    while True:
        new_due_date = input(
            "Enter new due date (YYYY-MM-DD): "
        ).strip()
        if new_due_date == "":
            break

        try:
            parsed_date = datetime.strptime(
                new_due_date, "%Y-%m-%d"
            ).date()
            if parsed_date < date.today():
                print("Due date cannot be earlier than today.")
                continue
            order["due_date"] = parsed_date.isoformat()
            break
        except ValueError:
            print("Invalid date. Use YYYY-MM-DD.")

    print("\nCurrent status:", order["status"])
    print("1. Open")
    print("2. In Progress")
    status_options = {"1": "Open", "2": "In Progress"}

    while True:
        new_status = input("Enter new status (1-2): ").strip()
        if new_status == "":
            break
        if new_status in status_options:
            order["status"] = status_options[new_status]
            break
        print("Invalid status. Enter 1 or 2.")

    print("\nWork order updated successfully!")
    print("Work Order ID:", order["id"])
    print("Title:", order["title"])
    print("Status:", order["status"])
    print("Priority:", order["priority"])
    print("Due Date:", order["due_date"])

    if save_work_orders(work_orders, file_path):
        print("Changes saved successfully.")


def filter_work_orders(work_orders, status=None, priority=None):
    return [
        order
        for order in work_orders
        if (status is None or order["status"] == status)
        and (priority is None or order["priority"] == priority)
    ]


def filter_due_before(work_orders, due_date):
    return [
        order for order in work_orders
        if order["due_date"] < due_date
    ]


def sort_work_orders(work_orders, sort_by):
    if sort_by == "due_date":
        return sorted(work_orders, key=lambda order: order["due_date"])
    if sort_by == "created_date":
        return sorted(work_orders, key=lambda order: order["created_date"])
    if sort_by == "priority":
        priority_order = {"High": 1, "Medium": 2, "Low": 3}
        return sorted(
            work_orders,
            key=lambda order: priority_order[order["priority"]],
        )
    return work_orders


def manage_filters_and_sorting(work_orders):
    while True:
        print("\n========== FILTER & SORT ==========")
        print("1. Filter by Status")
        print("2. Filter by Priority")
        print("3. Filter by Status and Priority")
        print("4. Filter by Due Date")
        print("5. Sort by Due Date")
        print("6. Sort by Priority")
        print("7. Sort by Creation Date")
        print("8. Back to Main Menu")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            try:
                status = validate_status(input(
                    "Enter status (Open / In Progress / Closed): "
                ).strip())
            except ValueError as error:
                print("Error:", error)
                continue
            list_work_orders(filter_work_orders(work_orders, status=status))

        elif choice == "2":
            try:
                priority = validate_priority(input(
                    "Enter priority (Low / Medium / High): "
                ).strip())
            except ValueError as error:
                print("Error:", error)
                continue
            list_work_orders(
                filter_work_orders(work_orders, priority=priority)
            )

        elif choice == "3":
            try:
                status = validate_status(input(
                    "Enter status (Open / In Progress / Closed): "
                ).strip())
                priority = validate_priority(input(
                    "Enter priority (Low / Medium / High): "
                ).strip())
            except ValueError as error:
                print("Error:", error)
                continue
            list_work_orders(filter_work_orders(
                work_orders, status=status, priority=priority
            ))

        elif choice == "4":
            try:
                due_date = validate_date(input(
                    "Show orders due before (YYYY-MM-DD): "
                ).strip())
            except ValueError as error:
                print("Error:", error)
                continue
            list_work_orders(
                filter_due_before(work_orders, due_date.isoformat())
            )

        elif choice == "5":
            print("\nWork orders sorted by due date:")
            list_work_orders(sort_work_orders(work_orders, "due_date"))

        elif choice == "6":
            print("\nWork orders sorted by priority:")
            list_work_orders(sort_work_orders(work_orders, "priority"))

        elif choice == "7":
            print("\nWork orders sorted by creation date:")
            list_work_orders(sort_work_orders(work_orders, "created_date"))

        elif choice == "8":
            break

        else:
            print("Invalid choice. Select 1 to 8.")


def close_work_order(work_orders, order_id, file_path):
    order = find_work_order(work_orders, order_id)

    if order is None:
        print("\nWork order not found!")
        return

    if order["status"] == "Closed":
        print("\nThis work order is already closed.")
        return

    try:
        validate_status("Closed")
    except ValueError as error:
        print("Error:", error)
        return

    order["status"] = "Closed"
    order["closed_date"] = date.today().isoformat()

    print("\n========== WORK ORDER CLOSED ==========")
    print("Work Order ID:", order["id"])
    print("Title:", order["title"])
    print("Status:", order["status"])
    print("Closed Date:", order["closed_date"])

    if save_work_orders(work_orders, file_path):
        print("Closing details saved successfully.")


def manage_work_order_listing(work_orders):
    while True:
        print("\n========== LIST / SEARCH ==========")
        print("1. List All Work Orders")
        print("2. Search Work Order by ID")
        print("3. Back to Main Menu")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            list_work_orders(work_orders)

        elif choice == "2":
            order_id = input(
                "\nEnter Work Order ID (example: WO-001): "
            )
            order = find_work_order(work_orders, order_id)

            if order is not None:
                print("\n========== WORK ORDER FOUND ==========")
                print("ID          :", order["id"])
                print("Title       :", order["title"])
                print("Description :", order["description"])
                print("Status      :", order["status"])
                print("Priority    :", order["priority"])
                print("Created Date:", order["created_date"])
                print("Due Date    :", order["due_date"])
                print("Closed Date :", order["closed_date"])
            else:
                print("\nWork order not found!")
                print("Please check the ID and try again.")

        elif choice == "3":
            break

        else:
            print("\nInvalid choice. Please select 1, 2, or 3.")
