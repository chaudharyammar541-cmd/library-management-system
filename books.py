# Library Management System - first small working code
# This file keeps a simple list of books in memory.
# It can add a book and show the list of books.

books = []


def add_book(title, book_id):
    # Add one book to the list.
    # title is the book name, book_id is its ID number.
    book = {"id": book_id, "title": title}
    books.append(book)
    return book


def list_books():
    # Show all books in the list.
    return books


if __name__ == "__main__":
    # Example: add two books, then show the list.
    add_book("Clean Code", 1)
    add_book("Python Basics", 2)
    print(list_books())
