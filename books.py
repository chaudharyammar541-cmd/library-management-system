# Library Management System - first small working code
# This file keeps a simple list of books in memory.
# It can add a book, show the list, and find one book by ID.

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


def find_book(book_id):
    # Find one book by its ID number.
    # Look through the list, one book at a time.
    # If the ID matches, give back that book.
    # If no book matches, give back None, which means "not found".
    for book in books:
        if book["id"] == book_id:
            return book
    return None


if __name__ == "__main__":
    # Example: add two books, show the list, then find one by ID.
    add_book("Clean Code", 1)
    add_book("Python Basics", 2)
    print(list_books())
    print(find_book(2))
