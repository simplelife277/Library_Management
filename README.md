# 📚 Day 12 – Library Management System

A beginner-friendly **Library Management System** built using Python. This project helps manage books and library members, issue books, return books, and store records using JSON files.

## 🚀 Features

- ➕ Add new books
- 📖 View all available books
- 🔍 Search books by title
- 👤 Register library members
- 📋 View registered members
- 📤 Issue books to members
- 📥 Return issued books
- 🔐 Prevent duplicate book IDs and member IDs
- 💾 Save and load records using JSON files
- ⚠️ Validate user inputs and handle invalid menu choices

## 🛠️ Technologies Used

- Python 3
- JSON
- Object-Oriented Programming (OOP)
- File Handling

## 🧠 Python Concepts Practised

| Concept | Application |
|---|---|
| Classes & Objects | Person, Member, Book, Library |
| Inheritance | Member inherits from Person |
| Encapsulation | Private attributes in Book |
| Polymorphism | Method overriding in Member |
| Constructors | `__init__()` |
| Properties | Accessing private book attributes |
| File Handling | Reading and writing JSON files |
| Exception Handling | Handling file and JSON errors |
| List Comprehension | Loading book records |
| Functions & Methods | Organizing application features |

## 📂 Project Structure

```text
Day_12_Library_Management_System/
│
├── main.py
├── books.json          # Created automatically
├── members.json        # Created automatically
└── README.md
```

## ⚙️ Installation & Setup

**1. Clone the repository**

```bash
git clone https://github.com/simplelife277/Library_Management
```

**2. Open the project folder**

```bash
cd Library_Management_System
```

**3. Run the application**

```bash
python main.py
```

No external Python packages are required.

## 🖥️ Application Menu

```text
=============================================
       LIBRARY MANAGEMENT SYSTEM
=============================================
1. Add Book
2. View All Books
3. Search Book
4. Register Member
5. View Members
6. Issue Book
7. Return Book
8. Exit
=============================================
Enter your choice (1-8):
```

## 💾 Data Storage

The application automatically creates two JSON files:

- `books.json` – Stores book details and issue status.
- `members.json` – Stores registered member information.

Your records remain saved even after closing and reopening the application.

## 🎯 Learning Outcome

Through this project, I practised Object-Oriented Programming, inheritance, encapsulation, polymorphism, JSON file handling, and building a menu-driven Python application.

## 👨‍💻 Developer

**Saravanan T.**

Python Backend Developer | Django Developer | Software Engineer

---

⭐ If you find this project useful, consider giving the repository a star!
