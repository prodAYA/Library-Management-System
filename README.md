# Library Management System

A terminal-based Library Management System designed to streamline daily library operations, maintain accurate book-keeping records, enforce domain rules, and guarantee data consistency across all tracked entities with minimal user input and automated CSV persistence.

---

## Installation & Execution

### Prerequisites
* **Python 3.10 or higher** (required for structural pattern matching via `match`/`case` statements and modern union type hints).
* **Zero External Dependencies:** Built exclusively using the Python Standard Library (`csv`, `json`, `datetime`, `os`, and `time`)—no `pip install` or virtual environment setup is required.

### Running the Application
1. Clone the repository and navigate into the project root directory:
   ```bash
   git clone https://github.com/prodAYA/Library-Management-System.git
   cd Library-Management-System
   ```
2. Launch the CLI from the root directory:
   ```bash
   python main.py
   ```
   *(On Linux/macOS, you may need to run `python3 main.py`.)*

> **P.S. Cross-Platform Compatibility:** This application uses `os.name` detection (`cls` on Windows, `clear` on POSIX systems) and forward-slash relative paths (`data/*.csv`), ensuring seamless terminal rendering and file handling across Windows, Linux, and macOS.

---

## Key Features

* **Modular OOP Architecture:** Clean separation between domain models (`Book`, `Shelf`, `Member`) and overall logic (`Library`).
* **Automated CSV Persistence:** Multi-pass serialization and object re-linking across `books.csv`, `shelves.csv`, and `members.csv` on startup and exit.
* **Strict Rule Enforcement:** Validates global ID uniqueness, shelf genre matching, shelf capacity limits, and loan eligibility before attempting changes.
* **Keyword & ID Search:** lookup of books, members, and shelves by ID, additional specialized book look-up methods via partial case-insensitive search across title, author, and genre.
* **Borrowing & History Tracking:** Tracks active loans with timestamps and maintains a JSON-serialized historical log per member (saved in csv files).
* **Error Handling:** Smoothly handles invalid inputs and catches errors, provding a reason for the error before granting a retry.

---

## Example Usage

```text
=============================
Codex of Copium
=============================

1- Register or Search Members
2- View or Add/Remove Books
3- View or Add/Remove Shelves
4- Checkout & Return
5- Save & Exit

Select an Option (1-5): 4

=============================
CHECKOUT & RETURN
=============================

1- Checkout a Book
2- Return a Book

Select an Option (1-2): 1
- Enter Member ID: 101
- Enter Book ID: 204

Processing Book Checkout...
Book Checked Out Succesfully!
```

> The CLI is set to clear the terminal once you navigate to a different menu, this transcipt is an extended look, normally you would not see the main menu if you navigate to Checkout & return.


## Project Structure & Files

```text
.
├── main.py
├── README.md
├── data/
│   ├── books.csv
│   ├── shelves.csv
│   └── members.csv
├── models/
│   ├── __init__.py
│   ├── book.py
│   ├── shelf.py
│   └── member.py
└── services/
    ├── __init__.py
    └── library.py
```

* **`main.py`:** Entry point of the application. Renders the interactive terminal menu, collects and validates user input, catches class exceptions, and triggers data loading on startup and saving on exit.
* **`models/`:** A Python package (initialized via `__init__.py`) containing the three core classes and their serialization (`to_dict` / `from_dict`) methods:
  * `book.py`: Defines `Book` attributes, checkout/return state transitions, and query matching.
  * `shelf.py`: Defines `Shelf` capacity and genre constraints, book storage, and shelf utilization statistics.
  * `member.py`: Defines `Member` records, active borrowed book lists, and historical loan records.
* **`services/library.py`:** A Python package containing the `Library` controller class, which manages collections of shelves and members, enforces consistency rules, coordinates checkouts/returns, and handles CSV I/O and object reference when loading and re-linking instances from CSVs.
* **`data/`:** Stores persistent CSV files (`books.csv`, `shelves.csv`, and `members.csv`). Pre-populated with sample records for testing and demonstration.