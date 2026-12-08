import tkinter as tk
from tkinter import messagebox, ttk

# ---------------- DATA ---------------- #
books = {}  # book_id -> {"name": ..., "student": "", "status": "Available"}

# ---------------- FUNCTIONS ---------------- #
def add_book():
    book_id = entry_book_id.get().strip()
    book_name = entry_book_name.get().strip()
    if not book_id or not book_name:
        messagebox.showerror("Error", "Enter Book ID and Book Name")
        return
    if book_id in books:
        messagebox.showerror("Error", "Book already exists!")
        return
    books[book_id] = {"name": book_name, "student": "", "status": "Available"}
    update_table()


def add_student():
    book_id = entry_book_id.get().strip()
    student_name = entry_student_name.get().strip()
    if not book_id or not student_name:
        messagebox.showerror("Error", "Enter Book ID and Student Name")
        return
    if book_id not in books:
        messagebox.showerror("Error", "Book not found! Add book first.")
        return
    books[book_id]["student"] = student_name
    update_table()


def issue_book():
    book_id = entry_book_id.get().strip()
    if book_id not in books:
        messagebox.showerror("Error", "Book not found!")
        return
    if books[book_id]["student"] == "":
        messagebox.showerror("Error", "Add student first!")
        return
    books[book_id]["status"] = "Issued"
    update_table()


def return_book():
    book_id = entry_book_id.get().strip()
    if book_id not in books:
        messagebox.showerror("Error", "Book not found!")
        return
    books[book_id]["status"] = "Available"
    update_table()


def clear_inputs():
    entry_book_id.delete(0, tk.END)
    entry_book_name.delete(0, tk.END)
    entry_student_name.delete(0, tk.END)


def update_table():
    tree.delete(*tree.get_children())
    for book_id, data in books.items():
        tree.insert("", tk.END, values=(book_id, data["name"], data["student"], data["status"]))


# ---------------- GUI ---------------- #
root = tk.Tk()
root.title("Library Management System")
root.geometry("700x450")

frame = tk.Frame(root)
frame.pack(pady=10)

tk.Label(frame, text="Book ID").grid(row=0, column=0, padx=5, pady=5)
entry_book_id = tk.Entry(frame)
entry_book_id.grid(row=0, column=1)
tk.Label(frame, text="Book Name").grid(row=0, column=2, padx=5)
entry_book_name = tk.Entry(frame)
entry_book_name.grid(row=0, column=3)
tk.Label(frame, text="Student Name").grid(row=1, column=0, padx=5)
entry_student_name = tk.Entry(frame)
entry_student_name.grid(row=1, column=1)

btn_frame = tk.Frame(root)
btn_frame.pack(pady=10)
tk.Button(btn_frame, text="Add Book", width=15, command=add_book).grid(row=0, column=0, padx=5)
tk.Button(btn_frame, text="Add Student", width=15, command=add_student).grid(row=0, column=1, padx=5)
tk.Button(btn_frame, text="Issue Book", width=15, command=issue_book).grid(row=0, column=2, padx=5)
tk.Button(btn_frame, text="Return Book", width=15, command=return_book).grid(row=0, column=3, padx=5)
tk.Button(btn_frame, text="Clear", width=15, command=clear_inputs).grid(row=0, column=4, padx=5)

columns = ("Book ID", "Book Name", "Student Name", "Status")
tree = ttk.Treeview(root, columns=columns, show="headings")
for col in columns:
    tree.heading(col, text=col)
    tree.column(col, width=150, anchor="center")
tree.pack(fill="both", expand=True)

if __name__ == "__main__":
    root.mainloop()
