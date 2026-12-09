# DAY 12 - LIBRARY MANAGEMENT SYSTEM

import json
import os

BOOKS_FILE = "books.json"
MEMBERS_FILE = "members.json"


# ==========================================
# BASE CLASS - PERSON
# ==========================================

class Person:

    def __init__(self, name, phone):
        self.name = name
        self.phone = phone

    def display_details(self):
        print("Name:", self.name)
        print("Phone:", self.phone)


# ==========================================
# INHERITANCE - MEMBER CLASS
# ==========================================

class Member(Person):

    def __init__(self, member_id, name, phone):
        super().__init__(name, phone)
        self.member_id = member_id

    def display_details(self):
        print("Member ID:", self.member_id)
        super().display_details()


# ==========================================
# BOOK CLASS - ENCAPSULATION
# ==========================================

class Book:

    def __init__(self, book_id, title, author):
        self.__book_id = book_id
        self.__title = title
        self.__author = author
        self.__is_issued = False
        self.__issued_to = None

    @property
    def book_id(self):
        return self.__book_id

    @property
    def title(self):
        return self.__title

    @property
    def author(self):
        return self.__author

    @property
    def is_issued(self):
        return self.__is_issued

    @property
    def issued_to(self):
        return self.__issued_to

    def issue_book(self, member_id):

        if self.__is_issued:
            return False

        self.__is_issued = True
        self.__issued_to = member_id

        return True

    def return_book(self):

        if not self.__is_issued:
            return False

        self.__is_issued = False
        self.__issued_to = None

        return True

    def to_dict(self):

        return {
            "book_id": self.__book_id,
            "title": self.__title,
            "author": self.__author,
            "is_issued": self.__is_issued,
            "issued_to": self.__issued_to
        }

    @classmethod
    def from_dict(cls, data):

        book = cls(
            data["book_id"],
            data["title"],
            data["author"]
        )

        if data["is_issued"]:
            book.issue_book(data["issued_to"])

        return book


# ==========================================
# LIBRARY CLASS
# ==========================================

class Library:

    def __init__(self):

        self.books = []
        self.members = []

        self.load_data()

    # LOAD DATA

    def load_data(self):

        if os.path.exists(BOOKS_FILE):

            try:
                with open(BOOKS_FILE, "r") as file:
                    data = json.load(file)

                self.books = [
                    Book.from_dict(item) for item in data
                ]

            except (json.JSONDecodeError, OSError, KeyError, TypeError):
                print("Warning: Could not load books data.")

        if os.path.exists(MEMBERS_FILE):

            try:
                with open(MEMBERS_FILE, "r") as file:
                    self.members = json.load(file)

            except (json.JSONDecodeError, OSError, TypeError):
                print("Warning: Could not load members data.")

    # SAVE DATA

    def save_data(self):

        with open(BOOKS_FILE, "w") as file:
            json.dump(
                [book.to_dict() for book in self.books],
                file,
                indent=4
            )

        with open(MEMBERS_FILE, "w") as file:
            json.dump(
                self.members,
                file,
                indent=4
            )

    # ADD BOOK

    def add_book(self):

        print("\n--- ADD NEW BOOK ---")

        book_id = input("Enter book ID: ").strip()

        if not book_id:
            print("Book ID cannot be empty!")
            return

        if any(book.book_id == book_id for book in self.books):
            print("Book ID already exists!")
            return

        title = input("Enter book title: ").strip()
        author = input("Enter author name: ").strip()

        if not title or not author:
            print("Title and author cannot be empty!")
            return

        book = Book(book_id, title, author)

        self.books.append(book)
        self.save_data()

        print("Book added successfully!")

    # VIEW BOOKS

    def view_books(self):

        print("\n--- ALL BOOKS ---")

        if not self.books:
            print("No books available!")
            return

        for book in self.books:

            status = "Issued" if book.is_issued else "Available"

            print("\nBook ID:", book.book_id)
            print("Title:", book.title)
            print("Author:", book.author)
            print("Status:", status)

            if book.is_issued:
                print("Issued to:", book.issued_to)

    # SEARCH BOOK

    def search_book(self):

        print("\n--- SEARCH BOOK ---")

        keyword = input("Enter book title: ").strip().lower()

        if not keyword:
            print("Please enter a title to search!")
            return

        found = False

        for book in self.books:

            if keyword in book.title.lower():
                print("\nBook Found!")
                print("Book ID:", book.book_id)
                print("Title:", book.title)
                print("Author:", book.author)
                print(
                    "Status:",
                    "Issued" if book.is_issued else "Available"
                )

                found = True

        if not found:
            print("Book not found!")

    # REGISTER MEMBER

    def register_member(self):

        print("\n--- REGISTER MEMBER ---")

        member_id = input("Enter member ID: ").strip()

        if not member_id:
            print("Member ID cannot be empty!")
            return

        if any(
                member["member_id"] == member_id
                for member in self.members
        ):
            print("Member ID already exists!")
            return

        name = input("Enter member name: ").strip()
        phone = input("Enter phone number: ").strip()

        if not name or not phone:
            print("Name and phone cannot be empty!")
            return

        member = Member(member_id, name, phone)

        self.members.append({
            "member_id": member.member_id,
            "name": member.name,
            "phone": member.phone
        })

        self.save_data()

        print("Member registered successfully!")

    # VIEW MEMBERS

    def view_members(self):

        print("\n--- REGISTERED MEMBERS ---")

        if not self.members:
            print("No members registered!")
            return

        for data in self.members:
            member = Member(
                data["member_id"],
                data["name"],
                data["phone"]
            )

            print("\n--------------------")
            member.display_details()

    # ISSUE BOOK

    def issue_book(self):

        print("\n--- ISSUE BOOK ---")

        book_id = input("Enter book ID: ").strip()
        member_id = input("Enter member ID: ").strip()

        book = next(
            (item for item in self.books
             if item.book_id == book_id),
            None
        )

        member = next(
            (item for item in self.members
             if item["member_id"] == member_id),
            None
        )

        if book is None:
            print("Book not found!")
            return

        if member is None:
            print("Member not found!")
            return

        if book.issue_book(member_id):

            self.save_data()

            print("Book issued successfully!")
            print("Book:", book.title)
            print("Member:", member["name"])

        else:
            print("This book is already issued!")

    # RETURN BOOK

    def return_book(self):

        print("\n--- RETURN BOOK ---")

        book_id = input("Enter book ID: ").strip()

        book = next(
            (item for item in self.books
             if item.book_id == book_id),
            None
        )

        if book is None:
            print("Book not found!")
            return

        if book.return_book():

            self.save_data()

            print("Book returned successfully!")

        else:
            print("This book was not issued!")

    # MAIN MENU

    def menu(self):

        while True:

            print("\n" + "=" * 45)
            print("       LIBRARY MANAGEMENT SYSTEM")
            print("=" * 45)

            print("1. Add Book")
            print("2. View All Books")
            print("3. Search Book")
            print("4. Register Member")
            print("5. View Members")
            print("6. Issue Book")
            print("7. Return Book")
            print("8. Exit")

            print("=" * 45)

            choice = input("Enter your choice (1-8): ")

            if choice == "1":
                self.add_book()

            elif choice == "2":
                self.view_books()

            elif choice == "3":
                self.search_book()

            elif choice == "4":
                self.register_member()

            elif choice == "5":
                self.view_members()

            elif choice == "6":
                self.issue_book()

            elif choice == "7":
                self.return_book()

            elif choice == "8":
                print("Thank you for using Library Management System!")
                break

            else:
                print("Invalid choice! Please try again.")


# ==========================================
# RUN APPLICATION
# ==========================================

if __name__ == "__main__":
    library = Library()
    library.menu()
