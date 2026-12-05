from datetime import datetime
import re


def validate_non_empty_text(value, field_name):
    value = value.strip()

    if not value:
        raise ValueError(f"{field_name} cannot be empty.")

    return value


def validate_priority(priority):
    valid_priorities = ["Low", "Medium", "High"]
    priority = priority.strip().title()

    if priority not in valid_priorities:
        raise ValueError(
            "Invalid priority. Choose Low, Medium, or High."
        )

    return priority


def validate_status(status):
    valid_statuses = ["Open", "In Progress", "Closed"]
    status = status.strip().title()

    if status not in valid_statuses:
        raise ValueError(
            "Invalid status. Choose Open, In Progress, or Closed."
        )

    return status


def validate_date(date_text):
    try:
        parsed_date = datetime.strptime(
            date_text.strip(), "%Y-%m-%d"
        ).date()

        if parsed_date.isoformat() != date_text.strip():
            raise ValueError

        return parsed_date

    except ValueError:
        raise ValueError(
            "Invalid date. Please use YYYY-MM-DD (example: 2026-12-10)."
        )


def validate_due_date(due_date, created_date):
    if due_date < created_date:
        raise ValueError(
            "Due date cannot be earlier than the creation date."
        )

    return due_date


def validate_work_order_id(order_id):
    order_id = order_id.strip().upper()

    if not re.fullmatch(r"WO-\d{3,}", order_id):
        raise ValueError(
            "Invalid Work Order ID. Expected format: WO-001."
        )

    return order_id


def validate_unique_work_order_id(order_id, work_orders):
    for order in work_orders:
        if order["id"].upper() == order_id.upper():
            raise ValueError(
                f"Work Order ID {order_id} already exists."
            )

    return True
