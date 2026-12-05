# Work Order Tracker

A small command-line application for creating and managing work orders.
It stores records in a local JSON file and includes filtering, sorting,
analytics, and separate logic-problem exercises.

## Features

- Create, list, search, update, and close work orders.
- Filter by status, priority, or due date; sort by due date, priority, or
  creation date.
- Validate work-order fields and dates.
- Save work orders locally as JSON.
- View counts by status and priority, overdue records, and duplicate IDs.
- Practice ten standalone logic problems with pytest coverage.

## Technologies

- Python 3.9 or newer recommended
- Python standard library
- pytest
- JSON for local data storage

## Project structure

```text
work-order-tracker/
├── data/
│   └── work_orders.json       # Local runtime data; ignored by Git
├── problems/
│   ├── __init__.py
│   └── logic.py
├── tests/
│   └── test_logic.py
├── work_orders/
│   ├── __init__.py
│   ├── analytics.py
│   ├── manager.py
│   ├── storage.py
│   └── validators.py
├── main.py
├── requirements.txt
└── README.md
```

## Setup

From the project root, create and activate a virtual environment, then
install the requirements:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

If `py` is not available, use `python -m venv .venv`. On macOS or Linux,
activate the environment with `source .venv/bin/activate`.

## Run the application

From the project root, run:

```powershell
python main.py
```

Example main menu:

```text
====================================
         WORK ORDER TRACKER
====================================
1. Create Work Order
2. List Work Orders
3. Update Work Order
4. Filter Work Orders
5. Close Work Order
6. View Analytics
7. Exit
====================================
```

## JSON storage

The application reads and writes work orders at `data/work_orders.json`.
If the file is missing, it starts with an empty list and creates the data
directory when it first saves a work order.

Each record uses this shape:

```json
{
  "id": "WO-001",
  "title": "Example equipment repair",
  "description": "Example record for demonstrating the data format",
  "status": "Open",
  "priority": "Medium",
  "created_date": "2026-12-01",
  "due_date": "2026-12-15",
  "closed_date": null
}
```

The runtime data file is ignored by Git to help keep local or real work
order details out of source control. The example above is documentation
only; no separate sample data file is needed.

## Analytics example

Choosing **View Analytics** displays counts for every status and
priority, followed by overdue records and duplicate IDs. Example:

```text
========== WORK ORDER ANALYTICS ==========

Work orders by status:
Open: 2
In Progress: 1
Closed: 1

Work orders by priority:
High: 2
Medium: 1
Low: 1

Overdue work orders:
ID: WO-002 | Title: Example equipment repair | Due Date: 2026-12-01

Duplicate work order IDs:
None
```

## Run tests

With the virtual environment activated, run:

```powershell
python -m pytest -q
```

## What this project practises

- Python functions, loops, conditionals, lists, and dictionaries
- Input validation and exception handling
- JSON file persistence
- Modules and packages
- Filtering, sorting, searching, and basic analytics
- Unit testing with pytest

## Possible future improvements

- Add storage and command-line integration tests.
- Replace JSON storage with a database for multi-user use.
- Add CSV export and richer reporting.
- Improve the command-line experience with a dedicated CLI framework or
  a graphical interface.
