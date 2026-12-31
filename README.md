Books Inventory Manager

Project Description

Books Inventory Manager is a Python-based command-line application developed to manage the inventory of an online bookstore. It allows users to add, view, search, organize books and calculate book price statistics. The application also supports saving and loading book information using JSON files.

Features

- View all available books.
- Search books by title.
- Get book details using Book ID.
- Add new books to the inventory.
- Group books based on genres.
- Calculate minimum, maximum and average book prices.
- Apply discounts to book prices.
- Save and load book information using JSON.
- Handle invalid inputs using exception handling.
- Display book details in table format.

Technologies Used

- Programming Language: Python 3.10+
- Libraries: Tabulate
- Type Checking: MyPy
- Data Storage: JSON
- Development Tool: Visual Studio Code

Project Structure

books-inventory/
│
├── main.py
│
├── inventory/
│   ├── __init__.py
│   ├── data.py
│   ├── services.py
│   ├── errors.py
│   └── storage.py
│
├── pyproject.toml
├── uv.lock
├── books.json
└── README.md

Installation and Setup

1. Install Python

Install Python 3.10 or above.

2. Clone the Repository

git clone YOUR_GITHUB_REPOSITORY_URL

3. Navigate to Project Folder

cd books-inventory

4. Install Dependencies

uv sync

How to Run the Project

Execute the following command:

uv run python main.py

Application Menu

=== Books Inventory ===

1. List books
2. Get book by id
3. Search by title
4. Add a book
5. Price stats
6. Group by genre
7. Save to file
8. Exit

Choose an option:

Type Checking

Run MyPy to check the Python type hints:

uv run mypy .

Expected successful result:

Success: no issues found

Concepts Covered

- Python Data Types and Collections
- Lists, Tuples, Sets and Dictionaries
- Functions and Parameters
- Type Hints
- Modules and Packages
- Virtual Environments
- JSON File Handling
- Exception Handling
- List Comprehensions

Future Enhancements

- Develop a graphical user interface.
- Add a database for permanent storage.
- Implement user authentication.
- Add book issue and return management.
- Generate inventory reports.

Conclusion

Books Inventory Manager is a beginner-friendly Python project that demonstrates practical programming concepts through a real-world bookstore inventory management application.
