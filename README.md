# Library Management System

A beginner-friendly desktop application for basic library operations using Python and Tkinter. Reconstructed from the supplied academic project report (Chapter 5).

## Features
- Add books using a book ID and name.
- Assign a student to an existing book record.
- Issue and return books.
- Display book records and availability in a table.
- Validate missing fields and duplicate book IDs.
- Clear input fields.

## Technologies
- Python 3
- Tkinter and ttk (graphical user interface)
- Python dictionaries (in-memory data storage)

## How to run

Install Python 3 with Tkinter support, then open a terminal in the project folder and run:

```bash
python main.py
```

On Windows, `py main.py` can also be used. No third-party Python packages are required.

## Example

1. Enter book ID `101` and book name `Python Basics`. Click **Add Book**.
2. Enter a student name and click **Add Student**.
3. Click **Issue Book** to mark the book as issued.
4. Click **Return Book** to mark it available again.

## Current limitations
Records are held in memory and disappear when the application closes. The current implementation does not include a persistent database, due dates, fines, login, or a separate student registry. Returning a book changes its status but retains the last assigned student name, matching the report's code. These can be improved in future versions.

## Credits
Based on the academic project report by Dhanya S and Dhivya V (2025–2026).
