# Student Reading Tracker

## Project Description
The Student Reading Tracker is a Python program that allows students to organize and keep track of the books they are reading.

The program uses SQLite to save book information, so the information remains stored even after the program is closed.

## Features
- Add new books with their title and author.
- View all saved books.
- Mark books as completed.
- Delete books from the tracker.
- Save book information using an SQLite database.

## Requirements
- Python 3
- Thonny or another Python IDE
- SQLite3 (included with Python)

## How to Run the Program

1. Download or clone the project from GitHub.
2. Open Thonny.
3. Open the Python file containing the Student Reading Tracker code.
4. Click the **Run** button.
5. The Reading Tracker menu will appear in the Shell.

## How to Use the Program

When the program starts, you will see a menu with five options:

1. **Add a book:** Enter the book's title and author's name.
2. **View all books:** Display all books saved in the database.
3. **Mark book as completed:** Enter the book ID to change its status to Completed.
4. **Delete a book:** Enter the book ID of the book you want to remove.
5. **Exit:** Close the program.

## Database Information

The program uses SQLite to store information in a database file called `reading.db`.

The database contains a table called `books` with four columns:

| Column | Description |
|---|---|
| id | Unique ID for each book |
| title | Name of the book |
| author | Name of the author |
| status | Reading or Completed |

The program uses four main SQL commands:

- **INSERT:** Adds a new book.
- **SELECT:** Retrieves saved books.
- **UPDATE:** Changes a book's status.
- **DELETE:** Removes a book.

## Concepts Used
- Python functions
- Variables and user input
- While loops
- If, elif, and else statements
- For loops
- SQLite database
- SQL CRUD operations

## Author
Created as a Python classroom project.
