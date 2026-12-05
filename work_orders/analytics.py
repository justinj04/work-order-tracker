from datetime import date


STATUSES = ("Open", "In Progress", "Closed")
PRIORITIES = ("High", "Medium", "Low")


def count_by_status(work_orders):
    counts = {status: 0 for status in STATUSES}

    for order in work_orders:
        status = order["status"]
        if status in counts:
            counts[status] += 1

    return counts


def count_by_priority(work_orders):
    counts = {priority: 0 for priority in PRIORITIES}

    for order in work_orders:
        priority = order["priority"]
        if priority in counts:
            counts[priority] += 1

    return counts


def get_overdue_orders(work_orders, today=None):
    if today is None:
        today = date.today()

    overdue_orders = []
    for order in work_orders:
        if order["status"].casefold() == "closed":
            continue

        due_date = date.fromisoformat(order["due_date"])
        if due_date < today:
            overdue_orders.append(order)

    return overdue_orders


def find_duplicate_ids(work_orders):
    seen_ids = set()
    duplicate_ids = set()
    duplicates = []

    for order in work_orders:
        order_id = order["id"]
        normalized_id = order_id.upper()

        if normalized_id in seen_ids:
            if normalized_id not in duplicate_ids:
                duplicates.append(order_id)
                duplicate_ids.add(normalized_id)
        else:
            seen_ids.add(normalized_id)

    return duplicates


def display_analytics(work_orders, today=None):
    print("\n========== WORK ORDER ANALYTICS ==========")

    print("\nWork orders by status:")
    for status, count in count_by_status(work_orders).items():
        print(f"{status}: {count}")

    print("\nWork orders by priority:")
    for priority, count in count_by_priority(work_orders).items():
        print(f"{priority}: {count}")

    print("\nOverdue work orders:")
    overdue_orders = get_overdue_orders(work_orders, today)
    if overdue_orders:
        for order in overdue_orders:
            print(
                f"ID: {order['id']} | Title: {order['title']} | "
                f"Due Date: {order['due_date']}"
            )
    else:
        print("None")

    print("\nDuplicate work order IDs:")
    duplicate_ids = find_duplicate_ids(work_orders)
    if duplicate_ids:
        for order_id in duplicate_ids:
            print(order_id)
    else:
        print("None")
