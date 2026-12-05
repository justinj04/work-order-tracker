# Python Work Order Tracker --- Step-by-Step Execution Plan

> **Project type:** Beginner-friendly, CLI-based Python application\
> **Goal:** Build a practical Work Order Tracker while practising Python
> fundamentals, collections, functions, modules, JSON, exceptions,
> algorithms, and pytest.\
> **Approach:** Build one small feature at a time. Write the code
> yourself, run it, test it manually, and only then move to the next
> step.

------------------------------------------------------------------------

## 1. Project overview

The Work Order Tracker will be a command-line application for recording
and managing work orders.

A work order represents a task or job that needs to be completed. Each
order will have:

  Field            Example                       Purpose
  ---------------- ----------------------------- -----------------------------------
  `id`             `WO-001`                      Unique identifier
  `title`          `Repair office printer`       Short description
  `description`    `Printer is not responding`   More detail
  `status`         `Open`                        Current progress
  `priority`       `High`                        Importance
  `created_date`   `2026-12-04`                  Date created
  `due_date`       `2026-12-10`                  Target completion date
  `closed_date`    `null`                        Date completed; null until closed

### Status values

Use these three values initially:

-   `Open`
-   `In Progress`
-   `Closed`

### Priority values

Use these three values initially:

-   `Low`
-   `Medium`
-   `High`

Keep the first version simple. You can add users, departments,
assignment, or a database later, but they are not required for this
project.

------------------------------------------------------------------------

## 2. What you will practise

By the end of the project, you should be able to demonstrate:

-   Variables, data types, operators, conditions, and loops
-   Lists and dictionaries for storing and manipulating records
-   String methods and input normalisation
-   Functions, parameters, return values, and reusable code
-   Searching, filtering, sorting, and counting
-   Reading and writing JSON files
-   `try` / `except` and meaningful validation errors
-   Importing code from separate Python modules
-   Working with dates using `datetime`
-   Writing and running tests with `pytest`

------------------------------------------------------------------------

## 3. Suggested project folder structure

Create a folder named `work-order-tracker`.

Build the structure gradually. Do not create every file at the beginning
just to fill the folders.

``` text
work-order-tracker/
│
├── main.py
├── data/
│   └── work_orders.json
│
├── work_orders/
│   ├── __init__.py
│   ├── manager.py
│   ├── storage.py
│   ├── validators.py
│   └── analytics.py
│
├── problems/
│   ├── __init__.py
│   ├── strings.py
│   ├── collections.py
│   └── searching_sorting.py
│
├── tests/
│   ├── __init__.py
│   ├── test_manager.py
│   ├── test_validators.py
│   ├── test_analytics.py
│   └── test_problems.py
│
├── requirements.txt
├── .gitignore
└── README.md
```

### Responsibility of each file

  -----------------------------------------------------------------------
  File                                Responsibility
  ----------------------------------- -----------------------------------
  `main.py`                           Starts the application and displays
                                      the menu

  `manager.py`                        Creates, lists, updates, filters,
                                      and closes work orders

  `storage.py`                        Loads data from JSON and saves data
                                      to JSON

  `validators.py`                     Validates IDs, titles, status,
                                      priority, and dates

  `analytics.py`                      Calculates summaries and identifies
                                      overdue orders and duplicate IDs

  `problems/`                         Contains your 10 or more
                                      independent logic problems

  `tests/`                            Contains automated pytest tests

  `data/work_orders.json`             Stores work-order records between
                                      application runs
  -----------------------------------------------------------------------

Keep business logic out of `main.py`. The menu should call functions
from your modules rather than contain all the application logic itself.

------------------------------------------------------------------------

# 4. Execution roadmap

Work through the phases in order. Each phase has a goal, tasks, concepts
to practise, and a completion checklist.

## Phase 0 --- Prepare your development environment

**Goal:** Set up the project and confirm that Python works.

### Tasks

1.  Create the `work-order-tracker` project folder.

2.  Open it in VS Code.

3.  Open the integrated terminal.

4.  Create a virtual environment:

    ``` bash
    python -m venv .venv
    ```

5.  Activate it on Windows Command Prompt:

    ``` cmd
    .venv\Scripts\activate
    ```

    For PowerShell:

    ``` powershell
    .\.venv\Scripts\Activate.ps1
    ```

6.  Check the Python version:

    ``` bash
    python --version
    ```

7.  Install pytest:

    ``` bash
    python -m pip install pytest
    ```

8.  Create `requirements.txt` and record the test dependency:

    ``` text
    pytest
    ```

9.  Create a basic `main.py` that prints a welcome message.

10. Run it:

    ``` bash
    python main.py
    ```

### Concepts to revise

-   Python installation and virtual environments
-   Running Python files
-   `pip`
-   Basic project folders and files

### Completion checklist

-   [ ] Project folder created
-   [ ] Virtual environment created and activated
-   [ ] pytest installed
-   [ ] `main.py` runs successfully
-   [ ] `requirements.txt` created

------------------------------------------------------------------------

## Phase 1 --- Understand the work-order data model

**Goal:** Represent one work order using a Python dictionary and
multiple work orders using a list.

### Tasks

1.  Create one dictionary representing a work order.
2.  Add all the fields listed in the project overview.
3.  Create a list containing at least three work-order dictionaries.
4.  Print the complete list.
5.  Access individual values using dictionary keys.
6.  Loop through the list and print each order's ID and title.
7.  Practise changing a dictionary value.
8.  Practise adding a new key and deleting a key.
9.  Check whether a particular ID exists in the list.

### Example data shape

Use this as a guide for the structure, not as a complete application:

``` python
work_order = {
    "id": "WO-001",
    "title": "Repair office printer",
    "description": "Printer is not responding",
    "status": "Open",
    "priority": "High",
    "created_date": "2026-12-04",
    "due_date": "2026-12-10",
    "closed_date": None
}
```

### Concepts to practise

-   Dictionaries and key-value pairs
-   Lists of dictionaries
-   Indexing and iteration
-   `if` conditions
-   `in` membership checks
-   `None`

### Completion checklist

-   [ ] One work order represented as a dictionary
-   [ ] At least three orders stored in a list
-   [ ] Can access and update dictionary values
-   [ ] Can loop through all orders
-   [ ] Can check whether an ID exists

------------------------------------------------------------------------

## Phase 2 --- Build the basic CLI menu

**Goal:** Create a menu that accepts a user's choice and responds
correctly.

### Tasks

1.  Display an application title.

2.  Display these menu options:

    ``` text
    ===== WORK ORDER TRACKER =====

    1. Create work order
    2. List work orders
    3. Update work order
    4. Filter work orders
    5. Close work order
    6. View analytics
    7. Exit
    ```

3.  Ask the user to enter an option.

4.  Use `if` / `elif` / `else` to handle the choice.

5.  Put the menu inside a loop so it appears again after an operation.

6.  Stop the loop when the user chooses Exit.

7.  Display a useful message for an invalid menu option.

At this stage, menu options can print placeholder messages. You will
connect the real features later.

### Concepts to practise

-   `while` loops
-   `input()`
-   Conditions
-   Converting input where necessary
-   `break`
-   Basic CLI interaction

### Completion checklist

-   [ ] Menu displays correctly
-   [ ] Menu repeats after an option
-   [ ] Each option is recognised
-   [ ] Invalid choices show an error message
-   [ ] Exit stops the program

------------------------------------------------------------------------

## Phase 3 --- Implement work-order creation

**Goal:** Allow users to create new work orders.

### Tasks

1.  Ask the user for a title.
2.  Ask for a description.
3.  Ask for a priority.
4.  Ask for a due date in `YYYY-MM-DD` format.
5.  Generate a unique work-order ID.
6.  Set the initial status to `Open`.
7.  Set the creation date to today's date.
8.  Set the closed date to `None`.
9.  Store the new dictionary in the work-order list.
10. Display a confirmation message with the new ID.

### Rules to implement

-   Title cannot be empty.
-   Description cannot be empty.
-   Priority must be `Low`, `Medium`, or `High`.
-   Due date must be a valid date.
-   Due date should not be earlier than the creation date.
-   A generated ID must not already exist.

### Suggested function

``` python
def create_work_order(work_orders):
    # Collect input, validate it, create a dictionary,
    # add it to the list, and return the new work order.
    pass
```

Do not worry about JSON yet. For now, records can stay in memory while
the program is running.

### Concepts to practise

-   Functions
-   Parameters and return values
-   Dictionaries
-   List `.append()`
-   String `.strip()` and `.title()` / `.capitalize()` where appropriate
-   Date parsing with `datetime`

### Completion checklist

-   [ ] User can create an order
-   [ ] ID is generated
-   [ ] Initial status is `Open`
-   [ ] Creation date is set automatically
-   [ ] Invalid inputs are rejected
-   [ ] New order appears in the list

------------------------------------------------------------------------

## Phase 4 --- Implement listing and searching

**Goal:** Display work orders in a readable format and find an order by
ID.

### Tasks

1.  Create a function that displays all work orders.
2.  Show at least ID, title, status, priority, and due date.
3.  Handle the case where there are no work orders.
4.  Create a function that searches for one order using its ID.
5.  Return the matching dictionary if found.
6.  Return `None` if no matching order exists.
7.  Display a clear message when an ID cannot be found.

### Suggested functions

``` python
def list_work_orders(work_orders):
    pass


def find_work_order(work_orders, order_id):
    pass
```

### Concepts to practise

-   Iteration
-   Searching with a loop
-   Returning a value from a function
-   `None`
-   Formatting output

### Completion checklist

-   [ ] All orders can be displayed
-   [ ] Empty list is handled
-   [ ] Search returns the correct order
-   [ ] Unknown ID is handled cleanly

------------------------------------------------------------------------

## Phase 5 --- Implement updating and closing

**Goal:** Allow users to change an existing order and mark it as
completed.

### Updating tasks

1.  Ask for the work-order ID.
2.  Search for the order.
3.  If it does not exist, show an error message.
4.  Allow the user to update the title.
5.  Allow the user to update the description.
6.  Allow the user to update the priority.
7.  Allow the user to update the due date.
8.  Allow the user to change status between `Open` and `In Progress`.
9.  Validate every new value before changing the dictionary.
10. Keep the existing value when the user chooses to leave a field
    unchanged.

### Closing tasks

1.  Ask for the work-order ID.
2.  Find the matching order.
3.  If it is already closed, explain that it is already closed.
4.  Otherwise, set status to `Closed`.
5.  Set `closed_date` to today's date.
6.  Display a confirmation message.

### Suggested functions

``` python
def update_work_order(work_orders, order_id):
    pass


def close_work_order(work_orders, order_id):
    pass
```

### Important design decision

Closing an order should be a separate operation from ordinary updating.
This gives you one clear place to apply the closing rules.

### Concepts to practise

-   Updating dictionary values
-   Reusable search functions
-   Validation before mutation
-   Conditions and date handling

### Completion checklist

-   [ ] Existing order can be updated
-   [ ] Invalid updates are rejected
-   [ ] Blank optional update input keeps the old value
-   [ ] An order can be closed
-   [ ] Closing records the closed date
-   [ ] Already-closed orders are handled

------------------------------------------------------------------------

## Phase 6 --- Implement filtering and sorting

**Goal:** Let users view only the work orders they are interested in.

### Filtering tasks

Implement filters for:

1.  Status --- for example, show only `Open` orders.
2.  Priority --- for example, show only `High` priority orders.
3.  Both status and priority together.
4.  Orders due before a date, if you are ready for an extra challenge.

### Sorting tasks

Add at least one sorting option:

-   Sort by due date
-   Sort by priority
-   Sort by creation date

For priority sorting, decide and document the order. For example:
`High`, then `Medium`, then `Low`.

### Suggested function

``` python
def filter_work_orders(work_orders, status=None, priority=None):
    pass
```

### Concepts to practise

-   Building a new list from an existing list
-   List comprehensions
-   Multiple conditions
-   `sorted()` and `key=`
-   Custom sort order using a dictionary

### Completion checklist

-   [ ] Filter by status works
-   [ ] Filter by priority works
-   [ ] Combined filters work
-   [ ] No-match result is handled
-   [ ] At least one sorting option works

------------------------------------------------------------------------

## Phase 7 --- Add JSON persistence

**Goal:** Keep work orders available after the application closes.

Until now, data exists only in memory. JSON persistence will allow the
application to save and reload it.

### Tasks

1.  Create the `data` folder.
2.  Create `data/work_orders.json`.
3.  Learn the purpose of Python's built-in `json` module.
4.  Implement a function to load orders from the JSON file.
5.  If the file does not exist, start with an empty list.
6.  If the file is empty, handle it safely.
7.  If the JSON is malformed, show a useful error and avoid crashing.
8.  Implement a function to save the current list to JSON.
9.  Save after creating, updating, or closing an order.
10. Load saved data when the application starts.

### Suggested functions

``` python
def load_work_orders(file_path):
    pass


def save_work_orders(work_orders, file_path):
    pass
```

### JSON concepts

-   `json.load()` reads JSON from an opened file.
-   `json.dump()` writes Python data as JSON.
-   `with open(...)` manages file opening and closing.
-   `FileNotFoundError` handles a missing file.
-   `json.JSONDecodeError` handles invalid JSON content.

### Important checks

-   Use UTF-8 encoding when opening the file.
-   Use `indent=4` when saving so the JSON is readable.
-   Do not silently overwrite malformed data with an empty list. Report
    the problem and decide how the user can recover safely.
-   Keep file operations inside `storage.py`, not scattered throughout
    the application.

### Completion checklist

-   [ ] Orders load when the program starts
-   [ ] Orders save after changes
-   [ ] Data remains after restarting the program
-   [ ] Missing file is handled
-   [ ] Empty file is handled
-   [ ] Invalid JSON produces a meaningful message

------------------------------------------------------------------------

## Phase 8 --- Add validation and exception handling

**Goal:** Make the application reliable when users enter unexpected data
or files have problems.

### Validation tasks

Create reusable validation functions for:

-   Non-empty text
-   Valid priority
-   Valid status
-   Valid date format
-   Due date not earlier than creation date
-   Valid work-order ID format
-   Unique work-order ID

### Exception-handling tasks

Practise handling likely errors:

  -----------------------------------------------------------------------
  Situation                           What to handle
  ----------------------------------- -----------------------------------
  User enters an invalid date         `ValueError`

  JSON file does not exist            `FileNotFoundError`

  JSON content is invalid             `json.JSONDecodeError`

  File cannot be accessed             `OSError`

  User enters an unknown ID           Handle with a normal
                                      result/message; this need not be an
                                      exception
  -----------------------------------------------------------------------

### Suggested validation functions

``` python
def validate_priority(priority):
    pass


def validate_status(status):
    pass


def validate_date(date_text):
    pass
```

### Guidelines

-   Validate input before changing stored data.
-   Catch specific exceptions rather than using a broad `except:`
    clause.
-   Error messages should explain what the user needs to correct.
-   Avoid repeating the same validation code in multiple functions.

### Completion checklist

-   [ ] Empty text is rejected
-   [ ] Invalid priority and status are rejected
-   [ ] Invalid dates are rejected
-   [ ] Duplicate IDs are rejected during normal creation
-   [ ] File errors are handled
-   [ ] Error messages tell the user what went wrong

------------------------------------------------------------------------

## Phase 9 --- Organise the application into modules

**Goal:** Move code into separate files based on responsibility.

Do this after you have working features. Moving code too early can make
learning harder.

### Tasks

1.  Move creation, listing, searching, updating, closing, and filtering
    functions into `work_orders/manager.py`.
2.  Move JSON load/save functions into `work_orders/storage.py`.
3.  Move validation functions into `work_orders/validators.py`.
4.  Move analytics functions into `work_orders/analytics.py` when they
    exist. Analytics is implemented in Phase 10.
5.  Keep menu display and application startup in `main.py`.
6.  Import the functions where they are needed.
7.  Add `__init__.py` files to the packages.
8.  Run the application from the project root.
9.  Fix any circular imports by keeping dependencies simple.

### Suggested dependency direction

``` text
main.py
  ├── manager.py
  │     └── validators.py
  ├── storage.py
  └── analytics.py
```

A module should have one clear responsibility. Avoid making every module
import every other module.

### Concepts to practise

-   Modules and packages
-   `import` and `from ... import ...`
-   Function scope
-   Separation of concerns
-   Avoiding circular imports

### Completion checklist

-   [x] Features are in the appropriate modules
-   [x] `main.py` mainly coordinates the application
-   [x] Imports work correctly
-   [x] Application still works after refactoring

------------------------------------------------------------------------

## Phase 10 --- Build the analytics feature

**Goal:** Summarise work orders and identify records that need
attention.

### Analytics task A: Count by status

Calculate how many orders are:

-   Open
-   In Progress
-   Closed

Include statuses with a count of zero.

### Analytics task B: Count by priority

Calculate how many orders are:

-   High
-   Medium
-   Low

Include priorities with a count of zero.

### Analytics task C: Identify overdue orders

An order is overdue when:

-   Its status is not `Closed`, and
-   Its due date is earlier than today's date.

Return the overdue orders and display their IDs, titles, and due dates.

### Analytics task D: Detect duplicate IDs

Even though normal creation should prevent duplicate IDs, imported or
manually edited JSON might contain them.

1.  Loop through all orders.
2.  Track IDs you have already seen.
3.  Identify IDs that appear more than once.
4.  Report each duplicate ID once.

### Suggested functions

``` python
def count_by_status(work_orders):
    pass


def count_by_priority(work_orders):
    pass


def get_overdue_orders(work_orders, today=None):
    pass


def find_duplicate_ids(work_orders):
    pass
```

Passing `today` as an optional argument makes overdue-order logic easier
to test.

### Concepts to practise

-   Dictionaries as counters
-   Sets for tracking seen IDs
-   Date comparisons
-   Filtering
-   Counting patterns

### Completion checklist

-   [x] Status counts are correct
-   [x] Priority counts are correct
-   [x] Zero-count categories are included
-   [x] Closed orders are excluded from overdue results
-   [x] Duplicate IDs are detected
-   [x] Analytics are accessible from the CLI menu

------------------------------------------------------------------------

## Phase 11 --- Solve at least 10 logic problems

**Goal:** Strengthen your independent problem-solving skills. These
problems are separate exercises, but they use techniques that are also
useful in the tracker.

Create functions for the problems and place them in the `problems/`
package.

### Strings

**Problem 1 --- Reverse a string**

Write a function that returns a string in reverse order.

Example: `"python"` → `"nohtyp"`

**Problem 2 --- Palindrome checker**

Check whether a string reads the same forwards and backwards. Decide how
to handle spaces and letter case.

Example: `"Level"` → `True`

**Problem 3 --- Character frequency**

Count how many times each character occurs in a string. Decide whether
spaces should be counted.

Example: `"hello"` → `{"h": 1, "e": 1, "l": 2, "o": 1}`

### Collections

**Problem 4 --- Remove duplicates**

Return a list with duplicate values removed while preserving the
original order.

Example: `[1, 2, 2, 3, 1]` → `[1, 2, 3]`

**Problem 5 --- Second-largest distinct number**

Find the second-largest distinct number without using `sort()`.

Example: `[10, 5, 8, 10, 7]` → `8`

**Problem 6 --- Frequency counter**

Count how often each item appears in a list.

Example: `["open", "closed", "open"]` → `{"open": 2, "closed": 1}`

**Problem 7 --- Merge dictionaries**

Merge two dictionaries. Define what should happen when both dictionaries
contain the same key.

### Searching and sorting

**Problem 8 --- Linear search**

Find the index of a target value in a list. Return `-1` if it is not
present.

**Problem 9 --- Binary search**

Implement binary search on a sorted list. Return the target's index or
`-1`. Remember that binary search requires sorted input.

### Problem-solving pattern

**Problem 10 --- Two-sum**

Given a list of numbers and a target, return the indices of two
different elements whose values add up to the target. If no pair exists,
return an agreed result such as `None`.

Example: `[2, 7, 11, 15]`, target `9` → `(0, 1)`

### Optional extra challenges

11. Find the most frequent item in a list.
12. Check whether two strings are anagrams.
13. Rotate a list to the right by `k` positions.
14. Find the missing number in a sequence from `1` to `n`.
15. Group work orders by priority.

### Rules for practising

For every problem:

1.  Understand the input and expected output.
2.  Write one or two examples.
3.  Think of a simple approach before coding.
4.  Write the function without looking up a complete solution.
5.  Test normal, empty, and unusual inputs.
6.  Explain the logic in your own words.
7.  Add a pytest test.

Try solving a problem yourself before asking for help. If you get stuck,
ask for a hint first, then a step-by-step explanation.

### Completion checklist

-   [x] Problems 1--10 solved
-   [x] Each problem is implemented as a function
-   [x] Edge cases considered
-   [x] Each solution has tests
-   [ ] You can explain the approach for each solution

### Implementation decisions

-   Palindrome checks ignore letter case and non-alphanumeric characters.
-   Character frequency includes spaces and preserves character case.
-   The second-largest function returns `None` when fewer than two
    distinct values are provided.
-   Dictionary merge uses values from the second dictionary on conflicts.
-   Binary search returns the first matching index when values repeat.
-   Two-sum returns the first pair found while scanning left to right, or
    `None` when no pair exists.

------------------------------------------------------------------------

## Phase 12 --- Write pytest tests

**Goal:** Automatically verify that the tracker and selected logic
problems behave correctly.

### Tasks

1.  Confirm pytest is installed in your virtual environment.
2.  Create the `tests/` folder.
3.  Create test files named `test_*.py`.
4.  Write tests for validation functions.
5.  Write tests for work-order creation and searching.
6.  Write tests for updating and closing.
7.  Write tests for filtering.
8.  Write tests for analytics.
9.  Write tests for JSON loading and saving.
10. Write tests for selected logic problems.
11. Run the complete test suite.

### Test cases to include

  Area        Example test
  ----------- --------------------------------------------------
  Creation    A valid order is added
  Creation    An empty title is rejected
  Creation    Invalid priority is rejected
  Search      Existing ID returns the correct order
  Search      Unknown ID returns `None`
  Update      Existing order is updated
  Close       Status and closed date are set
  Close       Closing an already closed order is handled
  Filter      Status filter returns only matching orders
  Filter      Combined status and priority filter works
  Storage     Saved data can be loaded again
  Storage     Missing file returns an empty list
  Analytics   Counts by status are correct
  Analytics   Overdue excludes closed orders
  Analytics   Duplicate IDs are identified
  Problems    Each selected algorithm returns expected results

### Useful pytest commands

Run all tests:

``` bash
python -m pytest
```

Show each test name:

``` bash
python -m pytest -v
```

Run one test file:

``` bash
python -m pytest tests/test_analytics.py
```

Run tests with a short summary of failures:

``` bash
python -m pytest -q
```

### Testing advice

-   Use small test data rather than depending on your real JSON file.
-   Use pytest's `tmp_path` fixture to test JSON storage in temporary
    files.
-   Avoid tests that depend on the actual current date; pass a fixed
    date to date-sensitive functions.
-   Test both successful and unsuccessful cases.
-   A test should verify behaviour, not merely that a function runs
    without crashing.

### Completion checklist

-   [ ] pytest runs successfully
-   [ ] Validation tests written
-   [ ] Manager tests written
-   [ ] Storage tests written
-   [ ] Analytics tests written
-   [ ] At least 10 logic problems have tests
-   [ ] All tests pass

------------------------------------------------------------------------

## Phase 13 --- Final CLI integration and manual testing

**Goal:** Test the complete application from the user's point of view.

Run the application using:

``` bash
python main.py
```

Follow this manual test sequence:

1.  Start the application with no JSON data file.
2.  Create a High-priority work order due tomorrow.
3.  Create a Medium-priority work order due yesterday, if your
    validation rules permit historical due dates only for imported/test
    data. Otherwise use a controlled test fixture for overdue analytics.
4.  List all work orders.
5.  Search for an existing ID.
6.  Search for an ID that does not exist.
7.  Update an order's title.
8.  Change an order's priority.
9.  Filter by `Open`.
10. Filter by `High`.
11. Close an order.
12. Confirm its status and closed date.
13. View analytics.
14. Restart the application.
15. Confirm that saved work orders are still available.
16. Temporarily test malformed JSON using a backup or a temporary test
    file.
17. Enter invalid menu choices and invalid field values.

### Completion checklist

-   [ ] All menu options work
-   [ ] Data persists after restart
-   [ ] Invalid input does not crash the application
-   [ ] Analytics display correct results
-   [ ] No feature breaks another feature
-   [ ] All automated tests pass

------------------------------------------------------------------------

## Phase 14 --- Documentation and project finish

**Goal:** Make the project understandable to another developer or
interviewer.

### README.md should include

1.  Project title and short description
2.  Features
3.  Technologies used
4.  Project folder structure
5.  Python and pytest setup instructions
6.  How to run the application
7.  Example CLI menu
8.  JSON storage explanation
9.  How to run tests
10. Example analytics output
11. What you learned
12. Possible future improvements

### Add a `.gitignore`

At minimum, consider ignoring:

``` gitignore
.venv/
__pycache__/
.pytest_cache/
*.py[cod]
```

Decide whether to include a sample JSON file. A small example file can
help someone understand the data format, but do not commit personal or
real work-order information.

### Completion checklist

-   [x] README is complete
-   [x] `.gitignore` is present
-   [ ] No virtual environment or cache files are committed
-   [x] Project runs from the documented instructions
-   [x] All tests pass

The workspace is not a Git repository, so tracked-file status could not
be verified. Check it before publishing the project.

------------------------------------------------------------------------

# 5. Recommended order of implementation

Use this as your high-level progress tracker.

-   [ ] Phase 0 --- Environment setup
-   [ ] Phase 1 --- Data model with lists and dictionaries
-   [ ] Phase 2 --- CLI menu
-   [ ] Phase 3 --- Create work orders
-   [ ] Phase 4 --- List and search work orders
-   [ ] Phase 5 --- Update and close work orders
-   [ ] Phase 6 --- Filter and sort work orders
-   [ ] Phase 7 --- JSON persistence
-   [ ] Phase 8 --- Validation and exception handling
-   [ ] Phase 9 --- Separate modules
-   [ ] Phase 10 --- Analytics
-   [ ] Phase 11 --- Ten logic problems
-   [ ] Phase 12 --- pytest tests
-   [ ] Phase 13 --- Full integration and manual testing
-   [x] Phase 14 --- README and final cleanup

------------------------------------------------------------------------

# 6. How we will work through this project

Since this is also a Python learning exercise, the aim is not to copy a
complete application. The aim is to understand and build it.

For each phase, follow this learning cycle:

1.  **Understand:** Learn the Python concepts required for the task.
2.  **Plan:** Break the feature into small steps or pseudocode.
3.  **Attempt:** Write the code yourself.
4.  **Debug:** Read errors and investigate why they occur.
5.  **Review:** Check the code for clarity and repeated logic.
6.  **Test:** Try normal cases and edge cases.
7.  **Commit:** Save a working milestone in Git if you are using Git.

### Rules to keep the project manageable

-   Do not move to the next phase until the current phase works.
-   Do not add advanced features before the required features work.
-   Avoid classes initially. Build the first version using functions,
    lists, and dictionaries. You can later refactor it into classes as
    an optional learning exercise.
-   Do not use a database. JSON is the required storage method for this
    project.
-   Do not use external libraries for features Python already provides.
-   Ask for hints and explanations when stuck rather than immediately
    replacing your attempt with a complete solution.

------------------------------------------------------------------------

# 7. Definition of done

The project is complete when:

-   [ ] A user can create, list, search, update, filter, sort, and close
    work orders through the CLI.
-   [ ] Work orders are represented using lists and dictionaries.
-   [ ] Data is saved to and loaded from JSON.
-   [ ] Input validation and exception handling prevent common crashes.
-   [ ] The application is organised into separate modules.
-   [ ] Analytics show counts by status and priority.
-   [ ] Analytics identify overdue orders and duplicate IDs.
-   [ ] At least 10 logic problems are solved.
-   [ ] pytest tests cover the application and selected problem
    solutions.
-   [ ] The README explains setup, usage, and testing.

**Final learning target:** You should be able to explain how data moves
from user input, through validation and business logic, into JSON
storage---and how the tests verify that each part works.
